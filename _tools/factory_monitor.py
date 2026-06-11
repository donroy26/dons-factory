#!/usr/bin/env python3
"""
Don's Factory - Floor Monitor & Control Panel
=============================================
A local, blueprint-styled control surface for the factory.

What it does
------------
- Scans the factory tree and finds every system (a folder containing a
  travel-sheet.md) and the station it currently sits in.
- Draws the factory as a blueprint flow diagram, systems riding the line.
- Click a system to open its detail view: read any of its docs, edit a doc
  in place, or attach a supplemental comment.
- Hand a system off to the next station from a button: it moves the folder,
  appends a Station Log entry to the travel sheet, and updates Current Status.
  You choose whether supplemental comments ride along to the next station.

Design notes
------------
- Pure Python standard library. No install, no dependencies. Windows/Mac/Linux.
- All file operations are confined to the factory root (no path traversal).
- The dashboard handoff is a MANUAL OVERRIDE. It does not run a station's
  "Done Looks Like" gate check the way an agent session would. The UI says so.

Run
---
    python "_tools/factory_monitor.py"
Then open the URL it prints (defaults to http://127.0.0.1:4848).
"""

import json
import os
import re
import shutil
import socket
import sys
import webbrowser
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs, unquote

# ----------------------------------------------------------------------------
# Configuration
# ----------------------------------------------------------------------------

PORT = 4848
# Bind to all interfaces so the monitor is reachable from other devices on the
# LAN (e.g. your phone on the same Wi-Fi), not just localhost. The server has no
# authentication and exposes edit/handoff actions, so only run it on networks
# you trust. Pass a second CLI arg of "local" to bind to 127.0.0.1 instead.
HOST = "0.0.0.0"

# Factory root = parent of the _tools folder this file lives in.
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

# The canonical forward path through the factory. Each entry is a station path
# relative to ROOT, using forward slashes. Handoff advances along this line.
STATION_SEQUENCE = [
    "01_design/01_scope",
    "01_design/02_design",
    "01_design/03_review",
    "01_design/04_manufacturing-kickoff",
    "02_factory-floor/01_assembly",
    "02_factory-floor/02_quality-assurance",
    "02_factory-floor/03_test-stand",
    "02_factory-floor/04_acceptance",
    "03_deployment/01_live-systems",
]

# Phase grouping for the blueprint columns. Order matters (left to right).
PHASES = [
    ("DESIGN", [
        "01_design/01_scope",
        "01_design/02_design",
        "01_design/03_review",
        "01_design/04_manufacturing-kickoff",
    ]),
    ("FACTORY FLOOR", [
        "02_factory-floor/01_assembly",
        "02_factory-floor/02_quality-assurance",
        "02_factory-floor/03_test-stand",
        "02_factory-floor/04_acceptance",
    ]),
    ("DEPLOYMENT", [
        "03_deployment/01_live-systems",
        "03_deployment/02_field-service",
        "03_deployment/03_retired-systems",
    ]),
]

# Short labels for the station nodes in the diagram.
STATION_LABELS = {
    "01_design/01_scope": "Scope",
    "01_design/02_design": "Design",
    "01_design/03_review": "Review",
    "01_design/04_manufacturing-kickoff": "Kickoff",
    "02_factory-floor/01_assembly": "Assembly",
    "02_factory-floor/02_quality-assurance": "QA",
    "02_factory-floor/03_test-stand": "Test Stand",
    "02_factory-floor/04_acceptance": "Acceptance",
    "03_deployment/01_live-systems": "Live",
    "03_deployment/02_field-service": "Field Service",
    "03_deployment/03_retired-systems": "Retired",
}

ALL_STATIONS = [s for _, stations in PHASES for s in stations]

SUPPLEMENTAL_FILE = "supplemental-notes.md"  # where dashboard comments collect

# ----------------------------------------------------------------------------
# Path safety
# ----------------------------------------------------------------------------

def safe_abs(rel_path):
    """Resolve rel_path under ROOT, refusing anything that escapes ROOT."""
    rel_path = rel_path.replace("\\", "/").lstrip("/")
    target = os.path.abspath(os.path.join(ROOT, rel_path))
    root_with_sep = ROOT + os.sep
    if target != ROOT and not target.startswith(root_with_sep):
        raise ValueError("Path escapes factory root: %s" % rel_path)
    return target


def rel(path):
    return os.path.relpath(path, ROOT).replace("\\", "/")


# ----------------------------------------------------------------------------
# Work-instructions folder helpers (handle both naming conventions)
# ----------------------------------------------------------------------------

def find_work_instructions(system_dir):
    """Return (active_dir, processed_dir) for a system, creating nothing.
    Supports 'Work Instructions/active|processed' and
    '_work instructions/active|_processed'. Returns absolute paths even if the
    folders do not yet exist (best guess based on what is present)."""
    candidates = []
    for entry in os.listdir(system_dir):
        full = os.path.join(system_dir, entry)
        if os.path.isdir(full) and "work instruction" in entry.lower():
            candidates.append(full)
    wi = candidates[0] if candidates else os.path.join(system_dir, "Work Instructions")

    active = os.path.join(wi, "active")
    processed = None
    if os.path.isdir(wi):
        for entry in os.listdir(wi):
            low = entry.lower()
            full = os.path.join(wi, entry)
            if not os.path.isdir(full):
                continue
            if low == "active":
                active = full
            elif "process" in low:
                processed = full
    if processed is None:
        processed = os.path.join(wi, "_processed")
    return active, processed


# ----------------------------------------------------------------------------
# Travel sheet parsing
# ----------------------------------------------------------------------------

STATE_MARKERS = {
    "blocked": "blocked",
    "looped back": "loopback",
    "awaiting human": "review",
    "deployed": "running",
    "retired": "retired",
    "in progress": "active",
}


def parse_travel_sheet(ts_path):
    """Pull the bits the dashboard cares about from a travel sheet."""
    info = {
        "name": None,
        "type": None,
        "summary": None,
        "state": None,
        "status": "unknown",
        "next_action": None,
        "last_updated": None,
        "flags": [],
    }
    try:
        with open(ts_path, "r", encoding="utf-8") as f:
            text = f.read()
    except Exception:
        return info

    def field(label):
        m = re.search(r"\*\*%s:?\*\*\s*(.+)" % re.escape(label), text)
        return m.group(1).strip() if m else None

    info["name"] = field("Name")
    info["type"] = field("Type")
    info["summary"] = field("One-line summary")
    info["state"] = field("State")
    info["next_action"] = field("Next action")
    info["last_updated"] = field("Last updated")

    state_l = (info["state"] or "").lower()
    info["status"] = "unknown"
    for needle, marker in STATE_MARKERS.items():
        if needle in state_l:
            info["status"] = marker
            break

    # Notable Flags: bullet lines between '## Notable Flags' and next heading.
    fm = re.search(r"##\s*Notable Flags(.*?)(?:\n##\s|\Z)", text, re.S)
    if fm:
        for line in fm.group(1).splitlines():
            line = line.strip()
            if line.startswith("- ") and "[flag," not in line:
                info["flags"].append(line[2:].strip())
    return info


# ----------------------------------------------------------------------------
# Tree scan
# ----------------------------------------------------------------------------

def list_docs(system_dir):
    """Return a list of {path, label, group} for every readable doc in a
    system folder, grouped for the detail view."""
    docs = []
    ts = os.path.join(system_dir, "travel-sheet.md")
    if os.path.isfile(ts):
        docs.append({"path": rel(ts), "label": "travel-sheet.md", "group": "Travel Sheet"})

    active, processed = find_work_instructions(system_dir)
    for grp, folder in (("Active", active), ("Processed", processed)):
        if folder and os.path.isdir(folder):
            for entry in sorted(os.listdir(folder)):
                full = os.path.join(folder, entry)
                if os.path.isfile(full) and entry.lower().endswith((".md", ".txt")):
                    docs.append({"path": rel(full), "label": entry, "group": grp})

    # System/ outputs and References/ — list md/txt only, shallow.
    for grp, name in (("System", "system"), ("References", "_references"),
                      ("References", "References")):
        folder = None
        for entry in os.listdir(system_dir):
            if entry.lower() == name.lower() and os.path.isdir(os.path.join(system_dir, entry)):
                folder = os.path.join(system_dir, entry)
                break
        if folder:
            for dirpath, _dirs, files in os.walk(folder):
                for entry in sorted(files):
                    if entry.lower().endswith((".md", ".txt")):
                        full = os.path.join(dirpath, entry)
                        docs.append({"path": rel(full), "label": rel(full).split("/", )[-1],
                                     "group": grp})
    return docs


def scan_systems():
    """Find every system (folder with a travel-sheet.md) sitting in a known
    station, plus field-service sub-stations."""
    systems = []
    search_roots = list(ALL_STATIONS) + [
        "03_deployment/02_field-service/01_scope",
        "03_deployment/02_field-service/02_retrofit",
        "03_deployment/02_field-service/03_test",
        "03_deployment/02_field-service/04_acceptance",
    ]
    for station in search_roots:
        station_abs = safe_abs(station)
        if not os.path.isdir(station_abs):
            continue
        for entry in sorted(os.listdir(station_abs)):
            sys_dir = os.path.join(station_abs, entry)
            ts = os.path.join(sys_dir, "travel-sheet.md")
            if os.path.isdir(sys_dir) and os.path.isfile(ts):
                info = parse_travel_sheet(ts)
                info["name"] = info["name"] or entry
                info["folder"] = entry
                info["station"] = station
                info["path"] = rel(sys_dir)
                info["docs"] = list_docs(sys_dir)
                # pending supplemental comments?
                active, _ = find_work_instructions(sys_dir)
                info["has_comments"] = os.path.isfile(os.path.join(active, SUPPLEMENTAL_FILE))
                # position in the forward line for the diagram
                info["seq"] = STATION_SEQUENCE.index(station) if station in STATION_SEQUENCE else -1
                info["next_station"] = (STATION_SEQUENCE[info["seq"] + 1]
                                        if 0 <= info["seq"] < len(STATION_SEQUENCE) - 1 else None)
                info["mtime"] = folder_mtime(sys_dir)
                systems.append(info)
    return systems


def folder_mtime(path):
    """Newest file-modification time anywhere inside a system folder. Used to
    decide which system is 'active' (most recently worked on)."""
    newest = os.path.getmtime(path)
    try:
        for dirpath, _dirs, files in os.walk(path):
            for f in files:
                try:
                    m = os.path.getmtime(os.path.join(dirpath, f))
                    if m > newest:
                        newest = m
                except OSError:
                    pass
    except OSError:
        pass
    return newest


def build_state():
    systems = scan_systems()
    counts = {
        "total": len(systems),
        "blocked": sum(1 for s in systems if s["status"] == "blocked"),
        "review": sum(1 for s in systems if s["status"] == "review"),
    }
    # The active system = most recently modified. Flag it for the status strip.
    active_path = None
    if systems:
        active = max(systems, key=lambda s: s.get("mtime", 0))
        active_path = active["path"]
        for s in systems:
            s["active"] = (s["path"] == active_path)
    return {
        "root": ROOT,
        "today": date.today().isoformat(),
        "active_system": active_path,
        "phases": [{"name": n, "stations": [
            {"path": st, "label": STATION_LABELS.get(st, st)} for st in stations]}
            for n, stations in PHASES],
        "systems": systems,
        "counts": counts,
    }


# ----------------------------------------------------------------------------
# Mutations: save doc, add comment, handoff
# ----------------------------------------------------------------------------

def save_doc(rel_path, content):
    target = safe_abs(rel_path)
    if not os.path.isfile(target):
        raise ValueError("Not an existing file: %s" % rel_path)
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    return {"ok": True, "path": rel(target)}


def add_comment(system_path, text):
    """Append a timestamped supplemental comment into the system's active
    work-instructions folder."""
    sys_dir = safe_abs(system_path)
    active, _ = find_work_instructions(sys_dir)
    os.makedirs(active, exist_ok=True)
    note_path = os.path.join(active, SUPPLEMENTAL_FILE)
    stamp = date.today().isoformat()
    block = "\n### [%s] Supplemental comment (Floor Monitor)\n%s\n" % (stamp, text.strip())
    header = ""
    if not os.path.isfile(note_path):
        header = ("# Supplemental Notes\n\n"
                  "<!-- Comments attached from the Floor Monitor control panel. "
                  "These ride with the system unless dropped at handoff. -->\n")
    with open(note_path, "a", encoding="utf-8", newline="\n") as f:
        f.write(header + block)
    return {"ok": True, "path": rel(note_path)}


def update_current_status(text, next_station):
    """Rewrite the Current Status block fields in a travel sheet body."""
    today = date.today().isoformat()

    def repl(label, value, body):
        pattern = r"(\*\*%s:?\*\*\s*).*" % re.escape(label)
        if re.search(pattern, body):
            return re.sub(pattern, lambda m: m.group(1) + value, body, count=1)
        return body

    text = repl("Current station", "`%s`" % next_station, text)
    text = repl("Last updated", today, text)
    text = repl("State", "in progress", text)
    return text


def append_station_log(text, exited_station, note):
    """Append a Station Log entry for the station being exited."""
    today = date.today().isoformat()
    note = note.strip() if note else "Advanced to next station via Floor Monitor (manual override — gate check not run)."
    entry = (
        "\n### [%s] — `%s`\n"
        "- **Produced:** [manual handoff via Floor Monitor]\n"
        "- **Consumed:** —\n"
        "- **Result:** passed\n"
        "- **Notes:** %s\n" % (today, exited_station, note)
    )
    # Insert before the trailing HTML comment if present, else append.
    marker = "<!-- Append further entries below"
    idx = text.find(marker)
    if idx != -1:
        return text[:idx] + entry + "\n" + text[idx:]
    return text.rstrip() + "\n" + entry


def handoff(system_path, note, carry_comments):
    """Move a system to the next station and update its travel sheet."""
    sys_dir = safe_abs(system_path)
    parent = os.path.dirname(sys_dir)
    station = rel(parent)
    if station not in STATION_SEQUENCE:
        raise ValueError("System is not on the main line; advance it from an agent session.")
    seq = STATION_SEQUENCE.index(station)
    if seq >= len(STATION_SEQUENCE) - 1:
        raise ValueError("Already at the final station on the line.")
    next_station = STATION_SEQUENCE[seq + 1]

    folder_name = os.path.basename(sys_dir)
    dest_station_abs = safe_abs(next_station)
    os.makedirs(dest_station_abs, exist_ok=True)
    dest = os.path.join(dest_station_abs, folder_name)
    if os.path.exists(dest):
        raise ValueError("A system named '%s' already exists at %s." % (folder_name, next_station))

    # Drop supplemental notes into _processed if not carried forward.
    if not carry_comments:
        active, processed = find_work_instructions(sys_dir)
        note_path = os.path.join(active, SUPPLEMENTAL_FILE)
        if os.path.isfile(note_path):
            os.makedirs(processed, exist_ok=True)
            shutil.move(note_path, os.path.join(processed, SUPPLEMENTAL_FILE))

    # Update the travel sheet before the move.
    ts_path = os.path.join(sys_dir, "travel-sheet.md")
    if os.path.isfile(ts_path):
        with open(ts_path, "r", encoding="utf-8") as f:
            text = f.read()
        text = update_current_status(text, next_station)
        text = append_station_log(text, station, note)
        with open(ts_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)

    shutil.move(sys_dir, dest)
    return {"ok": True, "from": station, "to": next_station, "path": rel(dest)}


# ----------------------------------------------------------------------------
# HTTP handler
# ----------------------------------------------------------------------------

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass  # quiet

    def _send_json(self, obj, code=200):
        body = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_html(self, html):
        body = html.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_body(self):
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length) if length else b"{}"
        return json.loads(raw.decode("utf-8") or "{}")

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path
        try:
            if path == "/":
                self._send_html(PAGE)
            elif path == "/api/state":
                self._send_json(build_state())
            elif path == "/api/doc":
                qs = parse_qs(parsed.query)
                rel_path = unquote(qs.get("path", [""])[0])
                target = safe_abs(rel_path)
                with open(target, "r", encoding="utf-8", errors="replace") as f:
                    content = f.read()
                self._send_json({"path": rel(target), "content": content})
            else:
                self._send_json({"error": "not found"}, 404)
        except Exception as e:
            self._send_json({"error": str(e)}, 400)

    def do_POST(self):
        path = urlparse(self.path).path
        try:
            data = self._read_body()
            if path == "/api/save":
                self._send_json(save_doc(data["path"], data["content"]))
            elif path == "/api/comment":
                self._send_json(add_comment(data["system"], data["text"]))
            elif path == "/api/handoff":
                self._send_json(handoff(data["system"], data.get("note", ""),
                                        bool(data.get("carry_comments", True))))
            else:
                self._send_json({"error": "not found"}, 404)
        except Exception as e:
            self._send_json({"error": str(e)}, 400)


# ----------------------------------------------------------------------------
# Frontend (blueprint aesthetic) — single embedded page
# ----------------------------------------------------------------------------

PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Don's Factory — Floor Monitor</title>
<style>
  :root{
    --blue:#0e3a63; --blue-deep:#0a2c4c; --line:#9fc4e8; --line-soft:rgba(159,196,232,.28);
    --ink:#eaf3fc; --accent:#ffd66b; --green:#7ee0a8; --amber:#ffce5c; --red:#ff8d7a;
    --grey:#9fb6cc;
    /* panel: 80% opaque deep blue so text sits on a block, grid only faintly shows */
    --panel:rgba(7,28,49,.8);
  }
  *{box-sizing:border-box}
  html,body{margin:0;height:100%}
  body{
    background:var(--blue);
    color:var(--ink);
    font-family:"Courier New",ui-monospace,Menlo,Consolas,monospace;
    background-image:
      linear-gradient(var(--line-soft) 1px, transparent 1px),
      linear-gradient(90deg, var(--line-soft) 1px, transparent 1px);
    background-size:26px 26px;
  }
  header{
    display:flex;align-items:stretch;justify-content:space-between;
    border-bottom:2px solid var(--line);
    padding:0;
    background:var(--panel);
  }
  .titleblock{padding:14px 22px}
  .titleblock h1{margin:0;font-size:18px;letter-spacing:3px;font-weight:700}
  .titleblock .sub{font-size:11px;letter-spacing:2px;color:var(--grey);margin-top:3px}
  .meta{
    display:flex;align-items:center;gap:0;border-left:2px solid var(--line);
  }
  .meta .cell{padding:10px 18px;border-left:1px solid var(--line-soft);text-align:center;min-width:78px}
  .meta .cell .n{font-size:20px;font-weight:700}
  .meta .cell .l{font-size:9px;letter-spacing:1.5px;color:var(--grey);margin-top:2px}
  .meta .cell.warn .n{color:var(--red)}
  .meta .cell.rev .n{color:var(--amber)}

  .statusbar{
    display:flex;align-items:center;gap:14px;flex-wrap:wrap;
    background:var(--panel);border-bottom:2px solid var(--line);
    padding:8px 22px;font-size:12px;letter-spacing:1px;
  }
  .statusbar .seg{display:flex;align-items:center;gap:7px}
  .statusbar .seg .dot{margin:0}
  .statusbar .sysname{font-weight:700}
  .statusbar .at{color:var(--grey)}
  .statusbar .sep{color:var(--line-soft);font-weight:700}
  .statusbar .idle{color:var(--grey);font-style:italic}
  .statusbar .clock{margin-left:auto;color:var(--line);letter-spacing:2px;font-weight:700}
  .statusbar .state-blocked{color:var(--red)}
  .statusbar .state-review,.statusbar .state-loopback{color:var(--amber)}
  .statusbar .state-active,.statusbar .state-running{color:var(--green)}
  .card-active{outline:2px solid var(--accent);outline-offset:1px;
    box-shadow:0 0 0 1px var(--accent) inset}

  main{padding:26px 22px 60px}
  .phase{margin-bottom:30px}
  .phase-title{font-size:11px;letter-spacing:3px;color:var(--line);margin:0 0 10px;
    border-bottom:1px dashed var(--line-soft);padding:6px 12px;background:var(--panel);
    border-radius:3px 3px 0 0}
  .line{display:flex;align-items:flex-start;gap:0;overflow-x:auto;padding-bottom:6px}
  .station{min-width:172px;flex:1 0 172px;position:relative;padding:0 6px}
  .station + .station::before{
    content:"";position:absolute;left:-6px;top:26px;width:12px;height:2px;background:var(--line);
  }
  .station-node{
    border:2px solid var(--line);border-radius:3px;padding:8px 10px;text-align:center;
    background:var(--panel);position:relative;
  }
  .station-node .sname{font-size:12px;letter-spacing:1.5px;font-weight:700}
  .station-node .scount{font-size:9px;color:var(--grey);letter-spacing:1px}
  .bay{margin-top:10px;display:flex;flex-direction:column;gap:8px;min-height:20px}
  .card{
    border:1.5px solid var(--line);border-left-width:5px;border-radius:3px;
    padding:7px 9px;cursor:pointer;background:rgba(14,58,99,.85);
    transition:transform .08s ease, box-shadow .08s ease;
  }
  .card:hover{transform:translateY(-1px);box-shadow:0 3px 0 rgba(159,196,232,.25)}
  .card .cn{font-size:12px;font-weight:700;letter-spacing:.5px;word-break:break-word}
  .card .ct{font-size:9px;color:var(--grey);margin-top:2px;letter-spacing:.5px}
  .card .badge{font-size:8px;letter-spacing:1px;margin-top:5px;display:inline-block}
  .st-active{border-left-color:var(--green)}
  .st-blocked{border-left-color:var(--red)}
  .st-review{border-left-color:var(--amber)}
  .st-loopback{border-left-color:var(--amber)}
  .st-running{border-left-color:var(--green)}
  .st-retired,.st-unknown{border-left-color:var(--grey)}
  .dot{display:inline-block;width:7px;height:7px;border-radius:50%;margin-right:5px;vertical-align:middle}
  .d-active,.d-running{background:var(--green)}
  .d-blocked{background:var(--red)}
  .d-review,.d-loopback{background:var(--amber)}
  .d-retired,.d-unknown{background:var(--grey)}
  .empty-line{color:var(--grey);font-size:11px;padding:8px 10px;font-style:italic;
    background:var(--panel);border-radius:3px;text-align:center}

  .legend{font-size:10px;color:var(--grey);letter-spacing:1px;margin-top:8px;
    background:var(--panel);padding:8px 12px;border-radius:3px;display:inline-block}
  .legend span{margin-right:16px}

  /* Detail drawer */
  .scrim{position:fixed;inset:0;background:rgba(4,18,33,.55);display:none}
  .scrim.open{display:block}
  .drawer{
    position:fixed;top:0;right:0;height:100%;width:min(640px,94vw);
    background:var(--blue-deep);border-left:2px solid var(--line);
    transform:translateX(100%);transition:transform .18s ease;display:flex;flex-direction:column;
    box-shadow:-8px 0 30px rgba(0,0,0,.4);
  }
  .drawer.open{transform:translateX(0)}
  .drawer header{border-bottom:2px solid var(--line);align-items:center}
  .drawer .dh{padding:14px 18px;flex:1}
  .drawer .dh h2{margin:0;font-size:16px;letter-spacing:1.5px;word-break:break-word}
  .drawer .dh .where{font-size:10px;color:var(--grey);letter-spacing:1px;margin-top:4px}
  .closex{background:none;border:none;color:var(--ink);font-size:24px;cursor:pointer;padding:14px 18px}
  .drawer .body{overflow-y:auto;padding:16px 18px;flex:1}
  .sect{margin-bottom:18px}
  .sect h3{font-size:10px;letter-spacing:2px;color:var(--line);margin:0 0 8px;
    border-bottom:1px dashed var(--line-soft);padding-bottom:4px}
  .doclist{display:flex;flex-wrap:wrap;gap:6px}
  .doclist button{
    background:rgba(14,58,99,.7);border:1px solid var(--line);color:var(--ink);
    font-family:inherit;font-size:10px;padding:5px 9px;border-radius:3px;cursor:pointer;letter-spacing:.5px}
  .doclist button:hover{background:var(--line);color:var(--blue-deep)}
  .doclist .grp-label{width:100%;font-size:9px;color:var(--grey);letter-spacing:1px;margin-top:6px}
  textarea{
    width:100%;background:#071f33;color:var(--ink);border:1px solid var(--line);border-radius:3px;
    font-family:inherit;font-size:12px;line-height:1.55;padding:10px;resize:vertical}
  .viewer{min-height:240px;white-space:pre-wrap}
  .btnrow{display:flex;gap:8px;margin-top:8px;flex-wrap:wrap}
  button.act{
    background:var(--line);border:none;color:var(--blue-deep);font-family:inherit;font-weight:700;
    font-size:11px;letter-spacing:1px;padding:8px 14px;border-radius:3px;cursor:pointer}
  button.act:hover{background:var(--accent)}
  button.ghost{background:none;border:1px solid var(--line);color:var(--ink)}
  button.ghost:hover{background:rgba(159,196,232,.15)}
  button.danger{background:var(--red);color:#330}
  button.danger:hover{background:#ffb3a3}
  .docmeta{font-size:10px;color:var(--grey);margin:6px 0;letter-spacing:.5px}
  .flagbox{font-size:11px;line-height:1.6}
  .flagbox .f{padding:5px 8px;border-left:3px solid var(--amber);background:rgba(255,206,92,.08);margin-bottom:5px}
  .warnline{font-size:10px;color:var(--amber);letter-spacing:.5px;margin-top:6px;line-height:1.5}
  label.ck{display:flex;align-items:center;gap:8px;font-size:11px;margin:8px 0;cursor:pointer}
  input[type=text]{width:100%;background:#071f33;color:var(--ink);border:1px solid var(--line);
    border-radius:3px;font-family:inherit;font-size:12px;padding:8px}
  .toast{position:fixed;bottom:18px;left:50%;transform:translateX(-50%);
    background:var(--line);color:var(--blue-deep);padding:10px 18px;border-radius:3px;
    font-size:11px;letter-spacing:1px;font-weight:700;opacity:0;transition:opacity .2s;pointer-events:none}
  .toast.show{opacity:1}
  .toast.err{background:var(--red)}
  .refresh{background:none;border:1px solid var(--line);color:var(--ink);font-family:inherit;
    font-size:10px;letter-spacing:1px;padding:6px 12px;border-radius:3px;cursor:pointer;margin-left:14px}
  .refresh:hover{background:rgba(159,196,232,.15)}
</style>
</head>
<body>
<header>
  <div class="titleblock">
    <h1>DON'S FACTORY</h1>
    <div class="sub">FLOOR MONITOR &amp; CONTROL PANEL · BLUEPRINT VIEW
      <button class="refresh" id="refreshBtn">⟳ REFRESH</button></div>
  </div>
  <div class="meta" id="meta"></div>
</header>
<div class="statusbar" id="statusbar"></div>
<main id="board"></main>

<div class="scrim" id="scrim"></div>
<aside class="drawer" id="drawer">
  <header>
    <div class="dh"><h2 id="dTitle">—</h2><div class="where" id="dWhere"></div></div>
    <button class="closex" id="closeBtn">×</button>
  </header>
  <div class="body" id="dBody"></div>
</aside>
<div class="toast" id="toast"></div>

<script>
const $ = (s,el=document)=>el.querySelector(s);
let STATE=null, CURRENT=null, OPEN_DOC=null;

function toast(msg, err=false){
  const t=$("#toast"); t.textContent=msg; t.className="toast show"+(err?" err":"");
  setTimeout(()=>t.className="toast",2200);
}
async function api(url,opts){ const r=await fetch(url,opts); const j=await r.json();
  if(j.error) throw new Error(j.error); return j; }

async function load(){
  STATE=await api("/api/state");
  renderMeta(); renderStatusbar(); renderBoard();
  if(CURRENT){ const s=STATE.systems.find(x=>x.path===CURRENT.path); if(s){CURRENT=s; openDrawer(s,true);} }
}
function renderMeta(){
  const c=STATE.counts;
  $("#meta").innerHTML=`
    <div class="cell"><div class="n">${c.total}</div><div class="l">SYSTEMS</div></div>
    <div class="cell rev"><div class="n">${c.review}</div><div class="l">AT HUMAN</div></div>
    <div class="cell warn"><div class="n">${c.blocked}</div><div class="l">BLOCKED</div></div>
    <div class="cell"><div class="n">${STATE.today.slice(5)}</div><div class="l">${STATE.today.slice(0,4)}</div></div>`;
}
function renderStatusbar(){
  const sb=$("#statusbar");
  const a=(STATE.systems||[]).find(s=>s.active);
  let left;
  if(a){
    const st=a.status||"unknown";
    left=`<div class="seg"><span class="dot d-${st}"></span>
      <span class="sysname">${esc(a.name||a.folder)}</span>
      <span class="at">@</span> ${esc(labelFor(a.station))}
      <span class="sep">·</span> <span class="state-${st}">${esc(a.state||st)}</span></div>
      <span class="at" style="font-size:9px;letter-spacing:1px">most recently edited</span>`;
  } else {
    left=`<div class="seg idle">🏭 Don's Factory · no active systems</div>`;
  }
  sb.innerHTML=left+`<span class="clock" id="sbClock"></span>`;
  tickClock();
}
function tickClock(){
  const c=$("#sbClock"); if(!c) return;
  const d=new Date();
  const hh=String(d.getHours()).padStart(2,"0"), mm=String(d.getMinutes()).padStart(2,"0"),
        ss=String(d.getSeconds()).padStart(2,"0");
  c.textContent=`${STATE?STATE.today:""} · ${hh}:${mm}:${ss}`;
}
function cardHtml(s){
  const badge = s.has_comments ? `<span class="badge">✎ notes attached</span>` : "";
  const st = s.status||"unknown";
  return `<div class="card st-${st}${s.active?" card-active":""}" data-path="${s.path}">
    <div class="cn">${esc(s.name||s.folder)}</div>
    <div class="ct">${esc(s.type||"—")}</div>
    <div class="badge"><span class="dot d-${st}"></span>${(s.state||st)}</div>
    ${badge}
  </div>`;
}
function renderBoard(){
  const byStation={};
  STATE.systems.forEach(s=>{ (byStation[s.station]=byStation[s.station]||[]).push(s); });
  let html="";
  STATE.phases.forEach(ph=>{
    html+=`<div class="phase"><div class="phase-title">${ph.name}</div><div class="line">`;
    ph.stations.forEach(st=>{
      const list=byStation[st.path]||[];
      html+=`<div class="station"><div class="station-node">
        <div class="sname">${st.label}</div>
        <div class="scount">${list.length} system${list.length===1?"":"s"}</div></div>
        <div class="bay">${list.length?list.map(cardHtml).join(""):'<div class="empty-line">— empty —</div>'}</div>
      </div>`;
    });
    html+=`</div></div>`;
  });
  html+=`<div class="legend">
    <span><span class="dot d-active"></span>in progress</span>
    <span><span class="dot d-review"></span>awaiting human</span>
    <span><span class="dot d-blocked"></span>blocked</span>
    <span><span class="dot d-running"></span>deployed</span>
    <span><span class="dot d-retired"></span>retired/unknown</span></div>`;
  $("#board").innerHTML=html;
  document.querySelectorAll(".card").forEach(c=>c.onclick=()=>{
    const s=STATE.systems.find(x=>x.path===c.dataset.path); CURRENT=s; openDrawer(s);
  });
}
function esc(s){return (s||"").replace(/[&<>"]/g,m=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[m]));}

function openDrawer(s, keepDoc=false){
  $("#dTitle").textContent=s.name||s.folder;
  $("#dWhere").textContent=s.path;
  const groups={};
  s.docs.forEach(d=>{ (groups[d.group]=groups[d.group]||[]).push(d); });
  let docHtml="";
  Object.keys(groups).forEach(g=>{
    docHtml+=`<div class="grp-label">${g}</div>`;
    groups[g].forEach(d=>{ docHtml+=`<button data-path="${d.path}">${esc(d.label)}</button>`; });
  });
  const flags=(s.flags||[]).filter(f=>f);
  const flagHtml=flags.length?`<div class="sect"><h3>NOTABLE FLAGS</h3><div class="flagbox">${
    flags.map(f=>`<div class="f">${esc(f)}</div>`).join("")}</div></div>`:"";
  const nextLabel = s.next_station ? labelFor(s.next_station) : null;
  const handoffHtml = nextLabel ? `
    <div class="sect"><h3>HAND OFF → ${nextLabel.toUpperCase()}</h3>
      <input type="text" id="hoNote" placeholder="Handoff note (goes into the Station Log)…">
      <label class="ck"><input type="checkbox" id="hoCarry" ${s.has_comments?"checked":""}>
        Carry supplemental notes forward${s.has_comments?"":" (none attached)"}</label>
      <div class="btnrow"><button class="act danger" id="hoBtn">⏵ ADVANCE TO ${nextLabel.toUpperCase()}</button></div>
      <div class="warnline">⚠ Manual override. This moves the folder and writes the travel sheet,
        but does NOT run the station's “Done Looks Like” gate check. Use an agent session for gated advancement.</div>
    </div>` : `<div class="sect"><h3>HAND OFF</h3>
      <div class="warnline">End of the main line (or off-line station). Advance from an agent session.</div></div>`;

  $("#dBody").innerHTML=`
    <div class="sect"><h3>SUMMARY</h3>
      <div class="docmeta">${esc(s.summary||"—")}</div>
      <div class="docmeta">State: ${esc(s.state||"—")} · Next: ${esc(s.next_action||"—")}</div>
    </div>
    ${flagHtml}
    <div class="sect"><h3>DOCUMENTS</h3><div class="doclist" id="docList">${docHtml||'<span class="empty-line">no docs</span>'}</div>
      <div id="docView"></div></div>
    <div class="sect"><h3>ATTACH COMMENT</h3>
      <textarea id="cmt" rows="3" placeholder="Supplemental comment — saved to the system and (optionally) carried to the next station…"></textarea>
      <div class="btnrow"><button class="act" id="cmtBtn">＋ ATTACH</button></div>
    </div>
    ${handoffHtml}`;

  document.querySelectorAll("#docList button").forEach(b=>b.onclick=()=>loadDoc(b.dataset.path));
  $("#cmtBtn").onclick=attachComment;
  if($("#hoBtn")) $("#hoBtn").onclick=doHandoff;
  if(keepDoc && OPEN_DOC){ loadDoc(OPEN_DOC); } else { OPEN_DOC=null; }
  $("#scrim").classList.add("open"); $("#drawer").classList.add("open");
}
function labelFor(stationPath){
  for(const ph of STATE.phases) for(const st of ph.stations) if(st.path===stationPath) return st.label;
  return stationPath;
}
async function loadDoc(path){
  OPEN_DOC=path;
  try{
    const j=await api("/api/doc?path="+encodeURIComponent(path));
    $("#docView").innerHTML=`
      <div class="docmeta">${esc(j.path)}</div>
      <textarea id="docEdit" rows="16">${esc(j.content)}</textarea>
      <div class="btnrow">
        <button class="act" id="saveDoc">💾 SAVE</button>
        <button class="ghost" id="reloadDoc">⟳ RELOAD</button>
      </div>`;
    $("#saveDoc").onclick=async()=>{
      try{ await api("/api/save",{method:"POST",headers:{"Content-Type":"application/json"},
        body:JSON.stringify({path:path,content:$("#docEdit").value})});
        toast("Saved "+path.split("/").pop());
      }catch(e){toast(e.message,true);}
    };
    $("#reloadDoc").onclick=()=>loadDoc(path);
  }catch(e){ $("#docView").innerHTML=`<div class="warnline">${esc(e.message)}</div>`; }
}
async function attachComment(){
  const text=$("#cmt").value.trim(); if(!text){toast("Nothing to attach",true);return;}
  try{
    await api("/api/comment",{method:"POST",headers:{"Content-Type":"application/json"},
      body:JSON.stringify({system:CURRENT.path,text:text})});
    $("#cmt").value=""; toast("Comment attached"); await load();
  }catch(e){toast(e.message,true);}
}
async function doHandoff(){
  const next=labelFor(CURRENT.next_station);
  if(!confirm(`Advance “${CURRENT.name||CURRENT.folder}” to ${next}?\n\nThis moves the folder and writes the travel sheet. Manual override — no gate check.`)) return;
  const note=$("#hoNote").value;
  const carry=$("#hoCarry").checked;
  try{
    const r=await api("/api/handoff",{method:"POST",headers:{"Content-Type":"application/json"},
      body:JSON.stringify({system:CURRENT.path,note:note,carry_comments:carry})});
    toast(`Moved → ${next}`); closeDrawer(); await load();
  }catch(e){toast(e.message,true);}
}
function closeDrawer(){ $("#scrim").classList.remove("open"); $("#drawer").classList.remove("open"); CURRENT=null; OPEN_DOC=null; }
$("#closeBtn").onclick=closeDrawer; $("#scrim").onclick=closeDrawer;
$("#refreshBtn").onclick=load;
document.addEventListener("keydown",e=>{ if(e.key==="Escape") closeDrawer(); });
load(); setInterval(()=>{ if(!CURRENT) load(); }, 8000); setInterval(tickClock,1000);
</script>
</body>
</html>
"""


# ----------------------------------------------------------------------------
# Entry point
# ----------------------------------------------------------------------------

def lan_ip():
    """Best-effort local network IP for building a phone-reachable URL.
    Opens a throwaway UDP socket to a public address (no traffic is sent) so the
    OS reveals which interface/IP it would route through. Falls back to hostname
    resolution, then localhost."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
        finally:
            s.close()
    except Exception:
        try:
            return socket.gethostbyname(socket.gethostname())
        except Exception:
            return "127.0.0.1"


def main():
    global PORT, HOST
    args = [a for a in sys.argv[1:]]
    if args and args[0] == "local":
        HOST = "127.0.0.1"
        args = args[1:]
    if args:
        try:
            PORT = int(args[0])
        except ValueError:
            pass
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    local_url = "http://127.0.0.1:%d" % PORT
    print("Don's Factory — Floor Monitor")
    print("Serving %s" % ROOT)
    print("On this PC:  %s" % local_url)
    if HOST == "0.0.0.0":
        print("On your phone (same Wi-Fi):  http://%s:%d" % (lan_ip(), PORT))
        print("  (if it won't load, allow Python through the Windows firewall — see below)")
    print("Ctrl+C to stop")
    try:
        webbrowser.open(local_url)
    except Exception:
        pass
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
        server.shutdown()


if __name__ == "__main__":
    main()

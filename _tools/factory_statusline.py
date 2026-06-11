#!/usr/bin/env python3
"""
Don's Factory - Claude Code status line
=======================================
Renders the footer bar for Claude Code sessions inside the factory:

    🏭 <system> · <station> · <state>   │   <model> · ctx <pct>% <bar>   │   HH:MM

Wired in via the project's .claude/settings.json "statusLine" command. Reads
the session JSON Claude Code pipes to stdin, scans the factory for the system
you most recently edited, and prints one line. Reuses factory_monitor's
station map and travel-sheet parser so there is one source of truth.

"Current system" = the system whose folder holds the most recently modified
file (or, if the session's cwd is inside a system folder, that one). The
statusLine payload does not include which file is open in the IDE, so we key
off recent edits — which tracks what you are actively working on.

The script must never error out (that blanks the status line), so everything
is wrapped defensively and always prints something.
"""

import json
import os
import sys
from datetime import datetime

# Make factory_monitor importable (same folder) and reuse its constants/parsers.
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

try:
    import factory_monitor as fm
except Exception:
    fm = None

# ANSI — kept simple; Claude Code renders these in the footer.
CYAN = "\033[36m"; GREEN = "\033[32m"; YELLOW = "\033[33m"; RED = "\033[31m"
DIM = "\033[2m"; BOLD = "\033[1m"; RESET = "\033[0m"


def find_systems():
    """Return list of (name, station_path, state, status, mtime, folder_abs)."""
    if fm is None:
        return []
    out = []
    search = list(fm.ALL_STATIONS) + [
        "03_deployment/02_field-service/01_scope",
        "03_deployment/02_field-service/02_retrofit",
        "03_deployment/02_field-service/03_test",
        "03_deployment/02_field-service/04_acceptance",
    ]
    for station in search:
        station_abs = os.path.join(fm.ROOT, station.replace("/", os.sep))
        if not os.path.isdir(station_abs):
            continue
        for entry in os.listdir(station_abs):
            sys_dir = os.path.join(station_abs, entry)
            ts = os.path.join(sys_dir, "travel-sheet.md")
            if os.path.isdir(sys_dir) and os.path.isfile(ts):
                info = fm.parse_travel_sheet(ts)
                out.append({
                    "name": info.get("name") or entry,
                    "station": station,
                    "state": info.get("state") or "—",
                    "status": info.get("status") or "unknown",
                    "mtime": folder_mtime(sys_dir),
                    "dir": os.path.abspath(sys_dir),
                })
    return out


def folder_mtime(path):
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


def system_for_cwd(systems, cwd):
    """If cwd sits inside one of the system folders, return that system."""
    if not cwd:
        return None
    cwd_abs = os.path.abspath(cwd)
    best = None
    for s in systems:
        d = s["dir"]
        if cwd_abs == d or cwd_abs.startswith(d + os.sep):
            # deepest match wins
            if best is None or len(d) > len(best["dir"]):
                best = s
    return best


def color_for_status(status):
    return {"blocked": RED, "review": YELLOW, "loopback": YELLOW,
            "active": CYAN, "running": GREEN, "retired": DIM}.get(status, CYAN)


def ctx_bar(pct, width=8):
    pct = max(0, min(100, int(pct)))
    filled = round(pct / 100 * width)
    color = RED if pct >= 90 else YELLOW if pct >= 70 else GREEN
    return color + ("█" * filled) + DIM + ("░" * (width - filled)) + RESET


def label_for(station):
    if fm and station in fm.STATION_LABELS:
        return fm.STATION_LABELS[station]
    return station.split("/")[-1] if station else "—"


def main():
    # --- read session JSON (never fatal) ---
    try:
        data = json.load(sys.stdin)
    except Exception:
        data = {}

    model = (data.get("model") or {}).get("display_name") or "Claude"
    cwd = data.get("cwd") or (data.get("workspace") or {}).get("current_dir")
    cw = data.get("context_window") or {}
    pct_raw = cw.get("used_percentage")
    pct = int(pct_raw) if isinstance(pct_raw, (int, float)) else None

    # --- factory segment ---
    fac = ""
    try:
        systems = find_systems()
        if systems:
            active = system_for_cwd(systems, cwd) or max(systems, key=lambda s: s["mtime"])
            col = color_for_status(active["status"])
            fac = "%s🏭 %s%s%s · %s%s · %s%s" % (
                DIM, RESET, col + BOLD, active["name"], RESET + col,
                label_for(active["station"]), active["state"], RESET)
        else:
            fac = "%s🏭 Don's Factory · idle%s" % (DIM, RESET)
    except Exception:
        fac = "%s🏭 Don's Factory%s" % (DIM, RESET)

    # --- model + context segment ---
    if pct is not None:
        mc = model + " · " + ctx_bar(pct) + " %d%%" % pct
    else:
        mc = model

    clock = datetime.now().strftime("%H:%M")
    sep = "  %s│%s  " % (DIM, RESET)
    print(fac + sep + mc + sep + DIM + clock + RESET)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        # Absolute last resort — keep the bar from going blank.
        print("🏭 Don's Factory")

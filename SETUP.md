# Setup

Don's Factory is markdown plus two small Python tools. There is nothing to compile and no dependencies to install. Setup is: clone it, point your agent at it, and (optionally) enable the status line and dashboard.

---

## 1. Requirements

- **An agent runtime** that can read files in a directory and spawn sub-agents — e.g. [Claude Code](https://claude.com/claude-code). The factory is model-agnostic; any equivalent runtime works.
- **Python 3.8+** — *only* for the optional `_tools/` (status line + dashboard). The factory itself needs no Python.

---

## 2. Clone

```bash
git clone <your-fork-url> dons-factory
cd dons-factory
```

You can put the folder anywhere. The tools and the status line resolve paths relative to the repo, so there is nothing to reconfigure after cloning.

---

## 3. Point your agent at it

Open the repo root with your agent. On entry it loads `CLAUDE.md`, which redirects to `AGENTS.md` (the operating doctrine). That's the whole orientation step.

If your runtime expects a different entry filename than `CLAUDE.md`, add a one-line redirect file pointing at `AGENTS.md` — that is the only runtime-specific glue the factory needs.

---

## 4. (Optional) Status line — Claude Code

`.claude/settings.json` wires `_tools/factory_statusline.py` as a Claude Code status line. It uses `$CLAUDE_PROJECT_DIR`, so it works wherever you cloned the repo — **no edits needed**. Confirm Python is on your PATH:

```bash
python --version    # or: python3 --version
```

If your `python` executable is named `python3`, edit the one line in `.claude/settings.json` accordingly.

---

## 5. (Optional) Floor dashboard

A live HTML control panel showing every system on the line and where it sits:

```bash
python _tools/factory_monitor.py          # binds 0.0.0.0:4848 (reachable on your LAN)
python _tools/factory_monitor.py local    # binds 127.0.0.1 only
```

Then open the URL it prints (default `http://127.0.0.1:4848`). The dashboard can read/edit a system's docs and hand a system to the next station.

> **Security note:** by default the monitor binds to all interfaces and has **no authentication** — it exposes edit and handoff actions. Run it only on networks you trust, or use the `local` argument to bind to localhost.

---

## 6. (Optional) Multi-model dispatch

By default the factory floor uses native sub-agents — nothing to set up. If you want to route build vs. verify to different models via an external dispatch CLI, see the "Optional: multi-model dispatch" section of [`_config/build-conventions.md`](_config/build-conventions.md). Set the two environment paths it describes to your own install; the factory ships with **no hardcoded paths**.

---

## 7. Run your first system

```
1. Copy _templates/project-template/ into 01_design/01_scope/ and rename it (e.g. my-first-system).
2. Drop any source material into its References/.
3. Tell your agent: "Run the 01_scope station for my-first-system."
4. It writes scope.md, updates the travel sheet, and moves the folder to 02_design/.
5. Continue down the line, one station at a time.
```

See [`README.md`](README.md) for the mental model and [`AGENTS.md`](AGENTS.md) for the full doctrine.

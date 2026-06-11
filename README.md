# Don's Factory

A manufacturing-style workspace for building "systems" with an AI agent.

A **system** is any artifact, workflow, or bundle of files that fits in a folder — an app, a content piece, a research kit, a script bundle, a workflow. Anything you can deliver. Don's Factory takes a system from idea to deployment through a fixed sequence of **stations**, where every station produces a defined document, every step is logged on a travel sheet, and every handoff is explicit.

It's inspired by lean manufacturing. The structure is the framework; the specifics live in the station contracts, the templates, and the configs — all of which you can edit.

> **The whole factory is markdown plus two small Python tools.** It is model-agnostic by design: any agent runtime that can read files and spawn sub-agents can run it. There are **no hardcoded paths** — drop it anywhere.

---

## The 30-second mental model

```
Idea ──► 01_design ──► 02_factory-floor ──► 03_deployment ──► Live
         (scope,       (build, QA,          (live, field
          brief,        test, accept)        service, retire)
          review,
          kickoff)
```

- Every numbered leaf folder is a **station**. A system lives in exactly one station at a time.
- **Moving to the next station is a literal folder move.** The system's path *is* its state.
- A **travel sheet** rides with each system as its running log — the one document that persists across every station.
- Each station runs with **fresh context** and reads only what its contract (`CONTEXT.MD`) names. Clean handoffs are enforced the way a real factory enforces them: the next station only knows what the paperwork tells it.

Read [`AGENTS.md`](AGENTS.md) for the full operating doctrine and [`CONTEXT.md`](CONTEXT.md) for the stage map.

---

## Repo layout

```
dons-factory/
  AGENTS.md            # Operating doctrine. Start here. (model-agnostic)
  CONTEXT.md           # Stage map — how the 13 stations connect.
  CLAUDE.md            # One-line redirect to AGENTS.md (so Claude finds it).

  01_design/           # Phase 1: define the build.
  02_factory-floor/    # Phase 2: build, check, test, accept.
  03_deployment/       # Phase 3: live, field-service, retire.

  _config/             # Doctrine: quality bars, build rules, voice, domain refs.
  _templates/          # Document shapes the factory produces + a system skeleton.
  _tools/              # factory_monitor.py (live dashboard) + factory_statusline.py.
  .claude/             # Claude Code settings (path-relative statusline).
```

Stations ship **empty** — this is a clean factory. Your in-flight systems are *your* data; they live in the station folders as you create them.

---

## Quick start

1. **Clone and install** — see [`SETUP.md`](SETUP.md). (Python 3 for the optional tools; an agent runtime such as Claude Code.)
2. **Point your agent at the repo root.** It loads `CLAUDE.md` → `AGENTS.md` for orientation.
3. **Start a system:**
   - Create a folder under `01_design/01_scope/` using the skeleton in `_templates/project-template/`.
   - Drop any source/reference material into its `References/`.
   - Tell your agent: *"Run the `01_scope` station for `<system-name>`."* It follows the station contract, writes `scope.md`, updates the travel sheet, and moves the folder to `02_design/`.
4. **Walk it down the line.** Each station is a fresh task. The agent reads the contract at the folder's current location and picks up where the last station left off.

The factory floor runs entirely with **native sub-agents** by default — no external tools required. An **optional** multi-model dispatch mode (route build vs. verify to different models) is documented in [`_config/build-conventions.md`](_config/build-conventions.md).

---

## Customizing the factory

The factory itself is configurable without touching the framework:

- **Change what a station does** → edit that station's `CONTEXT.MD`.
- **Change quality bars / build rules / voice** → edit files in `_config/`.
- **Change document shapes** → edit `_templates/file-templates/`.
- **Add domain reference material** → drop files into `_config/design-resources/` or `_config/quality-resources/`.
- **Add a station** → see "When to Add Stations" in [`CONTEXT.md`](CONTEXT.md).

---

## Tools (optional)

- **`_tools/factory_statusline.py`** — a Claude Code status line showing what's in flight and where. Wired in `.claude/settings.json` via `$CLAUDE_PROJECT_DIR`, so it works wherever you clone the repo.
- **`_tools/factory_monitor.py`** — a live HTML dashboard of every system on the floor. Run `python _tools/factory_monitor.py`.

Both self-locate relative to their own path — no configuration needed.

---

## License

MIT — see [`LICENSE`](LICENSE).

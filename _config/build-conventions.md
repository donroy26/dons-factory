# Build Conventions — Dispatch Doctrine for the Factory Floor

**Layer:** L3 reference. Named by `blueprint.md` ("Config to Load") and loaded by `01_assembly`.
**Purpose:** Define how the factory floor *executes* its work — who builds, who checks, and how a verdict is signaled. The default is the **native sub-agent pattern** (no external tools). An optional **multi-model dispatch** mode is documented at the end for users who want control over which model does each job.

---

## Default: the native sub-agent pattern

Out of the box, the factory floor runs entirely inside your agent session using sub-agents. No external CLI, no proxy, no extra setup.

- The **orchestrator** is the assembly session. It owns judgment, the pipeline, loop-backs, and escalation. It is never spawned — it *is* you.
- A **worker** is a sub-agent the orchestrator spawns with bounded context (root files + the relevant station contract + the system folder), exactly as described in `AGENTS.md` ("Fresh session per station" → sub-agent spawn).
- The **build** is done by the orchestrator inline, or delegated to a build sub-agent — either way it only fills `System/` from `blueprint.md`.
- **Checks** (`02_quality-assurance`, `03_test-stand`) are spawned as sub-agents that read their brief, write their report, and then **move the system folder** as their verdict.

**The verdict signal is the folder location — always.** A worker reports by moving the system folder per its station contract (forward = pass, back to `01_assembly` = loop-back). The orchestrator waits for the sub-agent to exit, inspects where the folder landed, and proceeds per its contract. No status polling, no bookkeeping.

This pattern requires nothing beyond the agent runtime you are already using.

---

## Role map (native default)

| Floor role | Who does it | Notes |
|---|---|---|
| **Build** (assembly → `System/` from blueprint) | Orchestrator inline, or a build sub-agent | Reads `blueprint.md` only. Fills `System/`. Does not move the folder. |
| **Child revision** (loop-back fix) | A revision sub-agent | Surgical edits to a build it should match. |
| **QA check** (`02_quality-assurance`) | A check sub-agent | Reads `qa-brief.md` + relevant `_config/`. Writes `quality-assessment.md`, then moves the folder = verdict. |
| **Test-stand** (`03_test-stand`) | A check sub-agent | Runs the system, executes `test-plan.md`. Writes `test-report.md`, then moves the folder = verdict. |
| **Orchestrator** (the assembly session) | You | Owns judgment, the pipeline, escalation. Never spawned. |

The build worker must NOT "execute the contract" verbatim, or it would read `01_assembly` step 2 ("delegate the build") and recurse. Give a build worker its own self-contained instruction set: read `AGENTS.md` + `CONTEXT.md` for orientation, build `System/` strictly from `blueprint.md` (follow the Build Sequence, build every Component, respect every Constraint, stop at every Out-of-Scope line, do not gold-plate), do NOT run checks, do NOT move the folder, do NOT edit the debrief or travel sheet, and end with a "## Build summary" mapping each Component to what was built. The orchestrator owns all paperwork and the pipeline.

---

## What stays constant in either mode

- Station contracts' logic, the QA→test pipeline, full-re-run-on-every-revision.
- Verdict-by-folder-location.
- The travel sheet as the spine.
- Escalation to design on a blueprint gap (a wrong spec is flagged on the travel sheet for a phase-1 reopen, not patched mid-build).

---

## Optional: multi-model dispatch (advanced)

If you want to route each floor role to a *specific model* — e.g. build on one model, verify on a faster/cheaper one — you can swap the sub-agent spawns for an external dispatch tool. This is **entirely optional** and changes nothing about the factory's logic: "spawn X as a sub-agent" simply becomes "dispatch X as a worker on the model this file names." The verdict is still the folder location.

To enable it you need a dispatch CLI capable of running a chosen model against a brief with a bounded working directory. Any equivalent tool works. Configure it by setting two paths for your environment:

```bash
# Point these at YOUR install — there are no hardcoded paths in the factory.
DISP="<path to your dispatch CLI>"
FACTORY="<path to this factory's root>"
```

### Suggested executor-per-role map

| Floor role | Suggested executor | Why |
|---|---|---|
| **Build** / **child revision** | A reliable agentic builder model | Inherits factory root files; constructs `System/`. |
| **QA / test-stand / review** | A fast, inexpensive model | Spec-match reads and functional verification. |
| **Universal fallback** | A local model | For any role when a subscription/API is unavailable. Small, well-specified tasks only — local models are weak at multi-turn tool use. |
| **Orchestrator** | Your strongest model | Owns judgment and the pipeline. Never dispatched. |

The build executor is declared per system. Resolution order: `blueprint.md` "Build Executor" line → travel-sheet Current Status "Build Executor" → your default.

### `--cwd` rule (for sandboxed workers)

A worker that **moves the system folder** (checks, child revision — the move *is* the verdict) gets `--cwd` = the **factory root**, so its sandbox can both write into the system folder and relocate it between station dirs. The **build worker**, which only fills `System/` and never moves the folder, gets `--cwd` = its **system folder**.

### Dispatch shape

Write the activation brief to `Work Instructions/active/dispatch/<station>.md`, then (adapt to your CLI's syntax):

```bash
SYS="$FACTORY/02_factory-floor/<station>/<system-name>"

# Build (fills System/, does NOT move the folder) — cwd = system folder
python3 "$DISP" <build-subcommand> --executor <builder-model> \
  --task-file "$SYS/Work Instructions/active/dispatch/assembly.md" --cwd "$SYS"

# A check (writes report, then MOVES the folder = verdict) — cwd = factory root
python3 "$DISP" <task-subcommand> --executor <verify-model> \
  --task-file "$SYS/Work Instructions/active/dispatch/quality-assurance.md" --cwd "$FACTORY"
```

The orchestrator waits for the worker process to exit, then inspects the system folder's location to read the verdict and proceeds per its contract. No status polling.

### Brief notes for non-auto-loading workers

Workers whose runtime does **not** auto-load `CLAUDE.md` (a separate CLI, or a bare/proxied model) must get orientation from the brief itself — pack the root files into the brief, or (for the build worker) make the brief fully self-contained as described above. Workers that *do* auto-load root files only need a thin activation pointer: "You are the `<station>` station; read AGENTS.md, CONTEXT.md, the phase CONTEXT.MD, and your station CONTEXT.MD; the system is at `<abs path>`; execute the contract and move the folder as your verdict."

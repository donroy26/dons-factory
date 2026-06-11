# Station: 01_assembly

## Purpose
First station of the factory floor. The build station. All design work is done; assembly executes. Read `blueprint.md`, construct the system inside `System/`, and write `assembly-debrief.md`. Assembly is a producer station that owns two verify loops — `02_quality-assurance` (spec-match) and `03_test-stand` (function) — and runs them as one sequential pipeline (QA, then test) until both pass. Only then does the system advance to `04_acceptance`, the floor's hard human checkpoint.

Blueprint is the interface. Assembly reads `blueprint.md` and the `_config/` files it names — nothing else from upstream. If assembly cannot build from the blueprint alone, kickoff failed: flag the travel sheet and loop back to design, not to a sibling check station.

## Session Modes
Station 5 runs in one of two modes, detected at session start by inspecting `Work Instructions/active/`. Execution is dispatched per `_config/build-conventions.md`: the assembly session is an **orchestrator** that dispatches workers (the build, the checks, child revisions) on the executors that file names, and reads each verdict from the system folder's location after the worker exits.

- **Parent session (orchestrator)** — first pass for this system. `assembly-debrief.md` does not exist in `active/`. Started by the human after `04_manufacturing-kickoff`. **Dispatches the build worker** (does not build inline), then owns the QA→test verify pipeline until both pass.
- **Child session** — revision pass. Dispatched by the parent during a loop-back. `assembly-debrief.md` exists in `active/`, `System/` is already populated, and exactly one check report (`quality-assessment.md` or `test-report.md`) is present in `active/`. Addresses that report's findings against `System/`, appends a Revision Log entry, then exits. Does not dispatch anything and does not manage the loop.

The mode determines which steps in Process run and what happens at the end of the session.

## Inputs
- `Work Instructions/active/blueprint.md` — primary source. The only upstream document assembly reads. Stays in `active/` throughout the loop (in flight; re-read on every revision). Do not move it.
- `Work Instructions/active/quality-assessment.md` — present only in child mode after a QA loop-back. The failed-check list to address.
- `Work Instructions/active/test-report.md` — present only in child mode after a test-stand loop-back. The failed-case list to address.
- `Work Instructions/active/assembly-debrief.md` — present only in child mode. The build record to append a Revision Log entry to.
- `Work Instructions/active/qa-brief.md`, `Work Instructions/active/test-plan.md` — present in `active/` but **not assembly's to read**. They ride in flight for the check stations. Assembly never opens them; if the blueprint is insufficient, the fix is upstream, not in these.
- `References/` — source material the human curated. Skim titles; open only if the blueprint points at a reference by name.
- `_templates/file-templates/assembly-debrief.md` — the debrief template (used by parent only).
- `_config/build-conventions.md` — **dispatch doctrine. Always load it.** Defines the executor-per-role map (build/revision → `sonnet`, checks → `codex`, `ollama-local` fallback), the dispatch tool and commands, the worker `--cwd`/sandbox conventions, the brief templates, and the per-executor preflight. The blueprint's "Config to Load" section still governs which *other* `_config/` files to read.

## Process

### 1. Detect mode and read inputs
Inspect `Work Instructions/active/`. If `assembly-debrief.md` is absent, this is a parent session. If it is present alongside a check report (`quality-assessment.md` or `test-report.md`), this is a child session. Read `blueprint.md` end-to-end either way. In child mode, read the check report end-to-end and read the existing `assembly-debrief.md` (especially its Revision Log) to see what prior passes already changed. Load the `_config/` files named in the blueprint's "Config to Load" section; if none are named, load nothing.

### 2. (Orchestrator only) Dispatch the build
Do not build inline. Resolve the Build Executor (`_config/build-conventions.md` resolution order; default `sonnet`), write the self-contained build brief, and dispatch a build worker (mode `breakout`, `--cwd` = the system folder) pointed at the system. Wait for it to exit, then verify `System/` is populated and matches the blueprint, and capture the worker's Build summary. The worker fills `System/` only — the orchestrator writes the debrief and travel sheet (steps 4 and 6). The build brief instructs the worker to construct `System/` per the blueprint, branching emphasis by the blueprint's System Type:

- **ICM workflow:** build the file/folder layout with layer annotations; wire each stage to the `_config/` files the blueprint names; honor the handoff points.
- **app:** build the modules in the blueprint's Build Sequence; wire runtime and external interfaces; ensure build/run commands work.
- **content piece:** write each section; apply the named voice config; respect format constraints.
- **research kit:** execute each workstream; produce the deliverables in the shape the blueprint specifies.
- **script bundle:** write each script to its signature; wire the orchestration; declare dependencies.

Follow the Build Sequence in order. Build every Component the blueprint names. Respect every Constraint and stop at every Out-of-Scope line. Build only what the blueprint specifies — do not gold-plate, do not add components the blueprint did not name.

### 3. (Child only) Revise the system
Open the check report (`quality-assessment.md` or `test-report.md`). Address every failed check by its stable ID (Q# from QA, T# from test-stand). For each failure, locate the relevant part of `System/` and fix it so the check would pass. Revisions are surgical: change what the failure names, plus anything that failure provably breaks. Do not rebuild untouched components. If a finding cannot be resolved without a blueprint change (the spec itself is wrong or missing), do not invent a design decision — escalate it to a travel-sheet flag and document the deferral in the Revision Log. A deferred failure will fail again on re-check.

### 4. Write or update the debrief

**Parent (first pass):** Copy `_templates/file-templates/assembly-debrief.md` into `Work Instructions/active/assembly-debrief.md`. Fill every section. Map each blueprint Component to what was built. Log any mechanical build decisions (low-stakes choices the blueprint left open) with a one-line rationale each. Record deviations from the blueprint, if any, with reason. The Revision Log starts empty.

**Child (revision pass):** Append one entry to the Revision Log. Name the report addressed, the check IDs resolved (Q#/T#), the files/components in `System/` touched, a one-line fix summary, and any IDs deferred with reason. Do not edit prior Revision Log entries. Do not rewrite the debrief's first-pass sections unless a revision changed what they describe (e.g., a component was restructured).

### 5. Decisions belong to the blueprint, not assembly
Assembly executes; it does not design. A choice that shapes *what the system is* (not merely how a line is built) is a design decision. If the blueprint forces one, that is a kickoff gap: flag the travel sheet and loop back to design (see step 8, escalation). Mechanical choices the blueprint deliberately left open (variable names, internal ordering with no external effect) are assembly's to make — log them in the debrief.

### 6. Update the travel sheet
- Set Current Status: Current station, Last updated, State, Next action.
  - **Parent, first build:** State = `passed`, Next action = `Dispatch 02_quality-assurance`.
  - **Child:** State = `looped back`, Next action = `Re-enter 02_quality-assurance (full re-run)`.
- Prepend any Notable Flags surfaced (build decisions worth sanity-checking, deviations, deferred check findings, blueprint gaps).
- Append a Station Log entry. On a child session, name it explicitly: "Revision pass — addressed N findings from `quality-assessment.md`/`test-report.md`."

### 7. Process inputs and move the folder
- `blueprint.md` stays in `active/` — in flight, re-read on every revision. Do not move it.
- `qa-brief.md` and `test-plan.md` stay in `active/` — in flight for the check stations. Assembly does not touch them.
- `assembly-debrief.md` stays in `active/` — in flight, finalized only at acceptance.
- **Child only:** move the consumed check report (`quality-assessment.md` or `test-report.md`) from `active/` to `processed/`. It has been addressed.
- Move the system folder to `02_factory-floor/02_quality-assurance/<system-name>/`. Every forward move from assembly — first build or any revision — re-enters at QA, because the pipeline is full-re-run (QA then test) on every pass.

### 8. End of session

**Child:** exit. The parent is watching for this exit; it will re-dispatch QA next.

**Parent (orchestrator):** run the verify pipeline, dispatching each worker per `_config/build-conventions.md` (default check executor `codex`; folder-moving workers get `--cwd` = factory root).
1. Dispatch `02_quality-assurance` as a worker pointed at the system, with the activation brief (root files, the phase contract, `02_factory-floor/02_quality-assurance/CONTEXT.MD`, and the system folder; no sibling station contracts).
2. Wait for it to exit. Inspect the folder's location.
   - At `02_factory-floor/01_assembly/<system-name>/`: QA looped back. Go to step 4.
   - At `02_factory-floor/03_test-stand/<system-name>/`: QA passed. Go to step 3.
3. Dispatch `03_test-stand` as a worker (activation brief pointed at `03_test-stand`'s contract). Wait for it to exit. Inspect the folder.
   - At `02_factory-floor/01_assembly/<system-name>/`: test-stand looped back. Go to step 4.
   - At `02_factory-floor/04_acceptance/<system-name>/`: both checks passed. Go to step 5.
4. Loop-back. Dispatch a child `01_assembly` revision worker (executor = the Build Executor, default `sonnet`) pointed at the system, with the activation brief (root files, the phase contract, this contract, the system folder). The child addresses the check report and moves the folder back to `02_quality-assurance/`. Wait for the child to exit, then go to step 1 (full re-run from QA).
5. Both loops passed; the folder rests at `04_acceptance/`. Finalize: close the `assembly-debrief.md` Revision Log (set Build Status to accepted-pending), set the travel sheet's Next action = `Human acceptance review`, append a final Station Log entry. Do not move any documents to `processed/` — the build bundle finalizes at acceptance. Exit. The human triggers acceptance.

The parent imposes no maximum loop count. If a check keeps looping back, the responsibility is the child revision sessions' to escalate via travel-sheet flags or by deferring findings the build cannot reconcile from the blueprint alone.

**Escalation (either mode):** if assembly cannot proceed because the blueprint is insufficient — a component is undefined, a behavior references a part that was never specified, a constraint is contradictory — do not guess. Prepend a travel-sheet flag naming the gap, set State = `blocked`, move the folder back to `01_design/02_design/<system-name>/`, and exit. The loop-back target is design, never a sibling check station. The human re-triggers the design phase.

## Output
- The system itself, built inside `System/`.
- `assembly-debrief.md` — filled (parent) or appended (child), in `Work Instructions/active/`. Includes a Revision Log, empty on first pass and populated on each child run.
- `travel-sheet.md` — updated with a Station Log entry and any new flags.
- `quality-assessment.md` or `test-report.md` (child only) moved to `processed/`.
- System folder relocated to `02_factory-floor/02_quality-assurance/` (every forward move) — or to `01_design/02_design/` on a blueprint-gap escalation.
- **Parent only:** the verify pipeline concluded with both checks passing. The folder rests at `02_factory-floor/04_acceptance/` when the parent exits.

## Done Looks Like
- Every Component named in `blueprint.md` exists in `System/` and matches its terse spec.
- The Build Sequence was followed; every Constraint respected; nothing past the Out-of-Scope lines was built.
- `assembly-debrief.md` maps each blueprint Component to what was built, logs any mechanical build decisions with rationale, and records deviations (ideally none).
- A stranger reading `assembly-debrief.md` plus inspecting `System/` could tell what was built and what changed across revisions without reading the check reports.
- **Parent only:** both verify loops ran and concluded with QA pass *and* test-stand pass; the folder rests at `04_acceptance/`; the debrief's Revision Log is closed.
- **Child only:** every failed check in the report is resolved (or deferred with a travel-sheet flag and reason); the Revision Log records what changed; the folder moved to `02_quality-assurance/` for full re-run.

## Common Failure Modes
- **Mode misdetection.** Treating a child as parent (rebuilding from scratch over an existing `System/`) or a parent as child (looking for a non-existent check report). Check `active/` for `assembly-debrief.md` before deciding.
- **Reading upstream documents.** Assembly reads `blueprint.md` only. Opening `design-brief.md`, `qa-brief.md`, or `test-plan.md` to figure out what to build means kickoff failed — the fix is a loop-back to design, not a workaround here.
- **Designing during assembly.** If you find yourself deciding *what the system is* rather than *how to build the specified part*, stop. That is a blueprint gap; flag and loop back to design.
- **Gold-plating.** Building components the blueprint did not name, or polishing past the Out-of-Scope lines. Assembly stops exactly where the blueprint stops.
- **Child rebuilding untouched components.** Revisions are surgical. Rewriting parts the check report did not flag introduces drift and risks breaking checks that were passing.
- **Skipping the Revision Log.** Without it, the next revision session and acceptance cannot tell what was addressed vs what is original. The log is the build's audit trail.
- **Trusting the Revision Log to scope a re-check.** The log's "files touched" orients child sessions and acceptance — it is not a license for the check stations to narrow their pass. QA and test-stand full-run by ID regardless; assembly does not assume otherwise.
- **Moving in-flight paperwork to `processed/`.** `blueprint.md`, `qa-brief.md`, `test-plan.md`, and `assembly-debrief.md` all stay in `active/` through both loops. They finalize at acceptance, not here. Moving `blueprint.md` prematurely strands the next revision session.
- **Wrong re-entry point.** A child revision moves the folder to `02_quality-assurance/`, not `03_test-stand/`, even when test-stand was what failed. Every revision triggers a full re-run starting at QA.
- **Parent abandoning the pipeline.** Dispatching the build, moving the folder to QA, and exiting without dispatching QA and watching leaves the system stuck. The parent owns the pipeline until both checks pass.
- **Parent imposing a loop-count cap.** No cap. If the build cannot pass, the right answer is a flag or a deferral — not silently giving up.
- **Loading sibling station contracts.** Assembly loads its own contract, root files, and the phase contract. It does not read `02_quality-assurance/CONTEXT.MD` or `03_test-stand/CONTEXT.MD` — it dispatches them with their own bounded context and reads their verdict from the folder's location.
- **Treating dispatch status as the verdict.** The verdict is the system folder's location after the worker exits — never `cli.py status`, which the factory does not rely on.
- **Skipping the executor preflight.** A `codex` check needs the Codex CLI logged in to ChatGPT; an `ollama-local` worker needs the LiteLLM bridge up (see `_config/build-conventions.md`). Dispatching without the preflight fails the worker.
- **Wrong `--cwd` for a folder-moving worker.** Checks and child revisions move the system folder (their verdict), so they dispatch with `--cwd` = factory root — a `codex` worker scoped to the system folder cannot move it out and the verdict is lost.

## Layer Annotation
- This contract: **L2** (station contract, loaded per task).
- Inputs: `blueprint.md`, `quality-assessment.md`, `test-report.md`, `assembly-debrief.md` are L4 (system-specific). The debrief template is L3. `_config/build-conventions.md` is L3.
- Output: `System/`, `assembly-debrief.md`, and `travel-sheet.md` are L4.

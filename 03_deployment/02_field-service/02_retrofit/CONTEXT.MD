# Station: 02_field-service/02_retrofit

## Purpose
Second station of field service. The rework station — the field-service twin of `01_assembly`. Read `retrofit-scope.md`, modify the system **in place** inside `System/`, and write `retrofit-debrief.md`. Retrofit is a producer station that owns a single verify loop — `03_test` — and runs it until the rework passes. Only then does the system advance to `04_acceptance`, the field-service human checkpoint.

Two things make retrofit different from assembly. **It reworks; it does not build.** `System/` already exists and is live — retrofit makes surgical changes against it per the `R#` items in `retrofit-scope.md`, and attests to what it left untouched. **It owns one check, not two.** Field service has no QA station. There is a single test-only loop: build the rework → `03_test` → on fail, revise → re-test. The loop-back target is this station, `02_retrofit`, and every forward move re-enters at `03_test` (there is no QA leg to re-run).

Retrofit-scope is the interface. Retrofit reads `retrofit-scope.md` and the `_config/` files its System Type routes — nothing else from upstream. If retrofit cannot rework from the scope alone, the scope is insufficient: flag the travel sheet and loop back to `02_field-service/01_scope`, never to the main `01_design` line. Field service is self-contained.

## Session Modes
This station runs in one of two modes, detected at session start by inspecting `Work Instructions/active/`:

- **Parent session** — first pass for this retrofit. `retrofit-debrief.md` does not exist in `active/`. Started by the human after `02_field-service/01_scope`. Performs the rework from `retrofit-scope.md`, then owns the `03_test` verify loop until it passes.
- **Child session** — revision pass. Spawned by the parent during a loop-back. `retrofit-debrief.md` exists in `active/`, `System/` is already reworked, and `retrofit-test-report.md` is present in `active/`. Addresses that report's failed cases against `System/`, appends a Revision Log entry, then exits. Does not spawn anything and does not manage the loop.

The mode determines which steps in Process run and what happens at the end of the session.

## Inputs
- `Work Instructions/active/retrofit-scope.md` — primary source. Carries the `R#` rework items and the `RT#` test cases. Stays in `active/` throughout the loop (in flight; re-read on every revision). Do not move it.
- `Work Instructions/active/retrofit-test-report.md` — present only in child mode after a `03_test` loop-back. The failed-case list (`RT#` and/or `T#`) to address.
- `Work Instructions/active/retrofit-debrief.md` — present only in child mode. The rework record to append a Revision Log entry to.
- `System/` — the live artifact, reworked in place. Already populated; retrofit changes it surgically, it does not rebuild it.
- `Work Instructions/processed/` — the finalized original build bundle (`scope.md`, `blueprint.md`, `test-plan.md`, etc.) and any prior dated retrofit bundles. **Not retrofit's to read for the rework** — `retrofit-scope.md` is the interface. The original `test-plan.md` rides as `03_test`'s regression net, not as retrofit's instruction. If the scope is insufficient, the fix is a scope loop-back, not a dive into `processed/`.
- `_templates/file-templates/retrofit-debrief.md` — the debrief template (used by parent only).
- `_config/build-conventions.md` — build doctrine, reused from the floor for the rework. Selected by `retrofit-scope.md`'s System Type. **Does not exist yet.** Check the folder; load if present. Declared here so the muscle memory exists when the file arrives. (Flat-filename no-op convention, matching the floor stations; the live `_config/` currently uses subfolders — that flat-vs-subfolder tension is unsettled factory-wide and not for a piecemeal fix here.)

## Process

### 1. Detect mode and read inputs
Inspect `Work Instructions/active/`. If `retrofit-debrief.md` is absent, this is a parent session. If it is present alongside `retrofit-test-report.md`, this is a child session. Read `retrofit-scope.md` end-to-end either way. In child mode, read `retrofit-test-report.md` end-to-end and read the existing `retrofit-debrief.md` (especially its Revision Log) to see what prior passes already changed. Load `_config/build-conventions.md` if present, selected by the scope's System Type; if it does not exist, load nothing.

### 2. (Parent only) Rework the system in place
Make each `R#` change from `retrofit-scope.md` against the existing `System/`. The rework is surgical: locate the part each `R#` names, change it, and stop. Branch execution emphasis by System Type the same way assembly does (ICM workflow / app / content piece / research kit / script bundle), but the unit of work is a targeted change, not a from-scratch build.

Honor `retrofit-scope.md`'s **Out of Scope** as a hard boundary: do not touch what it marked off. A retrofit that edits a preserved component has sprawled into a rebuild. Build only the `R#` changes — do not gold-plate, do not fix adjacent things the scope did not name.

### 3. (Child only) Revise the rework
Open `retrofit-test-report.md`. Address every failed case by its stable ID — `RT#` (a fix case) or `T#` (a regression the rework broke). For each failure, locate the relevant part of `System/` and fix it so the case would pass. Revisions are surgical: change what the failure names, plus anything that failure provably breaks. Do not rebuild untouched components. A regression (`T#`) failure means a fix broke previously-passing original behavior — address it without re-breaking the `RT#` fix. If a finding cannot be resolved without changing the scope (the `R#` item is wrong or impossible, a constraint is contradictory), do not invent a design decision — escalate it to a travel-sheet flag and document the deferral in the Revision Log. A deferred failure will fail again on re-test.

### 4. Write or update the debrief

**Parent (first pass):** Copy `_templates/file-templates/retrofit-debrief.md` into `Work Instructions/active/retrofit-debrief.md`. Fill every section. Map each `R#` rework item to what was changed. Attest in **Preserved (Out of Scope)** to what was left untouched. Log any mechanical rework decisions with a one-line rationale each. Record deviations from the scope, if any, with reason. The Revision Log starts empty.

**Child (revision pass):** Append one entry to the Revision Log. Name the report addressed (`retrofit-test-report.md`), the case IDs resolved (`RT#`/`T#`), the files/components in `System/` touched, a one-line fix summary, and any IDs deferred with reason. Do not edit prior Revision Log entries. Do not rewrite the debrief's first-pass sections unless a revision changed what they describe.

### 5. Decisions belong to the scope, not retrofit
Retrofit executes the rework; it does not re-scope. A choice that shapes *what the system is* — or a fix that requires rebuilding a component from scratch — is a scope decision, not a rework. If `retrofit-scope.md` forces one, that is a scope gap: flag the travel sheet and loop back to `02_field-service/01_scope` (see step 8, escalation). Mechanical choices the scope deliberately left open (variable names, internal ordering with no external effect) are retrofit's to make — log them in the debrief.

### 6. Update the travel sheet
- Set Current Status: Current station, Last updated, State, Next action.
  - **Parent, first rework:** State = `passed`, Next action = `Spawn 03_test`.
  - **Child:** State = `looped back`, Next action = `Re-enter 03_test (full re-run)`.
- Prepend any Notable Flags surfaced (rework decisions worth sanity-checking, deviations, deferred findings, scope gaps, a rework item that strained the surgical boundary).
- Append a Station Log entry. On a child session, name it explicitly: "Revision pass — addressed N findings from `retrofit-test-report.md`."

### 7. Process inputs and move the folder
- `retrofit-scope.md` stays in `active/` — in flight, re-read on every revision. Do not move it.
- `retrofit-debrief.md` stays in `active/` — in flight, finalized only at retrofit-acceptance.
- **Child only:** leave the consumed `retrofit-test-report.md` in `active/`. Do **not** move it to `processed/`. `03_test` overwrites it with a fresh report on the next pass, and the entire retrofit bundle — scope, debrief, test report, and the eventual checklist — finalizes as one unit at retrofit-acceptance, into a dated `processed/retrofit-YYYY-MM-DD/` subfolder. Nothing in the retrofit bundle touches `processed/` during the loop. (This is a deliberate divergence from the floor, where the assembly child moves the consumed report to `processed/`. Dated-subfolder finalization (one bundle, one folder, at one station) requires no pre-finalization here.)
- Move the system folder to `03_deployment/02_field-service/03_test/<system-name>/`. Every forward move from retrofit — first rework or any revision — re-enters at `03_test`. There is no QA station to pass through.

### 8. End of session

**Child:** exit. The parent is watching for this exit; it will re-spawn `03_test` next.

**Parent:** run the verify loop.
1. Spawn `03_test` as a sub-agent pointed at the system, with bounded context loading (root files, the sub-phase contract `02_field-service/CONTEXT.MD`, `03_test`'s contract, and the system folder; no sibling station contracts).
2. Wait for it to exit. Inspect the folder's location.
   - At `02_field-service/02_retrofit/<system-name>/`: `03_test` looped back. Go to step 3.
   - At `02_field-service/04_acceptance/<system-name>/`: `03_test` passed. Go to step 4.
3. Loop-back. Spawn a child `02_retrofit` session pointed at the system, with bounded context loading (root files, the sub-phase contract, this contract, the system folder). The child addresses `retrofit-test-report.md` and moves the folder back to `03_test/`. Wait for the child to exit, then go to step 1 (re-spawn `03_test` for a full re-run).
4. The loop passed; the folder rests at `04_acceptance/`. Finalize: close the `retrofit-debrief.md` Revision Log (set Retrofit Status to accepted-pending), set the travel sheet's Next action = `Human retrofit-acceptance review`, append a final Station Log entry. Do not move any documents to `processed/` — the retrofit bundle finalizes at retrofit-acceptance. Exit. The human triggers acceptance.

The parent imposes no maximum loop count. If `03_test` keeps looping back, the responsibility is the child revision sessions' to escalate via travel-sheet flags or by deferring findings the rework cannot reconcile from the scope alone.

**Escalation (either mode):** if retrofit cannot proceed because `retrofit-scope.md` is insufficient — an `R#` references a part that is not in `System/`, a constraint is contradictory, a fix requires reconstructing a component from scratch — do not guess. Prepend a travel-sheet flag naming the gap, set State = `blocked`, move the folder back to `02_field-service/01_scope/<system-name>/`, and exit. The loop-back target is field-service scope, never the main `01_design` line. The human re-triggers the scope station.

## Output
- The system, reworked in place inside `System/`.
- `retrofit-debrief.md` — filled (parent) or appended (child), in `Work Instructions/active/`. Includes a Revision Log, empty on first pass and populated on each child run.
- `travel-sheet.md` — updated with a Station Log entry and any new flags.
- `retrofit-test-report.md` (child only) consumed in place and left in `active/` for `03_test` to overwrite — not moved to `processed/`.
- System folder relocated to `03_deployment/02_field-service/03_test/` (every forward move) — or to `02_field-service/01_scope/` on a scope-gap escalation.
- **Parent only:** the verify loop concluded with `03_test` passing. The folder rests at `04_acceptance/` when the parent exits.

## Done Looks Like
- Every `R#` item named in `retrofit-scope.md` was reworked in `System/` (or deferred with a travel-sheet flag and reason).
- The Out of Scope boundary held — nothing the scope marked off was touched; `retrofit-debrief.md` attests to it under Preserved.
- `retrofit-debrief.md` maps each `R#` to what was changed, attests what was preserved, logs any mechanical rework decisions, and records deviations (ideally none).
- A stranger reading `retrofit-debrief.md` plus inspecting `System/` could tell what was reworked, what was preserved, and what changed across revisions without reading the test report.
- **Parent only:** the verify loop ran and concluded with `03_test` pass; the folder rests at `04_acceptance/`; the debrief's Revision Log is closed and Retrofit Status is accepted-pending.
- **Child only:** every failed case in `retrofit-test-report.md` is resolved (or deferred with a flag and reason); the Revision Log records what changed; the folder moved to `03_test/` for a full re-run.

## Common Failure Modes
- **Building instead of reworking.** Treating `System/` as empty and constructing from scratch. The system is live; retrofit changes it surgically against the `R#` items. A from-scratch rebuild is a signal the work does not belong in field service — flag it.
- **Mode misdetection.** Treating a child as parent (re-doing the whole rework over an already-reworked `System/`) or a parent as child (looking for a non-existent test report). Check `active/` for `retrofit-debrief.md` before deciding.
- **Crossing the Out of Scope boundary.** Editing a component `retrofit-scope.md` preserved, or fixing adjacent problems the scope did not name. The boundary is what keeps a retrofit from becoming a rebuild. Stop where the scope stops, and attest to it in Preserved.
- **Reading the original build bundle to do the rework.** Retrofit reads `retrofit-scope.md` only. Opening the original `blueprint.md` or `design-brief.md` in `processed/` to figure out the rework means the scope was insufficient — the fix is a scope loop-back, not a dive into `processed/`. (The original `test-plan.md` belongs to `03_test` as the regression net, not to retrofit.)
- **Re-scoping during the rework.** If you find yourself deciding *what the system is* rather than *how to make the specified change*, stop. That is a scope gap; flag and loop back to `02_field-service/01_scope`.
- **Child rebuilding untouched components.** Revisions are surgical. Rewriting parts the test report did not flag introduces drift and risks breaking cases that were passing.
- **Ignoring a regression failure.** A `T#` (original-behavior) failure in the report is as much a loop-back trigger as an `RT#` failure — it means the rework broke something the original system did. Address it; do not treat regressions as soft.
- **Expecting a QA leg.** Field service has no QA station. Do not look for `02_quality-assurance` or route to it. The single check is `03_test`; the loop-back target is `02_retrofit`; every forward move goes straight to `03_test`.
- **Moving in-flight paperwork to `processed/`.** `retrofit-scope.md`, `retrofit-debrief.md`, and `retrofit-test-report.md` all stay in `active/` through the loop. The entire retrofit bundle finalizes at retrofit-acceptance into a dated subfolder — nothing pre-finalizes to `processed/` here. Moving `retrofit-scope.md` prematurely strands the next revision session; moving the test report orphans it outside the dated bundle.
- **Parent abandoning the loop.** Reworking, moving the folder to `03_test`, and exiting (without spawning `03_test` and watching) leaves the system stuck. The parent owns the loop until `03_test` passes.
- **Escalating to the wrong line.** A scope gap loops back to `02_field-service/01_scope`, never to `01_design`. Field service is self-contained — a field-service problem never reopens the main design phase.
- **Loading sibling station contracts.** Retrofit loads its own contract, root files, and the sub-phase contract. It does not read `03_test`'s or `04_acceptance`'s contract — it spawns `03_test` with its own bounded context and reads the verdict from the folder's location.

## Layer Annotation
- This contract: **L2** (station contract, loaded per task).
- Inputs: `retrofit-scope.md`, `retrofit-test-report.md`, `retrofit-debrief.md`, and `System/` are L4 (system-specific). The debrief template is L3. `_config/build-conventions.md` (when it exists) is L3.
- Output: `System/`, `retrofit-debrief.md`, and `travel-sheet.md` are L4.

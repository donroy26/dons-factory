# Station: 02_field-service/01_scope

## Purpose
First station of field service. The retrofit birth station — the field-service twin of `01_design/01_scope`, but it does **not** birth a system. The system already exists: it is deployed, it has been pulled from `01_live-systems`, and it carries a full original build bundle in `Work Instructions/processed/`. This station turns an in-service problem into a one-statement retrofit goal with a surgical frame around it — enough for `02_retrofit` to execute a targeted rework, no more. Retrofit scope is the contract between the human and field service: if the change cannot be scoped surgically, either it is not yet understood, or it is too big for field service and belongs back on the main factory line.

Scope is where field service decides *what* the rework is, not *how* it is done. It produces `retrofit-scope.md`, which does two jobs the floor splits: it names the rework (`R#` items) and carries the fix-specific test cases (`RT#`) that `03_test` will run.

## Trigger and Handoff Context
This station is **human-triggered**, not spawned. The human pulled a live system for service — the folder was moved from `03_deployment/01_live-systems/<system-name>/` to `03_deployment/02_field-service/01_scope/<system-name>/`, and the human starts a fresh session pointed at it. There is no parent session watching. (Entering field service from the rest station is a human handoff, like every transition into and out of `01_live-systems`.)

When the folder arrives, the system is in its at-rest shape: `Work Instructions/active/` is empty, the original build bundle (and any prior dated retrofit bundles) sit in `processed/`, `System/` is the live artifact, and `travel-sheet.md` is at the system root with State `deployed` and its last entry being the live-systems deployment record. The problem that triggered the pull is in the human's words and/or a Notable Flag on the travel sheet.

## Inputs
- **The human (conversation).** The problem report — what is wrong, what should change. The primary source for the retrofit.
- `travel-sheet.md` — read every Notable Flag (an in-service problem report may have been logged here while the system rested) and the Station Log for the system's history. The sheet already exists; this station appends to it.
- `Work Instructions/processed/scope.md` — the **original** scope, read for context. The retrofit is judged against the system's original goal: a rework must not quietly drift the system away from what it was built to do. Read it; do not move it (it is already finalized).
- `Work Instructions/processed/test-plan.md` — the **original** test plan, read so the `RT#` cases complement the regression net rather than duplicating it. `03_test` re-runs this plan in full; the `RT#` cases need only cover new fix behavior. Read it; do not move it.
- `System/` — the live artifact. Inspect it enough to scope the change against what is actually there, not against the documents' description of it.
- `_templates/file-templates/retrofit-scope.md` — the retrofit-scope template.

No `_config/` loads at this station. Like birth scope, retrofit scope is upstream of doctrine — it defines the *what*; `02_retrofit` loads build doctrine for the *how*. The original `scope.md` and `test-plan.md` are read from `processed/` for context only and are never moved or edited.

## Process

1. **Confirm the system and the problem with the human.** The system is already named — its folder is its identity; do not rename it. Confirm what triggered the service call: the symptom, the defect, or the change request. Cross-check against any in-service Notable Flag on the travel sheet.
2. **Read the system's history and the live artifact.** Read the travel sheet (flags + log). Read the original `scope.md` from `processed/` to anchor the retrofit against the system's original goal. Skim the original `test-plan.md` from `processed/` to see what regression coverage already exists. Inspect `System/`. There is no folder to create and no travel sheet to copy — the system arrived intact.
3. **Interview the human until the retrofit can be written without guessing.** Minimum coverage:
   - What is the retrofit goal, in one sentence?
   - What are the discrete changes (`R#` rework items)? Each must be a surgical change against `System/`, not a rebuild.
   - What does success look like? (2–4 observable signals.)
   - What is explicitly out of scope — what does this rework deliberately leave untouched? (The fence against a rebuild. Non-empty.)
   - How is each `R#` verified (`RT#` cases)? Will the retrofit intentionally change any original `T#` behavior (the Regression Scope note)?
   - Any hard constraints — behavior to preserve, interfaces not to break, deadlines?
   Push back on a goal that is really a rebuild. If a rework item cannot be made surgical — it requires reconstructing a component from scratch, or it reopens what the system fundamentally *is* — the work may not belong in field service. Flag it: the system may need to return to `01_live-systems` and re-enter the main line, rather than be force-fit through a retrofit. Field service reworks; it does not rebuild.
4. **Draft `retrofit-scope.md`** into `Work Instructions/active/` using the template. Fill every section. Assign stable `R#` and `RT#` IDs. Ensure every `R#` is covered by at least one `RT#` case. Carry System Type forward from the original `scope.md` — do not re-derive it. HTML comments in the template are guidance and do not survive into the filled-in document.
5. **Confirm with the human.** Read back the retrofit goal and the `R#` rework items. Get an explicit go/no-go before exiting. A retrofit without sign-off is your guess about the rework, not a scoped retrofit.
6. **Update the travel sheet.** The sheet already exists — append, do not recreate.
   - Set Current Status: Current station = `03_deployment/02_field-service/01_scope`, Last updated, State = `passed`, Next action = `Move to 02_field-service/02_retrofit`. (The system is now in service, no longer at rest — State moves off `deployed`.)
   - Prepend any Notable Flags surfaced during the interview (a rework item that strained the surgical bound, an assumption to validate, a constraint risk).
   - Append a Station Log entry naming the retrofit scoped and the human sign-off.
7. **Move the system folder** to `03_deployment/02_field-service/02_retrofit/<system-name>/`. `retrofit-scope.md` travels with it, in `Work Instructions/active/`. The original bundle stays in `processed/`.

## Output
- `retrofit-scope.md` — filled, left in `Work Instructions/active/` for `02_retrofit` to consume. Carries the `R#` rework items and the `RT#` test cases.
- `travel-sheet.md` — appended with a Station Log entry and any new flags. Not recreated.
- System folder relocated to `02_field-service/02_retrofit/`.

## Done Looks Like
- The retrofit goal is one sentence and a stranger could read it and know what the rework changes.
- Every `R#` rework item is a surgical change against `System/`, not a rebuild, and is covered by at least one `RT#` case.
- Success criteria are observable, not aspirational.
- Out of Scope is non-empty — the fence that keeps the retrofit from sprawling is in place.
- System Type was carried forward from the original `scope.md`, not re-invented.
- The Regression Scope note names any original `T#` behavior the retrofit will intentionally change (or "None").
- The human has signed off on the retrofit goal and rework items; the travel sheet records the sign-off.
- The travel sheet was appended (not recreated), and the original `scope.md` / `test-plan.md` remain untouched in `processed/`.

## Common Failure Modes
- **Birthing instead of servicing.** Creating a new folder, copying a fresh travel sheet, treating the system as new. The system already exists and arrived intact — this station appends to its history, it does not start one.
- **Scoping a rebuild as a retrofit.** Writing `R#` items that reconstruct components from scratch. Field service is surgical, in-place. A rebuild-sized change is flagged for a return to the main line, not smuggled through under one rework item.
- **Empty Out of Scope.** Without the fence, a retrofit drifts into adjacent problems and becomes a rebuild. Force at least one cut.
- **Drifting from the original goal.** Reworking the system into something its original `scope.md` never intended, without flagging that the purpose changed. Read the original scope; judge the retrofit against it.
- **Duplicating the original test cases as `RT#`.** `03_test` re-runs the original `test-plan.md` as a regression net; `RT#` cases cover only the new fix behavior. Re-stating original `T#` cases as `RT#` is redundant — and risks the two diverging.
- **Loading config.** Doctrine does not apply yet; the rework has not been defined. `02_retrofit` loads build-conventions, not this station.
- **Moving the original bundle.** `scope.md` and `test-plan.md` are read from `processed/` for context and stay there. They were finalized at acceptance; this station does not reopen them.
- **Skipping the human sign-off.** Retrofit scope without sign-off is a guess. This is a human-handoff station; the human gates the exit.

## Layer Annotation
- This contract: **L2** (station contract, loaded per task).
- Inputs: the original `scope.md` / `test-plan.md` (read from `processed/`), `System/`, and `travel-sheet.md` are L4 (system-specific). The retrofit-scope template is L3. No L3 config loads here.
- Output: `retrofit-scope.md` and `travel-sheet.md` are L4 — working artifacts inside the system folder.

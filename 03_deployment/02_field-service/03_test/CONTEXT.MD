# Station: 02_field-service/03_test

## Purpose
Third station of field service. The single function-verify check — the field-service twin of `03_test-stand`, and the **only** check station in the field-service loop (there is no QA station here). Run the reworked system against two case families and confirm the retrofit does what it should without breaking what the system already did:

- **`RT#` fix cases**, from `retrofit-scope.md` — does the rework deliver the scoped change?
- **`T#` regression cases**, from the **original** `test-plan.md` in `processed/` — did the rework break any behavior the live system already had?

Both families run on **every** pass. The station produces a verdict — pass forward to `04_acceptance` (which ends the retrofit verify loop), or loop back to `02_retrofit` with concrete, ID-tagged findings. The contract makes the verdict mechanical: run every required case by its ID, mark pass or fail against its Pass condition, and let the count decide. "It seemed to work" never leaves this station.

## Spawn Context
This station runs as a sub-agent spawned by the `02_retrofit` parent session. The parent has already moved the system folder to `03_deployment/02_field-service/03_test/<system-name>/` before spawning. The sub-agent is invoked with bounded context: root files (`CLAUDE.md`, `AGENTS.md`, `CONTEXT.md`), the sub-phase contract (`02_field-service/CONTEXT.MD` if present), this station's contract, and the system folder. Sibling station contracts (`01_scope`, `02_retrofit`, `04_acceptance`) are not loaded. The sub-agent runs exactly once per test pass and exits when the folder is moved. The parent `02_retrofit` session owns the multi-pass loop (rework → test → on loop-back, spawn a child retrofit to revise → re-test → repeat until pass). This sub-agent knows nothing about loop count and does not track it.

## Inputs
- `Work Instructions/active/retrofit-scope.md` — the source of the `RT#` fix cases (its **Test Cases** section) and the **Regression Scope** note (which original `T#` behaviors the retrofit intentionally changes). Read those two sections as the test script; the `R#` rework items are context, not cases. Stays in `active/` (in flight; re-read on every pass). Do not move it.
- `Work Instructions/processed/test-plan.md` — the **original** test plan, re-run in full as the regression net. Read its `T#` cases from `processed/`; **do not move it** — it was finalized at the floor's acceptance and stays in `processed/`. (This is the deliberate exception to the floor rule that test-stand reads nothing from `processed/` but a prior report: in field service the original plan is a legitimate, contract-named regression input.)
- `System/` — the reworked system under test. The proof. Every case is exercised against what is actually here.
- `Work Instructions/active/retrofit-test-report.md` — present only on a re-run. The prior report, used as the audit list. It is read from **`active/`**, not `processed/` — the field-service loop leaves it in `active/` and `03_test` overwrites it each pass (the deliberate divergence from test-stand, whose prior report sits in `processed/`). Read it for the Prior-Run Audit, then overwrite it with the fresh report.
- `_config/test-discipline.md` — test doctrine. **Does not exist yet.** Check the folder; load if present. Declared here so the muscle memory exists when the file arrives. (Flat-filename no-op convention; the live `_config/` uses subfolders — that tension is unsettled factory-wide and not for a piecemeal fix here.)

`03_test` does **not** read `retrofit-debrief.md`, the original `blueprint.md`/`design-brief.md`, or any other `processed/` document beyond the original `test-plan.md`. The retrofit-scope Test Cases and the original test-plan are the interface. A Revision Log claim in the debrief is not proof — only running the case against `System/` is. If a case cannot be run from `retrofit-scope.md` plus the original `test-plan.md` alone, that is a scope gap — surface it as a finding, do not go read the rework record to fill it in.

## Process

### 1. Read inputs
Read `retrofit-scope.md`'s Test Cases (`RT#`) and Regression Scope sections end-to-end. Read the original `test-plan.md`'s `T#` cases from `processed/`. Inspect `System/` enough to orient — the layout, how the system is exercised (run command, entry point, or the document to read for a non-runnable system). If a prior `retrofit-test-report.md` exists in `active/`, this is a re-run; load it as the prior audit. Check `_config/` for the files named in the test-plan's "Test Discipline"; load any that exist.

### 2. Run both case families
Run **every** case, by stable ID, in group order: `RT#` fix cases first (Happy Path, then Edge Cases / Unhappy Paths), then the `T#` regression net. For each case: establish the Setup, perform the Action, observe the actual result, and mark **pass** or **fail** against the case's Pass condition. A case is fail if the Expected observable is absent, wrong, or unverifiable. Do not skip a case because it "obviously works" — perform the Action and record the observed result.

For a `T#` regression case whose result **changed**, check `retrofit-scope.md`'s Regression Scope: if the retrofit intentionally changed that behavior, mark the case **intended-change** (not a failure) and carry it to Notes for Acceptance. If the change was *not* named in Regression Scope, it is a **regression failure** — the rework broke something silently.

For **non-runnable systems** (content piece, research kit), a case is a reader/reviewer check; perform the read and record the reviewer observation per ID exactly as you would a runtime observable. The discipline is identical; only the Action differs.

If `_config/test-discipline.md` is present, apply it as the standing definition of a pass.

### 3. If this is a re-run
The prior `retrofit-test-report.md` (in `active/`) lists the cases that failed last pass. Walk each individually: confirm it now passes by re-performing its Action against the current `System/`. Mark each **resolved** or **still failing**. Separately, watch for **newly broken** cases — any `RT#` or `T#` that passed in the prior report and fails now; a fix for one finding can break another. A newly-broken case is a fail this pass and gets called out explicitly.

### 4. Render the verdict
Mechanical, over required cases across both families:
- **Every required `RT#` and `T#` case passes** (intended-changes do not count as failures) → verdict is `pass`. System advances to `04_acceptance`. This ends the retrofit verify loop. Soft cases (stretch / known-flaky) that fail become Notes for Acceptance, not loop-back triggers.
- **One or more required cases fail** (fix or regression) → verdict is `loop-back`. System returns to `02_retrofit`. Every failed case names what was observed and what would make it pass — by ID, tagged fix or regression, so the retrofit child can act without re-deriving the case.

`03_test` routes a failure only to `02_retrofit` — there is no sibling check station to route to. The sub-agent renders the verdict; no human sign-off gates this station — the test cases are the gate. The parent `02_retrofit` session reads the verdict via the folder's post-exit location: `04_acceptance/` means pass; `02_retrofit/` means loop-back.

### 5. Draft `retrofit-test-report.md`
Copy `_templates/file-templates/retrofit-test-report.md` into `Work Instructions/active/`, overwriting any prior copy there. Fill every section. Verdict, Test Summary (split fix vs regression), and Test Results (every ID with pass/fail and the observed result) are mandatory on every pass. The Prior-Run Audit section is mandatory on re-runs and omitted on first passes. Notes for Acceptance appears only on a `pass` verdict.

### 6. Update the travel sheet
- Set Current Status: Current station, Last updated, State = `passed` or `looped back`, Next action = `Move to 04_acceptance` or `Return to 02_retrofit (loop-back, N failed cases)`.
- Prepend any Notable Flags surfaced — cases the scope could not express well, discipline violations, a regression that revealed fragility, an intended-change worth the human's attention, scope gaps where a case could not be run from the inputs alone.
- Append a Station Log entry. Name the verdict and the failed-case count (fix + regression). On a re-run, note "Re-run — M prior failures resolved, K still failing/newly broken." (The parent knows the loop count; this entry does not.)

### 7. Process consumed inputs
- `retrofit-scope.md` stays in `active/` on every verdict — in flight for re-runs, finalizes at retrofit-acceptance. Never move it.
- The original `test-plan.md` stays in `processed/` — it was finalized at the floor's acceptance; `03_test` only reads it. Never move or edit it.
- `retrofit-test-report.md` is written fresh to `active/` on every verdict, overwriting any prior copy.
  - **On `pass`:** it rides forward in `active/` to `04_acceptance` with the retrofit bundle.
  - **On `loop-back`:** it stays in `active/` and travels back to `02_retrofit` with the folder. `03_test` does **not** move it to `processed/` — the retrofit child reads it from `active/` and leaves it there; the next `03_test` pass overwrites it. Nothing in the retrofit bundle reaches `processed/` until retrofit-acceptance.
- Do not touch `retrofit-debrief.md` — it rides in `active/`, not `03_test`'s to move.

### 8. Move the system folder
- **Pass** → relocate to `03_deployment/02_field-service/04_acceptance/<system-name>/`.
- **Loop-back** → relocate to `03_deployment/02_field-service/02_retrofit/<system-name>/`.

The folder move is the signal back to the parent `02_retrofit` session. The sub-agent exits after the move. On pass, `03_test` does no bundle finalization — it does not close the debrief and moves no documents to `processed/`. The parent retrofit session does closeout once it sees the folder at `04_acceptance/`; the retrofit bundle finalizes at retrofit-acceptance.

## Output
- `retrofit-test-report.md` — filled, in `Work Instructions/active/`. Contains the verdict, the split fix/regression summary, per-ID results with observed values, and either Notes for Acceptance (on pass) or a Prior-Run Audit (on re-run).
- `travel-sheet.md` — updated with a new Station Log entry and any new flags.
- `retrofit-scope.md` left in `active/`; original `test-plan.md` left in `processed/` (neither moved).
- System folder relocated to `04_acceptance/` (pass) or `02_retrofit/` (loop-back).

## Done Looks Like
- Every `RT#` fix case and every `T#` regression case was exercised against `System/` and recorded pass/fail with the observed result — none skipped, none assumed.
- Every changed `T#` result is classified as a regression failure or an intended-change (per Regression Scope) — no silent break slips through.
- Every failed case names what was observed and what would make it pass, tagged by ID and by fix/regression.
- The verdict matches the failed-case count mechanically over required cases in both families: zero required failures ↔ pass; one or more ↔ loop-back.
- On a re-run, every previously-failed case is individually accounted for (resolved / still failing) and any newly-broken case is flagged.
- `retrofit-scope.md` is still in `active/`; the original `test-plan.md` is still in `processed/`; `retrofit-test-report.md` is in `active/`.
- The folder is at the path the verdict dictates. The parent `02_retrofit` session uses path as state.

## Common Failure Modes
- **Skipping the regression net.** Running only the `RT#` fix cases and declaring pass. The original `test-plan.md` runs in full **every** pass — a retrofit that fixes the scoped problem but breaks original behavior must loop back. Regression failures are not soft.
- **Treating an intended change as a regression (or vice versa).** A changed `T#` result is a regression failure *unless* `retrofit-scope.md`'s Regression Scope named it. Check the note before deciding. Marking an unscoped break as "intended" launders a real regression into production.
- **Looking for the prior report in `processed/`.** For `03_test` the prior `retrofit-test-report.md` is in `active/` — the opposite of test-stand. The retrofit loop leaves it there and this station overwrites it. Reading `processed/` for it finds nothing (or worse, a stale floor report).
- **Moving the original `test-plan.md`.** It is read from `processed/` as the regression net and stays there. It is not a field-service work product; never move or edit it.
- **Moving `retrofit-test-report.md` to `processed/`.** `03_test` never moves its own report. On a loop-back it stays in `active/` for the retrofit child; on a pass it rides forward in `active/`. Finalization to the dated `processed/` subfolder happens only at retrofit-acceptance.
- **Reading the rework record to verify the fix.** The debrief's Revision Log claims a change; running the case against `System/` is where you confirm it. A claim with no corresponding behavior change is a still-failing case.
- **Routing a failure anywhere but `02_retrofit`.** There is no QA station and no sibling check. Every failure — fix or regression — goes back to `02_retrofit`.
- **Skipping cases that "obviously pass."** Perform every Action and record the observable. An assumed pass is how a newly-broken case slips through on a re-run.
- **Looping back on a soft case or on taste.** Loop-back is for failed required cases only. A failed stretch/known-flaky case is a Note; "I'd have built it differently" is a Note.
- **Finalizing the bundle.** On pass, `03_test` only moves the folder and exits. Closeout is the parent retrofit's job; finalization happens at retrofit-acceptance.
- **Loading sibling station contracts.** This sub-agent is bounded to root context, the sub-phase contract, and its own contract. Reading `02_retrofit`'s or `04_acceptance`'s contract is a context-hygiene violation — the test cases are the contract, not the other stations' processes.

## Layer Annotation
- This contract: **L2** (station contract, loaded per task).
- Inputs: `retrofit-scope.md`, the original `test-plan.md`, `retrofit-test-report.md`, and `System/` are L4 (system-specific). The report template is L3. `_config/test-discipline.md` (when it exists) is L3.
- Output: `retrofit-test-report.md` and `travel-sheet.md` are L4.

# Station: 03_test-stand

## Purpose
Third station of the factory floor. The function-verify check. Run the system against `test-plan.md` — every case, by its stable ID, exercised against `System/` — and confirm the system actually does what it is supposed to do. Test-stand does not match spec ("is the build what the blueprint said" is `02_quality-assurance`'s job); it confirms behavior. The station produces a verdict — pass forward to `04_acceptance` (which ends the verify pipeline), or loop back to `01_assembly` with concrete, ID-tagged findings. The contract makes the verdict mechanical: run every case by its T-ID, mark pass or fail against the case's Pass condition, and let the count decide over the required cases. "It seemed to work" never leaves this station.

## Spawn Context
Station 7 runs as a sub-agent spawned by the `01_assembly` parent session, after QA has already passed the system forward. The parent has already moved the system folder to `02_factory-floor/03_test-stand/<system-name>/` before spawning. The sub-agent is invoked with bounded context: root files (`CLAUDE.md`, `AGENTS.md`, `CONTEXT.md`), the phase contract (`02_factory-floor/CONTEXT.MD` if present), this station's contract, and the system folder. Sibling station contracts (`01_assembly`, `02_quality-assurance`, `04_acceptance`) are not loaded. The sub-agent runs exactly once per test pass and exits when the folder is moved. The parent `01_assembly` session owns the multi-pass pipeline (build → QA → test-stand → on a loop-back from either check, spawn a child assembly to revise → re-enter at QA full → repeat until both pass). This sub-agent knows nothing about loop count and does not track it.

## Inputs
- `Work Instructions/active/test-plan.md` — the function-verify script. Primary source. Stays in `active/` (in flight; re-run on every pass). **Do not move it to `processed/`** — like `qa-brief.md` and unlike `03_review` with the design-brief, test-stand never finalizes its brief. The build bundle finalizes at acceptance.
- `System/` — the built system under test. The proof. Every case is exercised against what is actually here.
- `Work Instructions/processed/test-report.md` — present only on a re-run. The prior test-report, used as the audit list. It sits in `processed/` because the prior pass either passed (terminal — the report rode forward to acceptance, so it is not here) or failed (the report went back to assembly, the assembly child consumed it, and moved it to `processed/`). A prior test-report never waits in `active/` for a re-run: test-stand's pass is terminal to `04_acceptance` and its fail is consumed by the assembly child. Read the prior report from `processed/`. (This is the deliberate asymmetry with QA, whose prior report can ride forward in `active/` when QA passes but test-stand later fails.)
- `_config/test-discipline.md` — test doctrine (what counts as a pass beyond the case's Pass line, flaky-case handling, observation standards for non-runnable systems). **Does not exist yet.** Check the folder; load if present. The `test-plan.md` "Test Discipline" section is authoritative on which `_config/` files to load. Declared here so the muscle memory exists when the file arrives.

Test-stand does **not** read `blueprint.md`, `design-brief.md`, `qa-brief.md`, `assembly-debrief.md`, or `quality-assessment.md`. The test-plan is the interface; kickoff wrote it from the design so test-stand need not open the blueprint. If a case cannot be run from `test-plan.md` alone, that is a kickoff gap — surface it as a finding, do not go read the blueprint to fill it in.

## Process

### 1. Read inputs
Read `test-plan.md` end-to-end. Inspect `System/` enough to orient — the layout, the named components, how the system is exercised (run command, entry point, or the document to read for a non-runnable system). If a prior `test-report.md` exists in `processed/`, this is a re-run; load it as the prior audit. Check `_config/` for the files named in the test-plan's "Test Discipline"; load any that exist.

### 2. Run the cases
Walk every case in `test-plan.md` by its stable ID (T1, T2, …), in the plan's fixed group order: Happy Path first, then Edge Cases / Unhappy Paths. For each case: establish the Setup, perform the Action, observe the actual result, and mark **pass** or **fail** against the case's Pass condition. A case is fail if the Expected observable is absent, wrong, or unverifiable. Do not skip a case because it "obviously works" — perform the Action and record the observed result.

For **non-runnable systems** (content piece, research kit), a case is a reader/reviewer check — "read X, verify the reader can answer Y" or "verify section Z does what it claims." Perform the read, then record the reviewer observation per T-ID exactly as you would a runtime observable. The discipline is identical; only the Action differs.

If `_config/test-discipline.md` is present, apply it as the standing definition of a pass. A case can produce roughly-right output and still fail the discipline; a discipline violation is a finding tagged to the case it breaks.

### 3. If this is a re-run
The prior `test-report.md` lists the cases that failed last pass. Walk each previously-failed case individually: confirm it now passes by re-performing its Action against the current `System/`. Mark each **resolved** or **still failing** (a still-failing case is a fail this pass). Separately, because every revision re-enters the pipeline with a full re-run, watch for **regressions** — any case that passed in a prior report and fails now. A regression is a fail and gets called out explicitly; it usually means a fix for one finding broke behavior elsewhere.

The prior report names the case; `System/` is where you confirm the fix. A Revision Log claim in the build is not proof — only running the case against the system is.

### 4. Render the verdict
Mechanical, against the test-plan's Pass Criteria:
- **Every required case passes** → verdict is `pass`. System advances to `04_acceptance`. This ends the verify pipeline. Soft cases — those the test-plan marks stretch or known-flaky — that fail become Notes for Acceptance, not loop-back triggers.
- **One or more required cases fail** → verdict is `loop-back`. System returns to `01_assembly`. Every failed case must name what was observed and what would make it pass — by T-ID, so the assembly child can act without re-deriving the case.

Test-stand does **not** route a failure to QA. Failures from either check go to the producer; the assembly child revises and the pipeline re-enters at QA (full re-run, QA then test). Check stations never route to each other.

The sub-agent renders the verdict. No human sign-off gates this station — the test-plan is the gate. The parent `01_assembly` session reads the verdict via the folder's post-exit location: `04_acceptance/` means pass; `01_assembly/` means loop-back.

### 5. Draft `test-report.md`
Copy `_templates/file-templates/test-report.md` into `Work Instructions/active/`, overwriting any prior copy there. Fill every section. Verdict, Test Summary, and Test Results (every T-ID with pass/fail and the observed result) are mandatory on every pass. The Prior-Run Audit section is mandatory on re-runs and omitted on first passes. Notes for Acceptance appears only on a `pass` verdict (failed soft cases, observations worth carrying to the human checkpoint).

### 6. Update the travel sheet
- Set Current Status: Current station, Last updated, State = `passed` or `looped back`, Next action = `Move to 04_acceptance` or `Return to 01_assembly (loop-back, N failed cases)`.
- Prepend any Notable Flags surfaced — cases the test-plan could not express well, discipline violations, behavior that passed but looked fragile, kickoff gaps where a case could not be run from the plan alone.
- Append a Station Log entry. Name the verdict and the failed-case count. On a re-run, note "Re-run — M prior failures resolved, K still failing/regressed." (The parent knows the loop count; this entry does not.)

### 7. Process consumed inputs
- `test-plan.md` stays in `active/` on every verdict. It is in flight for re-runs and finalizes at acceptance. Never move it to `processed/`.
- `test-report.md` is written fresh to `active/` on every verdict.
  - **On `pass`:** it rides forward in `active/` to `04_acceptance` with the bundle.
  - **On `loop-back`:** it stays in `active/` and travels back to `01_assembly` with the folder. Test-stand does **not** move it to `processed/` — the assembly child reads it from `active/`, addresses the findings, and is the one that moves it to `processed/`. Leaving it in `active/` is how the build receives the failing report.
- Do not touch `blueprint.md`, `qa-brief.md`, `assembly-debrief.md`, or `quality-assessment.md` — they ride in `active/`, none of them test-stand's to move.

### 8. Move the system folder
- **Pass** → relocate to `02_factory-floor/04_acceptance/<system-name>/`.
- **Loop-back** → relocate to `02_factory-floor/01_assembly/<system-name>/`.

The folder move is the signal back to the parent `01_assembly` session. The sub-agent exits after the move. On pass, test-stand does no bundle finalization — it does not close the assembly-debrief and moves no documents to `processed/`. The parent assembly session does closeout once it sees the folder at `04_acceptance/`; the bundle finalizes at acceptance.

## Output
- `test-report.md` — filled, in `Work Instructions/active/`. Contains verdict, test summary, per-T-ID results with observed values, and either Notes for Acceptance (on pass) or a Prior-Run Audit (on re-run).
- `travel-sheet.md` — updated with a new Station Log entry and any new flags.
- `test-plan.md` — left in `active/` (never finalized here).
- System folder relocated to `04_acceptance/` (pass) or `01_assembly/` (loop-back).

## Done Looks Like
- Every case in `test-plan.md` was exercised against `System/` and recorded pass/fail with the observed result — none skipped, none assumed.
- Every failed case names what was observed and what would make it pass, tagged by T-ID.
- The verdict matches the failed-case count mechanically over required cases: zero required failures ↔ pass; one or more ↔ loop-back. Failed soft cases are Notes, not loop-back triggers.
- On a re-run, every previously-failed case is individually accounted for (resolved / still failing) by re-running it against `System/`, and any regression is flagged.
- `test-plan.md` is still in `active/` (not moved). `test-report.md` is in `active/`.
- The folder is at the path the verdict dictates. The parent `01_assembly` session uses path as state.

## Common Failure Modes
- **Matching spec instead of testing function.** Test-stand confirms the build *works*; it does not confirm it *is what was specified*. "The component is missing" is a QA finding. Test-stand's question is "does the behavior happen when exercised." Keep the jobs separate.
- **Reading the blueprint or a sibling's brief.** The test-plan is the interface. If a case cannot be run from the plan alone, that is a kickoff gap — surface it as a finding; do not open `blueprint.md` or `qa-brief.md` to fill in.
- **Moving `test-plan.md` to `processed/`.** This is the likely cross-wire with `03_review`, which finalizes its brief on pass. Test-stand does not. The plan re-runs every pass and finalizes at acceptance. Moving it strands the next re-run.
- **Moving `test-report.md` to `processed/` on a loop-back.** Test-stand never moves its own report. On a fail it stays in `active/` so the assembly child can read it; the child moves it to `processed/` after consuming it. Moving it here strands the build.
- **Looking for the prior report in `active/` on a re-run.** It is always in `processed/` for test-stand — a passing report is terminal to acceptance, a failing one was consumed by the assembly child. Read the prior audit from `processed/`.
- **Skipping cases that "obviously pass."** Perform every Action and record the observable. An assumed pass is how a regression slips through on a re-run.
- **Vague findings.** "It behaves oddly" is not a finding. Name the T-ID, what was observed, and what would make it pass. If you cannot write the resolution, the finding is not concrete.
- **Trusting the Revision Log as proof on a re-run.** The build's Revision Log claims a fix; running the case against `System/` is where you confirm it. A claim with no corresponding behavior change is a still-failing case.
- **Looping back on a soft case.** A failed stretch or known-flaky case is a Note, not a loop-back. The verdict is mechanical over required cases only.
- **Looping back on taste.** Loop-back is for failed required cases. If the system works but you would have built it differently, that is a Note, not a loop-back.
- **Routing a failure to QA.** Test-stand sends failures back to `01_assembly` only. The assembly child re-enters at QA on its own. Test-stand never moves the folder to a sibling check station.
- **Finalizing the bundle.** On pass, test-stand only moves the folder and exits. It does not close the assembly-debrief and moves no docs to `processed/`. Closeout is the parent assembly's job; finalization happens at acceptance.
- **Missing a regression.** Because every revision re-enters the pipeline full, a fix for one finding can break behavior a case verified before. The re-run audit exists to catch this — do not treat a re-run as "only re-run what failed last time."
- **Loading sibling station contracts.** This sub-agent is bounded to root context plus its own contract. Reading `01_assembly/CONTEXT.MD`, `02_quality-assurance/CONTEXT.MD`, or `04_acceptance/CONTEXT.MD` is a context-hygiene violation — the test-plan is the contract, not the other stations' processes.

## Layer Annotation
- This contract: **L2** (station contract, loaded per task).
- Inputs: `test-plan.md`, `test-report.md`, and `System/` are L4 (system-specific). The template is L3. `_config/test-discipline.md` (when it exists) is L3.
- Output: `test-report.md` and `travel-sheet.md` are L4.

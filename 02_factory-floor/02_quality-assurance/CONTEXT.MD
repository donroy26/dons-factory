# Station: 02_quality-assurance

## Purpose
Second station of the factory floor. The spec-match check. Verify the built system matches what was specified — every claim in `qa-brief.md`, restated as a check, confirmed against `System/`. QA does not test function ("does it work" is `03_test-stand`'s job); it confirms the build is what the blueprint said it would be. The station produces a verdict — pass forward to `03_test-stand`, or loop back to `01_assembly` with concrete, ID-tagged findings. The contract makes the verdict mechanical: walk every check by its stable ID, mark pass or fail, and let the count decide. "This looks roughly right" never leaves this station.

## Spawn Context
Station 6 runs as a sub-agent spawned by the `01_assembly` parent session. The parent has already moved the system folder to `02_factory-floor/02_quality-assurance/<system-name>/` before spawning. The sub-agent is invoked with bounded context: root files (`CLAUDE.md`, `AGENTS.md`, `CONTEXT.md`), the phase contract (`02_factory-floor/CONTEXT.MD` if present), this station's contract, and the system folder. Sibling station contracts (`01_assembly`, `03_test-stand`, `04_acceptance`) are not loaded. The sub-agent runs exactly once per QA pass and exits when the folder is moved. The parent `01_assembly` session owns the multi-pass pipeline (build → spawn QA → on loop-back, spawn a child assembly to revise → re-enter QA, repeat until pass → then spawn test-stand). This sub-agent knows nothing about loop count and does not track it.

## Inputs
- `Work Instructions/active/qa-brief.md` — the check list. Primary source. Stays in `active/` (in flight; re-run on every pass). **Do not move it to `processed/`** — unlike `03_review` with the design-brief, QA never finalizes its brief. The build bundle finalizes at acceptance.
- `System/` — the built system under inspection. The proof. Every check is confirmed against what is actually here.
- `Work Instructions/processed/quality-assessment.md` or `Work Instructions/active/quality-assessment.md` — present only on a re-run. The prior QA report, used as the audit list. May sit in `processed/` (if the last QA pass failed and assembly consumed it) or `active/` (if the last QA pass passed and it rode forward). Check both locations.
- `_config/quality-standards.md` — quality doctrine (what "good" looks like beyond the brief's claims). **Does not exist yet.** Check the folder; load if present. The `qa-brief.md` "Standards to Apply" section is authoritative on which `_config/` files to load. Declared here so the muscle memory exists when the file arrives.

QA does **not** read `blueprint.md`, `design-brief.md`, `test-plan.md`, or `assembly-debrief.md`. The QA brief is the interface; kickoff wrote it from the blueprint precisely so QA need not open the blueprint. If `qa-brief.md` is insufficient to run a check, that is a kickoff gap — surface it as a finding, do not go read the blueprint.

## Process

### 1. Read inputs
Read `qa-brief.md` end-to-end. Inspect `System/` enough to orient — the layout, the named components. If a prior `quality-assessment.md` exists (check `processed/` then `active/`), this is a re-run; load it as the prior audit. Check `_config/` for the files named in the brief's "Standards to Apply"; load any that exist.

### 2. Run the checks
Walk every check in `qa-brief.md` by its stable ID (Q1, Q2, …), in the brief's group order (Structure, Components, Interfaces, Dependencies, Constraints). For each check: perform the Verify step against `System/`, observe the result, and mark **pass** or **fail** against the check's Pass condition. A check is fail if the observable is absent, wrong, or unverifiable. Do not skip a check because it "obviously passes" — perform the Verify step and record the observable.

If `_config/quality-standards.md` is present, apply it as a secondary net: a build can satisfy every brief check and still violate a standing quality standard. A standards violation is a finding, tagged to the standard it breaks.

### 3. If this is a re-run
The prior `quality-assessment.md` lists the checks that failed last pass. Walk each previously-failed check individually: confirm it now passes by re-performing its Verify step against the current `System/`. Mark each **resolved** or **still failing** (a still-failing check is a fail this pass). Separately, because every revision re-enters QA with a full re-run, watch for **regressions** — any check that passed in a prior report and fails now. A regression is a fail and gets called out explicitly; it usually means a fix for one finding broke another component.

The prior report names the claim; `System/` is where you confirm the fix. A Revision Log claim in the build is not proof — only the system is.

### 4. Render the verdict
Mechanical, against the brief's Pass Criteria:
- **Every required check passes** → verdict is `pass`. System advances to `03_test-stand`. Soft checks (those the brief marks as warnings, not failures) that fail become Notes for Test-Stand / Acceptance, not loop-back triggers.
- **One or more required checks fail** → verdict is `loop-back`. System returns to `01_assembly`. Every failed check must name what is wrong and what would make it pass — by Q-ID, so the assembly child can act without re-deriving the check.

The sub-agent renders the verdict. No human sign-off gates this station — the checklist is the gate. The parent `01_assembly` session reads the verdict via the folder's post-exit location: `03_test-stand/` means pass; `01_assembly/` means loop-back.

### 5. Draft `quality-assessment.md`
Copy `_templates/file-templates/quality-assessment.md` into `Work Instructions/active/`, overwriting any prior copy there. Fill every section. Verdict, Check Summary, and Check Results (every Q-ID with pass/fail and the observed result) are mandatory on every pass. The Prior-Run Audit section is mandatory on re-runs and omitted on first passes. Notes for Test-Stand / Acceptance appears only on a `pass` verdict (soft-check warnings, observations worth carrying forward).

### 6. Update the travel sheet
- Set Current Status: Current station, Last updated, State = `passed` or `looped back`, Next action = `Move to 03_test-stand` or `Return to 01_assembly (loop-back, N failed checks)`.
- Prepend any Notable Flags surfaced — checks the brief could not express well, standards violations, components that passed but looked fragile.
- Append a Station Log entry. Name the verdict and the failed-check count. On a re-run, note "Re-run — M prior failures resolved, K still failing/regressed." (The parent knows the loop count; this entry does not.)

### 7. Process consumed inputs
- `qa-brief.md` stays in `active/` on every verdict. It is in flight for re-runs and finalizes at acceptance. Never move it to `processed/`.
- `quality-assessment.md` sits in `active/` on every verdict.
  - **On `pass`:** it rides forward in `active/` with the bundle (test-stand does not consume it; acceptance does).
  - **On `loop-back`:** it travels back to `01_assembly` in `active/`; the assembly child consumes it and moves it to `processed/`.
- Do not touch `test-plan.md`, `blueprint.md`, or `assembly-debrief.md` — they ride in `active/`, none of them QA's to move.

### 8. Move the system folder
- **Pass** → relocate to `02_factory-floor/03_test-stand/<system-name>/`.
- **Loop-back** → relocate to `02_factory-floor/01_assembly/<system-name>/`.

The folder move is the signal back to the parent `01_assembly` session. The sub-agent exits after the move.

## Output
- `quality-assessment.md` — filled, in `Work Instructions/active/`. Contains verdict, check summary, per-Q-ID results with observed values, and either Notes for Test-Stand / Acceptance (on pass) or a Prior-Run Audit (on re-run).
- `travel-sheet.md` — updated with a new Station Log entry and any new flags.
- `qa-brief.md` — left in `active/` (never finalized here).
- System folder relocated to `03_test-stand/` (pass) or `01_assembly/` (loop-back).

## Done Looks Like
- Every check in `qa-brief.md` was performed against `System/` and recorded pass/fail with the observed value — none skipped, none assumed.
- Every failed check names what is wrong and what would make it pass, tagged by Q-ID.
- The verdict matches the failed-check count mechanically: zero required failures ↔ pass; one or more ↔ loop-back.
- On a re-run, every previously-failed check is individually accounted for (resolved / still failing) by reference to `System/`, and any regression is flagged.
- `qa-brief.md` is still in `active/` (not moved). `quality-assessment.md` is in `active/`.
- The folder is at the path the verdict dictates. The parent `01_assembly` session uses path as state.

## Common Failure Modes
- **Testing function instead of matching spec.** QA confirms the build *is* what was specified; it does not confirm it *works*. "I ran it and it produced the wrong answer" is a test-stand finding. QA's question is "does the specified component exist with the specified shape." Keep the jobs separate.
- **Reading the blueprint or design-brief.** The QA brief is the interface. If a check cannot be run from the brief alone, that is a kickoff gap — surface it as a finding; do not open the blueprint to fill in.
- **Moving `qa-brief.md` to `processed/`.** This is the most likely cross-wire with `03_review`, which finalizes its brief on pass. QA does not. The brief re-runs every pass and finalizes at acceptance. Moving it strands the next re-run.
- **Skipping checks that "obviously pass."** Perform every Verify step and record the observable. An assumed pass is how a regression slips through on a re-run.
- **Vague findings.** "The structure seems off" is not a finding. Name the Q-ID, what was observed, and what would make it pass. If you cannot write the resolution, the finding is not concrete.
- **Trusting the Revision Log as proof on a re-run.** The build's Revision Log claims a fix; `System/` is where you confirm it. A claim with no corresponding change in the system is a still-failing check.
- **Looping back on taste.** Loop-back is for failed required checks. If the build matches spec but you would have built it differently, that is a Note, not a loop-back.
- **Inventing failures to look thorough.** Zero failures is a valid outcome. A build that matches spec passes.
- **Missing a regression.** Because every revision re-enters QA full, a fix for one finding can break a check that passed before. The re-run audit exists to catch this — do not treat a re-run as "only check what failed last time."
- **Loading sibling station contracts.** This sub-agent is bounded to root context plus its own contract. Reading `01_assembly/CONTEXT.MD` or `03_test-stand/CONTEXT.MD` is a context-hygiene violation — the QA brief is the contract, not the other stations' processes.

## Layer Annotation
- This contract: **L2** (station contract, loaded per task).
- Inputs: `qa-brief.md`, `quality-assessment.md`, and `System/` are L4 (system-specific). The template is L3. `_config/quality-standards.md` (when it exists) is L3.
- Output: `quality-assessment.md` and `travel-sheet.md` are L4.

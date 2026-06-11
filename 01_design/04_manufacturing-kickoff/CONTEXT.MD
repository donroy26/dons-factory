# Station: 04_manufacturing-kickoff

## Purpose
Fourth and final station of the design phase. Translation station. Condense `design-brief.md` into terse, build-only instructions and split them into three documents for three different downstream stations: `blueprint.md` for `01_assembly`, `qa-brief.md` for `02_quality-assurance`, `test-plan.md` for `03_test-stand`. Reasoning stays behind in the design-brief; build paperwork carries the *what* and *how*, not the *why*. If a downstream agent has to open `design-brief.md` to figure out what to do, kickoff did not do its job.

This station is human-triggered. The design phase ends when `03_review` renders a `pass` verdict and exits. The human starts a fresh session pointed at the system to run kickoff — the natural checkpoint before crossing into the factory floor and the moment to read `design-review.md`'s Notes for Kickoff in context. Kickoff has no verify loop and no check station of its own. Translation failures surface downstream as QA or test-stand loop-backs.

## Inputs
- `Work Instructions/processed/design-brief.md` — finalized brief, primary source. Already in `processed/` (moved there by `03_review` on pass). Read end-to-end; do not move.
- `Work Instructions/active/design-review.md` — review's findings and Notes for Kickoff. Consumed at this station; moved to `processed/` on exit.
- `Work Instructions/processed/scope.md` — re-grounding for constraints and out-of-scope.
- `_templates/file-templates/blueprint.md` — output template.
- `_templates/file-templates/qa-brief.md` — output template.
- `_templates/file-templates/test-plan.md` — output template.
- `_config/build-conventions.md`, `_config/quality-standards.md`, `_config/test-discipline.md` — doctrine the downstream stations will load. Kickoff cross-references these by name so the output docs point at the right files. **None exist yet.** Check the folder; reference what's there. Anticipated no-op load today.

## Process

### 1. Read inputs
Read `design-brief.md` end-to-end. Read `design-review.md` — pay particular attention to Notes for Kickoff, which carries non-blocker observations from review that should shape translation choices. Skim `scope.md` for the goal statement and out-of-scope. Check `_config/` for `build-conventions.md`, `quality-standards.md`, `test-discipline.md`; load any that exist. Skim `travel-sheet.md` for flags surfaced upstream.

### 2. Draft `blueprint.md`
Copy `_templates/file-templates/blueprint.md` into `Work Instructions/active/blueprint.md`. Fill every section. The blueprint is imperative and terse — if a sentence answers *why*, delete it. Branch emphasis by system type from scope:

- **ICM workflow:** file-by-file structure with layer annotations (L0–L4), `_config/` files each stage loads, handoff points between stages.
- **app:** module list, runtime/environment, external interfaces, build/run commands.
- **content piece:** section list, voice config to apply, format constraints, distribution target.
- **research kit:** workstream list, deliverable shape, source/scope of inquiry.
- **script bundle:** scripts to write with signatures, orchestration, dependencies.
- **other:** borrow the closest branch's emphasis (per the brief's system-type note).

Carry forward the design-brief's Non-Goals as Constraints. Reference `_config/` files by name where the assembly agent should load them. Components and Build Sequence are the load-bearing sections — name parts, then say what to do in what order.

### 3. Draft `qa-brief.md`
Copy `_templates/file-templates/qa-brief.md` into `Work Instructions/active/qa-brief.md`. Every claim in the brief about what the system *is* becomes a check item: "the system has X" → "verify X exists and matches spec." Group checks by area (Structure, Components, Interfaces, Dependencies, Constraints). Each check gets a stable ID (Q1, Q2, …) so `quality-assessment.md` can reference it. Reference `_config/quality-standards.md` if present — QA reads only this brief plus standards plus the system itself.

### 4. Draft `test-plan.md`
Copy `_templates/file-templates/test-plan.md` into `Work Instructions/active/test-plan.md`. Every Behavior step and every Inputs/Outputs claim becomes a test case: setup, action, expected observable, pass condition. Include unhappy paths the brief named. Each case gets a stable ID (T1, T2, …) so `test-report.md` can reference it. For non-runnable systems (content piece, research kit), test cases become reader/reviewer checks ("a reader can answer X after Y minutes"). Reference `_config/test-discipline.md` if present.

QA and test-plan are different jobs and must not overlap. QA verifies the build matches what was specified (does the file exist, does the component have the named interface). Test-plan verifies the system does what it is supposed to do (does running it produce the right output). If a test case is checking file structure, it belongs in QA.

### 5. Sanity-check coverage
Walk the three outputs against the brief:
- Every Component in the brief appears in `blueprint.md`.
- Every spec claim (Components, Interfaces, Dependencies, Constraints) has a corresponding check in `qa-brief.md`.
- Every Behavior path and every Inputs/Outputs path has a corresponding case in `test-plan.md`.

Coverage gaps here are translation failures. They are cheaper to catch now than as a loop-back from QA or test-stand.

### 6. Update the travel sheet
- Set Current Status: Current station, Last updated, State = `passed`, Next action = `Move to 02_factory-floor/01_assembly`.
- Prepend any Notable Flags surfaced by translation — behaviors that were hard to make testable, components without obvious QA checks, dependencies the brief named but did not fully specify.
- Append a Station Log entry naming the three outputs.

### 7. Process consumed inputs
- Move `design-review.md` from `Work Instructions/active/` to `Work Instructions/processed/`.
- `design-brief.md` stays in `processed/` (it was already moved there by `03_review` on pass; do not re-touch).
- `scope.md` stays in `processed/`.
- `blueprint.md`, `qa-brief.md`, and `test-plan.md` sit in `Work Instructions/active/` together. Each downstream station will move its own doc to `processed/` after consuming it.

### 8. Move the system folder
Relocate to `02_factory-floor/01_assembly/<system-name>/`. Session ends. The human triggers the next session — assembly's first session, fresh context, no spawn from here.

## Output
- `blueprint.md`, `qa-brief.md`, `test-plan.md` — all in `Work Instructions/active/`. Each goes to a different downstream station.
- `travel-sheet.md` — updated with a Station Log entry and any new flags.
- `design-review.md` — moved to `processed/`.
- System folder relocated to `02_factory-floor/01_assembly/`.

## Done Looks Like
- An assembly agent can build the system from `blueprint.md` alone, without opening `design-brief.md`.
- A QA agent can verify the build from `qa-brief.md` plus the named `_config/` standards (when present) plus the system, without opening `design-brief.md`.
- A test-stand agent can run the system from `test-plan.md` alone, without opening `design-brief.md`.
- Every Component in the brief is in `blueprint.md`. Every spec claim has a Q-check. Every Behavior path has a T-case.
- No "why" or rationale prose in any of the three outputs. Imperatives and observables only.
- The three outputs cross-reference each other where coordination matters (e.g., `qa-brief.md` uses the Component names from `blueprint.md`; `test-plan.md` references Behavior steps named in `blueprint.md`). None of them reference `design-brief.md`.

## Common Failure Modes
- **Copy-paste from design-brief.** Translation is not copying. If a sentence contains "because," it does not belong in any of the three outputs.
- **Producing only one or two of the three documents.** All three or none. Assembly without QA or test is unverifiable downstream.
- **QA and test-plan overlap.** Different jobs. QA: does the build match the spec? Test-plan: does it work? A test case that checks file structure is a QA check; move it.
- **Coverage loss.** Translation drops items silently when a section is skimmed. Step 5 is the safety net; do not skip it.
- **Treating Notes for Kickoff as literal blueprint content.** The notes are guidance for the translator. Internalize them, then write the outputs clean — do not paste them in.
- **Re-touching `design-brief.md`.** It is already in `processed/`. Read it; do not move it; do not edit it.
- **Verbose blueprint.** Prose blueprints get mis-parsed by build agents. Bulleted, imperative, no narrative.
- **Referencing `_config/` files that do not exist.** Check the folder. List only files actually present. Anticipated files are fine to mention in this contract but must not appear in the output docs as load instructions until the files exist.
- **Loading sibling station contracts.** Kickoff loads its own contract, root files, and the phase contract. It does not need `01_assembly/CONTEXT.MD` to write a blueprint — the blueprint template is the interface.

## Layer Annotation
- This contract: **L2** (station contract, loaded per task).
- Inputs: `design-brief.md`, `design-review.md`, `scope.md`, `travel-sheet.md` are L4. Templates are L3. `_config/` files (when present) are L3.
- Output: `blueprint.md`, `qa-brief.md`, `test-plan.md` are L4.

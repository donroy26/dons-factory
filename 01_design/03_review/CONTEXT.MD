# Station: 03_review

## Purpose
Third station of the factory. Pressure-test `design-brief.md` for build-readiness. Review is not editing the brief; it is checking it. The station produces a verdict — pass forward to `04_manufacturing-kickoff`, or loop back to `02_design` with concrete, addressable findings. The contract makes the verdict mechanical: a rubric, severity-tagged findings, and an automatic route. Vague feedback is a failure mode; "this feels thin" never leaves this station.

## Spawn Context
Station 3 runs as a sub-agent spawned by the `02_design` parent session. The parent has already moved the system folder to `01_design/03_review/<system-name>/` before spawning. The sub-agent is invoked with bounded context: root files (`CLAUDE.md`, `AGENTS.md`, `CONTEXT.md`), the phase contract (`01_design/CONTEXT.MD` if present), this station's contract, and the system folder. Sibling station contracts (`01_scope`, `02_design`, `04_manufacturing-kickoff`) are not loaded. The sub-agent runs exactly once per review pass and exits when the folder is moved. The parent `02_design` session owns the multi-pass loop (spawn review → on loop-back, spawn a child `02_design` to revise → spawn review again, repeat until pass). This sub-agent knows nothing about loop count and does not track it.

## Inputs
- `Work Instructions/active/design-brief.md` — the artifact under review. Primary source.
- `Work Instructions/processed/scope.md` — the upstream contract. Re-read to check the brief against intent.
- `Work Instructions/processed/design-review.md` — present only on a re-review. The prior review's findings are the audit list for this pass.
- `_templates/file-templates/design-review.md` — the review template.
- `_config/review-standards.md` — review doctrine (what counts as a blocker, category definitions, edge cases). **Does not exist yet.** Check the folder; load if present. Declared here so the muscle memory exists when the file arrives.

## Process

### 1. Read inputs
Read `design-brief.md` end-to-end. Read `scope.md` from `processed/` — the brief must serve the scope, and you cannot judge that without both. If `processed/design-review.md` exists, this is a re-review; load it and treat its findings as the prior audit. Check `_config/` for `review-standards.md`; load if present.

### 2. Run the rubric
Walk the brief through six categories in order. Each category yields zero or more findings. A finding is either a **blocker** (system cannot advance) or a **non-blocker** (advance with a note). Categories:

1. **Completeness** — Every template section filled, or marked `N/A — [reason]`. Silent omissions are blockers. N/A without a reason is a blocker. N/A used as an escape hatch (more than two N/As, or N/A on a section the system type clearly needs) is a blocker.
2. **Build-readiness** — Could `04_manufacturing-kickoff` translate this brief into `blueprint.md`, `qa-brief.md`, and `test-plan.md` without re-asking the human or the design agent? Could assembly proceed from those? Missing components, undefined inputs/outputs, or behavior that references unnamed parts are blockers.
3. **Decision rationale** — Every entry in Decisions Made has a one-line rationale that a builder could pressure-test. Rationale that restates the decision ("we chose X because X is better") is a blocker. Decisions with weak but defensible rationale are non-blockers — flag and move on.
4. **Non-Goal sharpness** — Non-Goals are specific, design-level cuts, not vague disclaimers. "We won't gold-plate" is a blocker. Non-Goals that merely repeat scope's out-of-scope without sharpening are a blocker. Zero Non-Goals is a blocker.
5. **Internal consistency** — Components, Behavior, Inputs/Outputs, and Dependencies all reference each other coherently. A behavior step that calls an un-named component is a blocker. An output with no producing component is a blocker. A dependency that nothing depends on is a non-blocker (note it).
6. **Risk and assumption realism** — Risks are concrete failure modes, not generic disclaimers. Assumptions are testable statements, not vibes. "The user will like it" is a blocker-class assumption. Empty risks on a non-trivial system is a blocker. Empty risks on a deliberately minimal system can be N/A — judge by the brief's stated scope.

For each finding: name the **location in brief** (section name, plus sub-item if applicable), the **category**, the **severity**, **what's wrong** in one sentence, and **what's needed to resolve** in one sentence. If you can't write the resolution sentence, the finding isn't concrete enough — sharpen it or drop it.

### 3. If this is a re-review
The prior `design-review.md` in `processed/` lists every finding from the previous pass. Walk each one individually:
- Read the prior finding.
- Check `design-brief.md` for the change that should address it. The Revision Log inside the brief should name it; verify the named change actually appears in the relevant section.
- Mark each prior finding **addressed**, **partially addressed** (treat as a new blocker), or **not addressed** (treat as a new blocker).
- A re-review can also surface *new* findings the prior pass missed. Run the full rubric again; do not assume prior coverage was exhaustive.

The Revision Log alone is not proof. The brief itself is the proof.

### 4. Render the verdict
Mechanical:
- **Zero blockers** → verdict is `pass`. System advances to `04_manufacturing-kickoff`. Non-blocker findings become Notes for Kickoff.
- **One or more blockers** → verdict is `loop-back`. System returns to `02_design`. Every blocker must be addressable; if a "finding" is really an open question the agent couldn't formulate as a fix, escalate it to a travel-sheet flag instead.

The sub-agent renders the verdict. No human sign-off gates this station — the rubric is the gate. The parent `02_design` session reads the verdict via the folder's post-exit location: `04_manufacturing-kickoff/` means pass; `02_design/` means loop-back.

### 5. Draft `design-review.md`
Copy `_templates/file-templates/design-review.md` into `Work Instructions/active/`. Fill every section. The Verdict, Rubric Summary, and Findings sections are mandatory on every pass. The Prior Findings Audit section is mandatory on re-reviews and omitted on first passes. Notes for Kickoff appears only on a `pass` verdict.

### 6. Update the travel sheet
- Set Current Status: Current station, Last updated, State = `passed` or `looped back`, Next action = `Move to 04_manufacturing-kickoff` or `Return to 02_design (loop-back, N findings)`.
- Prepend any Notable Flags surfaced by review that the next station should know about — particularly risks the brief understated or assumptions the agent now doubts.
- Append a Station Log entry. Name the verdict explicitly and the blocker count. On a re-review, note "Re-review pass — M prior findings addressed, K new findings." (The parent `02_design` session knows the loop count; this entry does not.)

### 7. Process consumed inputs
- **On `pass`:** Move `design-brief.md` from `Work Instructions/active/` to `Work Instructions/processed/`. The brief is finalized as an input to `04_manufacturing-kickoff`, which receives `design-review.md` in `active/`.
- **On `loop-back`:** Leave `design-brief.md` in `Work Instructions/active/`. The brief is not finalized — it is going back into revision. The incoming `02_design` child session will read both the brief and the new `design-review.md` from `active/` together. On a re-review, the prior `design-review.md` is already in `processed/` (`02_design` moved it there during the revision pass) and stays there.

### 8. Move the system folder
- **Pass** → relocate to `01_design/04_manufacturing-kickoff/<system-name>/`.
- **Loop-back** → relocate to `01_design/02_design/<system-name>/`.

The folder move is the signal back to the parent `02_design` session. The sub-agent exits after the move.

## Output
- `design-review.md` — filled, in `Work Instructions/active/`. Contains verdict, rubric summary, findings (each with location/category/severity/issue/resolution), and either Notes for Kickoff (on pass) or Prior Findings Audit (on re-review).
- `travel-sheet.md` — updated with new Station Log entry and any new flags.
- `design-brief.md` — moved to `processed/` on pass; left in `active/` on loop-back.
- System folder relocated to `04_manufacturing-kickoff/` (pass) or `02_design/` (loop-back).

## Done Looks Like
- Every rubric category was walked and either yielded findings or was explicitly marked clean.
- Every finding names location, category, severity, what's wrong, and what's needed to resolve — in that order, no missing fields.
- The verdict matches the blocker count mechanically: zero blockers ↔ pass; one or more blockers ↔ loop-back.
- On a re-review, every prior finding is individually accounted for (addressed / partially / not addressed) by reference to the brief itself, not the Revision Log alone.
- On a loop-back verdict, every blocker is concrete enough that the incoming `02_design` child can act on it without re-asking what was meant.
- On a pass verdict, the brief could be handed to `04_manufacturing-kickoff` and translated into build documents without further design work.
- The brief's location matches the verdict: `processed/` on pass, `active/` on loop-back.
- The folder is at the path the verdict dictates. The parent `02_design` session uses path as state.

## Common Failure Modes
- **Vague findings.** "The Behavior section feels weak" is not a finding. Name the specific gap and what would fix it. If you cannot write the resolution sentence, the finding is not real.
- **Editing the brief instead of reviewing it.** This station never modifies `design-brief.md`. If you find yourself rewriting a section, stop — that work belongs to the next `02_design` child session.
- **Passing a brief with quiet doubts.** If the rubric flagged nothing but something still feels off, surface it as a finding or as a travel-sheet flag. Quiet doubt becomes loud failure in assembly.
- **Looping back on taste.** Loop-back is for build-readiness gaps. If the design is buildable but you would have made different choices, that is a non-blocker note, not a loop-back trigger.
- **Treating Revision Log as proof on re-review.** The log claims a change was made; the brief is where you verify it actually was. A claim with no corresponding change in the brief is a blocker.
- **Moving the brief to `processed/` on loop-back.** The brief is still in flight; it stays in `active/` for the next revision pass. Moving it prematurely forces the next child session to retrieve it manually.
- **Skipping the scope re-read.** A brief can be internally consistent and still drift from scope. Without scope as a reference, the rubric runs blind on the most important axis.
- **Inventing findings to look thorough.** Zero findings is a valid outcome. A clean brief is a clean brief.
- **Loading sibling station contracts.** This sub-agent is bounded to root context plus its own contract. Reading `02_design/CONTEXT.MD` or `04_manufacturing-kickoff/CONTEXT.MD` is a context-hygiene violation — the rubric is the contract, not the other stations' processes.

## Layer Annotation
- This contract: **L2** (station contract, loaded per task).
- Inputs: `design-brief.md`, `scope.md`, and any prior `design-review.md` are L4 (system-specific). Template is L3. `_config/review-standards.md` (when it exists) is L3.
- Output: `design-review.md` and `travel-sheet.md` are L4.

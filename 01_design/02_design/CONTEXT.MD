# Station: 02_design

## Purpose
Second station of the factory. Expand the scope statement into a full design brief — what the system is, what it isn't, the gritty details. This is the agent's draft, not the human's dictation. The human is consulted on high-uncertainty decisions at the first pass and signs off on the initial brief; after that, station 2 owns a verify loop with `03_review` and runs it autonomously until the brief passes. If `02_design` cannot proceed at first pass without re-asking what the goal is, scope was incomplete and the system should loop back before any drafting begins.

## Session Modes
Station 2 runs in one of two modes, detected at session start by inspecting `Work Instructions/active/`:

- **Parent session** — first pass for this system. `design-brief.md` does not exist in `active/`. Started by the human after `01_scope` sign-off. Drafts the brief interactively with the human, then owns the verify loop with `03_review` until the brief passes review.
- **Child session** — revision pass. Spawned by the parent during a verify-loop iteration. `design-brief.md` exists in `active/` and `design-review.md` exists in `active/`. Addresses the review's findings autonomously (no human in the loop), then exits. Does not spawn anything.

The mode determines which steps in Process run, and what happens at the end of the session.

## Inputs
- `Work Instructions/active/scope.md` — primary source. Present in parent mode; already moved to `processed/` by the time a child runs.
- `Work Instructions/processed/scope.md` — child mode reads scope from here for re-grounding.
- `Work Instructions/active/design-brief.md` — present only in child mode. The artifact being revised.
- `Work Instructions/active/design-review.md` — present only in child mode. The findings list to address.
- `References/` — any reference material the human has dropped.
- `_templates/file-templates/design-brief.md` — the brief template (used by parent only).
- `_config/design-elicitation.md` — **load in parent mode.** The Hypothesis-Driven Requirements (HDRE) doctrine governing how steps 2, 3, and 6 run: form a working hypothesis, assume aggressively, ask only decision-relevant questions (≤3), stop once remaining uncertainty no longer changes the brief. Child sessions skip it (no human in the loop).
- `_config/design-*.md` — any *other* design doctrine files relevant to the system type from scope. Check the folder; load what's there.

## Process

### 1. Detect mode and read inputs
Inspect `Work Instructions/active/`. If `design-brief.md` is absent, this is a parent session. If `design-brief.md` and `design-review.md` are both present, this is a child session. Read `scope.md` end-to-end (from `active/` in parent mode, `processed/` in child mode). In child mode, read `design-review.md` end-to-end. Skim `References/` titles; open files only when scope or a design decision requires them. **In parent mode, load `_config/design-elicitation.md` (HDRE) — it governs steps 2, 3, and 6.** Also check `_config/` for any `design-*.md` matching the system type; load if present.

### 2. (Parent only) Form hypothesis, assume, sort the unknowns
Run the HDRE pass per `_config/design-elicitation.md`. Concretely:
- **Working hypothesis** — restate scope's intent as "You want [thing] for [audience] so they can [outcome]." Anchor everything against this; don't overfit to scope's wording.
- **Explicit assumptions** — state the practical assumptions you'll build on unless corrected. Each one that shapes the build will land in Decisions Made (a choice) or Risks and Assumptions (a bet).
- **Sort unknowns** into critical (a different answer materially changes the brief), non-critical (polish only), and deferred (resolvable during build). Apply the decision-relevance test in the doctrine. Only **critical** unknowns are question candidates; non-critical and deferred become logged assumptions/open questions.

### 3. (Parent only) Ask the minimum set (targeted)
From the critical bucket only, surface the **fewest decision-relevant questions — hard cap of 3** — ranked by the doctrine's priority order (goal → audience → scope → data → integration → success → timeline → polish). One strong question beats several weak ones; lead with what each changes ("this changes the architecture"). Do not re-interview from scratch. If the critical bucket is empty, **skip this step and draft from scope.**

### 4. Draft or revise the design-brief

**Parent (first pass):** Copy `_templates/file-templates/design-brief.md` into `Work Instructions/active/design-brief.md`. Fill every section. Emphasis varies by system type — branch as follows:

- **ICM workflow:** emphasize stages, handoffs between stages, layer assignments (L0–L4), context-hygiene boundaries, which `_config/` files each stage will need. Components map to stages; Behavior maps to the end-to-end run.
- **app:** emphasize architecture, data model, runtime/environment, external dependencies, user-facing surface. Components are modules or services; Behavior is the user journey or API contract.
- **content piece:** emphasize voice, structure, audience, distribution channel, success metric. Components are sections of the piece; Behavior is how a reader/viewer moves through it.
- **research kit:** emphasize the research question, sources, methodology, deliverable shape, stopping criteria. Components are workstreams; Behavior is the research process.
- **script bundle:** emphasize invocation, inputs/outputs per script, error handling, dependencies. Components are scripts; Behavior is the orchestration.
- **other:** name what it's closest to in scope, then borrow that branch's emphasis. Note the choice in Decisions Made.

Every template section gets a real entry or an explicit "N/A — [why]." No silent omissions.

**Child (revision pass):** Open `design-brief.md` and `design-review.md`. Address every blocker finding in the review. For each finding, locate the section in the brief named in the finding's Location field and revise it per the finding's "What's needed to resolve" sentence. Update affected sections in place. Do not rewrite untouched sections. If a finding genuinely cannot be addressed without escalation (scope conflict, irreconcilable constraint), escalate it to a travel-sheet flag and document the deferral in the Revision Log. Deferrals should be rare; a deferred blocker will block again on re-review.

### 5. Log decisions
Every design decision the agent made on the human's behalf goes into the Decisions Made section with a one-line rationale. Parent sessions populate this from scratch. Child sessions append new entries for decisions the revision introduced; existing entries are not edited.

### 6. (Parent only) Walk the human through the draft
This walkthrough is the safety check for the assumptions you made in step 2 instead of asking — the human reviews the *consequences* in one pass rather than answering questions up front (HDRE, step G). Read the goal restatement, the Non-Goals, and the Decisions Made section back to the human, and explicitly surface the assumptions you were least sure of so they can be corrected. These are the parts most likely to drift from intent. Capture any corrections. Revise inline. Get explicit sign-off on the initial brief — this is the only human sign-off in the verify loop. The loop itself runs autonomously after this point.

### 7. (Child only) Append a Revision Log entry
Append one entry to the Revision Log inside `design-brief.md`. Name the findings addressed, the sections changed (in one or two lines), and any findings deferred with their reason. The log is the audit trail; without it, the next review cannot tell what was addressed vs ignored.

### 8. Update the travel sheet
- Set Current Status: Current station, Last updated, State = `passed`, Next action = `Move to 03_review`.
- Prepend any Notable Flags surfaced (assumptions, deferred decisions, risks, deferred findings on child sessions).
- Append a Station Log entry. On a child session, name it explicitly: "Revision pass — addressed N findings from design-review.md."

### 9. Process consumed inputs
- **Parent:** move `scope.md` from `Work Instructions/active/` to `Work Instructions/processed/`. `design-brief.md` stays in `active/` — it is going into review next, not finalized.
- **Child:** move `design-review.md` from `Work Instructions/active/` to `Work Instructions/processed/`. `design-brief.md` stays in `active/`.

### 10. Move the system folder
Relocate to `01_design/03_review/<system-name>/`.

### 11. End of session

**Child:** exit. The parent is watching for this exit; it will spawn review next.

**Parent:** enter the verify loop.
1. Spawn `03_review` as a sub-agent pointed at the system, with bounded context loading (root files, the phase contract, `01_design/03_review/CONTEXT.MD`, and the system folder; no sibling station contracts).
2. Wait for the sub-agent to exit. Inspect the system folder's location.
3. If at `01_design/04_manufacturing-kickoff/<system-name>/`: review passed. The parent's role is done. Exit.
4. If at `01_design/02_design/<system-name>/`: review looped back. Spawn a child `02_design` session pointed at the system, with bounded context loading (root files, the phase contract, this contract, and the system folder). The child will revise the brief and move the folder back to `01_design/03_review/`.
5. Wait for the child to exit. Spawn `03_review` again. Loop to step 2.

The parent does not impose a maximum loop count. If review keeps looping back, the responsibility is the child revision sessions' to escalate via travel-sheet flags or by deferring findings the brief cannot reconcile.

## Output
- `design-brief.md` — filled (parent) or revised (child), in `Work Instructions/active/`. Includes a Revision Log section, empty on first pass and populated on each child run.
- `travel-sheet.md` — updated with a Station Log entry and any new flags.
- `scope.md` (parent) or `design-review.md` (child) moved to `processed/`.
- System folder relocated to `01_design/03_review/`.
- **Parent only:** the verify loop concluded with a `pass` verdict before parent exit. The system folder rests at `01_design/04_manufacturing-kickoff/` when the parent exits.

## Done Looks Like
- Every section of `design-brief.md` is filled or explicitly marked N/A with a reason.
- A stranger reading only `design-brief.md` could start building without needing scope or any prior context.
- Decisions Made is non-empty and each entry has a one-line rationale a reviewer can pressure-test.
- Non-Goals sharpens scope's out-of-scope with design-level cuts (specific components ruled out, specific behaviors not pursued).
- **Parent only:** the human was walked through goal, non-goals, and decisions on the initial draft and signed off. The verify loop ran and concluded with a pass.
- **Child only:** every blocker finding in `design-review.md` is addressed (or escalated to a travel-sheet flag with reason). The Revision Log records what changed.

## Common Failure Modes
- **Mode misdetection.** Treating a child session as parent (re-asking the human) or a parent as child (looking for a non-existent review). Always check `active/` contents before deciding.
- **Re-interviewing the human from scratch.** Parent mode: scope already covered the broad questions. Run the HDRE pass (`_config/design-elicitation.md`) — assume aggressively, ask only decision-relevant questions on items genuinely unresolved.
- **Over-asking / blowing the ≤3 cap.** Surfacing questions whose answers wouldn't change the brief, or stacking more than three. If you have a long list, you're conflating critical unknowns with polish — re-sort and assume the rest. The walkthrough (step 6) is where assumptions get checked, not the question pass.
- **Child trying to ask the human.** There is no human in a child session. If a finding cannot be addressed without human input, defer it with a travel-sheet flag — do not invent answers.
- **Silent decisions.** A choice that shapes the build but isn't in Decisions Made is a landmine for review and assembly. Log it or don't make it.
- **Drift into the *how-to-build*.** Design names components, behavior, structure. It does not specify build steps, sequence, or terse instructions — that is `04_manufacturing-kickoff`'s job. If you find yourself writing imperatives ("first do X, then Y"), stop.
- **Vague Non-Goals.** "We won't gold-plate" is not a non-goal. Name specific components, behaviors, or features that are deliberately excluded.
- **N/A as escape hatch.** If half the template is N/A, the wrong type was picked or the design is too shallow. Push back before signing off.
- **Skipping the human walkthrough.** Parent only. The brief is the agent's draft, but the goal belongs to the human. Misalignment caught here costs minutes; caught in assembly, it costs hours.
- **Child rewriting untouched sections.** Revisions are surgical. A child session that rewrites sections the review did not flag introduces drift and breaks the audit trail.
- **Rewriting silently on a revision pass.** The Revision Log is the audit trail. Without it, the next review cycle cannot tell what was addressed vs ignored.
- **Parent abandoning the verify loop.** Moving the folder to 03_review and exiting (without spawning review and watching) leaves the system stuck. The parent owns the loop until pass.
- **Parent imposing a loop count cap.** No cap. If a brief cannot pass review, the right answer is a flag or a deferral inside the brief — not silently giving up.

## Layer Annotation
- This contract: **L2** (station contract, loaded per task).
- Inputs: `scope.md`, `design-brief.md`, `design-review.md` are L4 (system-specific). Templates are L3. `_config/design-elicitation.md` and any other `_config/design-*.md` are L3.
- Output: `design-brief.md` and `travel-sheet.md` are L4.

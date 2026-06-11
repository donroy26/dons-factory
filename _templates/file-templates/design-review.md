# Design Review: [system-name]

<!--
The design review is the pressure test. Written by the review agent, read by
either `02_design` (on loop-back) or `04_manufacturing-kickoff` (on pass).
The agent renders the verdict mechanically from blocker count. No human
sign-off gates this station — the rubric is the gate.

Fill the mandatory sections every pass. Prior Findings Audit appears only on
re-reviews. Notes for Kickoff appears only on a `pass` verdict.

Delete these HTML comments before saving the final file.
-->

## Verdict
<!--
One line. Mechanical: zero blockers → `pass`. One or more blockers →
`loop-back`. Include the blocker count and the route.

Examples:
  pass — 0 blockers, 2 non-blocker notes → advance to 04_manufacturing-kickoff
  loop-back — 3 blockers, 1 non-blocker → return to 02_design
-->
[verdict — N blockers, M non-blockers → next station]

## Rubric Summary
<!--
One line per category. State `clean` or the finding count. This is the
at-a-glance for the next station and for the travel sheet.

Categories are fixed; do not rename or reorder. If a category genuinely
does not apply (rare), write `N/A — [reason]` instead of `clean`.
-->
- **Completeness** — [clean | N findings (B blockers / NB non-blockers)]
- **Build-readiness** — [clean | N findings ...]
- **Decision rationale** — [clean | N findings ...]
- **Non-Goal sharpness** — [clean | N findings ...]
- **Internal consistency** — [clean | N findings ...]
- **Risk and assumption realism** — [clean | N findings ...]

## Findings
<!--
One entry per finding. Order: blockers first, then non-blockers. Within
severity, group by category. Use a stable ID (F1, F2, ...) so the next
review can reference them.

Every finding has all five fields. If you cannot write the Resolution
sentence, the finding is not concrete enough — sharpen it or drop it.

If zero findings, write "None." and move on.
-->

### F1 — [short title]
- **Location:** [section name in design-brief.md, plus sub-item if applicable]
- **Category:** [one of the six rubric categories]
- **Severity:** [blocker | non-blocker]
- **What's wrong:** [one sentence]
- **What's needed to resolve:** [one sentence — actionable, specific]

## Prior Findings Audit
<!--
Mandatory on a re-review. Omit this section entirely on first-pass reviews.

For every finding in the prior `design-review.md` (now in
`Work Instructions/processed/`), walk it individually. The Revision Log in
the brief claims what was changed; verify the change is actually in the
brief, in the relevant section. The log is not proof.

Items marked partially or not addressed become new blockers in the
Findings section above. Do not silently downgrade prior blockers.
-->

### Prior F1 — [original title]
- **Status:** [addressed | partially addressed | not addressed]
- **Evidence in brief:** [section reference or "absent"]
- **If partially / not addressed:** [reference to new finding ID, e.g., "see F3"]

## Notes for Kickoff
<!--
Mandatory on a `pass` verdict. Omit on `loop-back`.

Non-blocker findings live here as notes the next station should keep in
mind. Also: anything the rubric did not catch but a builder would benefit
from knowing — assumptions that held but feel fragile, decisions that
passed but on thin rationale, areas where blueprint detail will matter
more than usual.

Each entry one or two lines. Reference the finding ID if it came from the
Findings section above.
-->
- [Note, with finding reference if applicable]

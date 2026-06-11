# Retrofit Scope: [system-name]

<!--
Retrofit scope is the contract for reworking an already-live system. It is
the field-service twin of scope.md, but it does NOT birth a system — the
system already exists, is deployed, and has a full original build bundle in
Work Instructions/processed/. This doc scopes a surgical change against that
live system, not a rebuild.

It does two jobs the floor splits across scope.md and the kickoff's
test-plan.md: it names the rework (R# items) AND carries the fix-specific
test cases (RT# cases) that 03_test runs. Field service is compressed — one
doc feeds both the retrofit and its verification.

Keep it tight and surgical. Every R# is a discrete change; every R# is
covered by at least one RT# case. Out of Scope is load-bearing here — it is
what keeps a retrofit from sprawling into a rebuild.

Written fresh to Work Instructions/active/ at this station. Fill every
section. Delete these HTML comments before saving.

ID prefixes are stable, never renumber:
  R#  — rework items (the discrete changes 02_retrofit makes)
  RT# — retrofit test cases (the fix-specific checks 03_test runs)
-->

## Problem Report
<!--
What triggered the service call. The in-service symptom, the defect, the
change request — in the human's terms, plus any Notable Flag on the travel
sheet that seeded it. This is the "why we pulled the unit." One short
paragraph. Describe the problem, not the fix.
-->
[What is wrong with / needs changing on the live system.]

## Retrofit Goal
<!--
One sentence. What this rework changes, in active voice. The outcome, not
the steps. If it takes two sentences, the retrofit is probably more than one
change — consider whether it should split.
Bad:  "Fix the system."
Good: "Stop the weekly post generator from duplicating the prior week's hook."
-->
[One sentence.]

## Rework Items
<!--
The discrete changes to make, each ID-tagged. 02_retrofit addresses these by
ID the way assembly addresses Q#/T#. Each R# is one surgical change against
System/ — locate, change, done. A rework item that requires rebuilding a
component from scratch is a signal the system may belong back in the main
factory line, not field service; flag it rather than smuggling a rebuild in
under one R#.
  - **R#** — [the change to make, stated as an imperative against System/].
-->
- **R1** — [change to make].
- **R2** — [change to make].

## Success Looks Like
<!--
2–4 observable signals that the retrofit worked. A signal is something a
person could check and agree on. Stay at the outcome layer — the RT# cases
below are where the mechanical verification lives.
-->
- [Observable signal 1]
- [Observable signal 2]

## Out of Scope
<!--
The cuts. LOAD-BEARING for a retrofit. Name what this rework deliberately
will NOT touch — the components to leave alone, the behavior to preserve
untouched, the adjacent problems that are not this service call. This is the
fence that keeps a surgical fix from becoming a rebuild. At least one entry.
-->
- [Cut 1 — what this retrofit leaves untouched]
- [Cut 2]

## Test Cases
<!--
The fix-specific verification, ID-tagged RT#, mirroring test-plan.md's case
shape so 03_test reads them the way test-stand reads T# cases. Every R#
rework item is covered by at least one RT# case. Note which R# each case
verifies.

03_test runs these RT# cases AND re-runs the ORIGINAL test-plan.md (pulled
from processed/) as a regression net — so these cases need only cover the
NEW fix behavior, not re-state the original cases. Do not duplicate the
original T# cases here.

Group order is fixed: Happy Path first, then Edge Cases / Unhappy Paths.
For non-runnable systems (content piece, research kit), cases become
reader/reviewer checks: "Read X. Verify reader can answer Y."
-->

### Happy Path

#### RT1 — [short title]  <!-- verifies: R# -->
- **Setup:** [preconditions, inputs]
- **Action:** [what to do]
- **Expected:** [observable outcome]
- **Pass:** [what counts as success]

### Edge Cases / Unhappy Paths

#### RT2 — [short title]  <!-- verifies: R# -->
- **Setup:** [...]
- **Action:** [...]
- **Expected:** [...]
- **Pass:** [...]

## Regression Scope
<!--
One line confirming the regression net: 03_test re-runs the original
test-plan.md from processed/ in full. Name any original T# cases that this
retrofit is EXPECTED to change the behavior of — so 03_test knows a changed
result on those is intended, not a regression. Use "None — retrofit changes
no original behavior." if the fix is purely additive.
-->
- [T# cases whose original behavior this retrofit intentionally changes, or "None."]

## System Type
<!--
Copy from the original scope.md (in processed/). This routes config
selection at 02_retrofit — which build-conventions apply to the rework.
Do not re-derive it; carry it forward.

Allowed: ICM workflow | app | content piece | research kit | script bundle | other
-->
[type]

## Constraints and Flags
<!--
Hard constraints the rework must respect: behavior that must be preserved,
interfaces that must not break, dependencies, deadlines. Also note
assumptions to validate later — these become travel-sheet flags.
Use "—" if genuinely none. Do not invent constraints to fill the section.
-->
- [Constraint or flag, one line each]

## Human Sign-Off
<!--
The moment the human agreed the retrofit goal and rework items are correct.
One line. This is the gate out of the field-service scope station.
-->
- [YYYY-MM-DD] — Confirmed by [human name or initials].

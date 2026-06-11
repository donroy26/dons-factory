# QA Brief: [system-name]

<!--
The QA brief is the spec-match checklist. QA reads only this doc plus
named _config/ quality standards plus the system itself. QA's job: does
the built system match what was specified? Not "does it work" — that is
the test-plan's job.

Every item is a check: a statement of what should be true about the
built system, plus how to verify it, plus what counts as a pass. No
rationale.

Fill every section. Delete HTML comments before saving.
-->

## What QA Verifies
<!-- One sentence. The spec-match question for this system. -->
[One sentence.]

## Standards to Apply
<!--
The _config/ quality-standards files QA loads alongside this brief.
Name each. Use "—" if none exist yet.
-->
- [_config/...]

## Spec Checks
<!--
The build's claims, restated as checks. Group by area. Each check has:
  - A stable ID (Q1, Q2, ...) so quality-assessment.md can reference it
  - The claim (one line)
  - Verify (how to confirm — file to open, command to run, structure to inspect)
  - Pass (the observable that proves it)

Group order is fixed: Structure, Components, Interfaces, Dependencies,
Constraints. Skip a group with "None." rather than omitting the heading.
-->

### Structure
- **Q1** — [Claim]. **Verify:** [how]. **Pass:** [observable].

### Components
- **Q2** — [Claim]. **Verify:** [how]. **Pass:** [observable].

### Interfaces
- **Q3** — [Claim]. **Verify:** [how]. **Pass:** [observable].

### Dependencies
- **Q4** — [Claim]. **Verify:** [how]. **Pass:** [observable].

### Constraints
<!--
Constraints from blueprint, restated as checks. The thing the build was
told not to do, verified as not done.
-->
- **Q5** — [Constraint check]. **Verify:** [how]. **Pass:** [observable].

## Pass Criteria
<!--
The threshold for "QA passes." Default: every check passes. If some
checks are soft (warning, not failure), state that here.
-->
- [Criterion]

## On Fail
<!--
What QA does when a check fails. Default: produce quality-assessment.md
naming the failed check IDs and the verdict, then loop the system back
to 01_assembly.
-->
- [Action]

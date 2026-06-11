# Test Plan: [system-name]

<!--
The test plan is the function-verify script. Test-stand reads only this
doc plus the system. Test-stand's job: does the system actually do what
it is supposed to do? Not "does it match spec" — that is QA's job. If a
case in here checks file structure or component existence, move it to
qa-brief.md.

Every test case has setup, action, expected observable, pass condition.
No rationale.

Fill every section. Delete HTML comments before saving.
-->

## What Test-Stand Verifies
<!-- One sentence. The function question for this system. -->
[One sentence.]

## Test Discipline
<!--
The _config/ test-discipline files test-stand loads. Name each. Use "—"
if none exist yet.
-->
- [_config/...]

## Test Cases
<!--
One entry per case. Each has:
  - A stable ID (T1, T2, ...) so test-report.md can reference it
  - A short title
  - Setup: preconditions, inputs, fixtures
  - Action: what to do (one or two imperatives)
  - Expected: the observable outcome
  - Pass: what counts as success

Group order is fixed: Happy Path first, then Edge Cases / Unhappy Paths.

For non-runnable systems (content piece, research kit), cases become
reader/reviewer checks: "Read X. Verify reader can answer Y."
-->

### Happy Path

#### T1 — [short title]
- **Setup:** [preconditions, inputs]
- **Action:** [what to do]
- **Expected:** [observable outcome]
- **Pass:** [what counts as success]

### Edge Cases / Unhappy Paths

#### T2 — [short title]
- **Setup:** [...]
- **Action:** [...]
- **Expected:** [...]
- **Pass:** [...]

## Pass Criteria
<!--
The threshold for "test-stand passes." Default: every case passes. If
some cases are stretch goals or known-flaky, state that.
-->
- [Criterion]

## On Fail
<!--
What test-stand does when a case fails. Default: produce test-report.md
naming the failed case IDs and the verdict, then loop the system back
to 01_assembly.
-->
- [Action]

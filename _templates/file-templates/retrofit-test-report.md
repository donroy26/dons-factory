# Retrofit Test Report: [system-name]

<!--
The retrofit test report is 03_test's verdict and evidence. 03_test writes
it; the retrofit child reads it on loop-back, retrofit-acceptance reads it on
pass. It is written fresh to Work Instructions/active/ on every test pass,
overwriting any prior copy there.

This is the field-service twin of test-report.md, with one defining
difference: 03_test runs TWO case families on every pass —
  - RT# fix cases, from retrofit-scope.md (does the rework do what it should?)
  - T# regression cases, from the ORIGINAL test-plan.md in processed/ (did the
    rework break anything the live system already did?)
Both families are required. A failure in either is a loop-back to 02_retrofit.

Verdict, Test Summary, and Test Results are mandatory on every pass.
Prior-Run Audit appears only on a re-run. Notes for Acceptance appears only
on a pass. Delete HTML comments before saving.
-->

## Verdict
<!--
One word, then one line. Mechanical over required cases across BOTH families:
pass if every required RT# fix case AND every required T# regression case
passes; loop-back if one or more required cases (fix or regression) fail.
Failed soft (stretch / known-flaky) cases do not change the verdict. A T#
case whose changed result is named in retrofit-scope.md's Regression Scope is
an INTENDED change, not a regression failure.
-->
**[pass / loop-back]** — [one-line statement: N of M required cases passed (fix + regression).]

## Test Summary
<!--
The headline counts, split by family so a reader sees fix vs regression at a
glance.
-->
- **Fix cases (RT#) run:** [count] — **passed:** [count] / **failed (required):** [count]
- **Regression cases (T#) run:** [count] — **passed:** [count] / **failed (required):** [count]
- **Soft failures:** [count, or "None."]
- **Discipline applied:** [_config/ files loaded, or "—"]

## Test Results
<!--
Every case ID, with result and the observed outcome. Pass entries can be
terse; fail entries must name what was observed and what would make the case
pass. For non-runnable systems, "Observed" is the reviewer observation.

  - **RT#/T#** — [pass / FAIL]. Observed: [what actually happened].
    [On fail add:] Needs: [what would make it pass].
-->

### Fix Cases (RT#, from retrofit-scope.md)

#### Happy Path
- **RT1** — [pass / FAIL]. Observed: [...]. <!-- Needs: [...] on fail -->

#### Edge Cases / Unhappy Paths
- **RT2** — [pass / FAIL]. Observed: [...].

### Regression Net (T#, from original test-plan.md)
<!--
The original test-plan.md cases, re-run from processed/. A T# that fails here
means the rework broke original behavior — unless retrofit-scope.md's
Regression Scope named it as an intended change, in which case mark it
INTENDED and do not count it as a failure.
-->
- **T1** — [pass / FAIL / intended-change]. Observed: [...].

## Failed Cases
<!--
The loop-back action list, present only when the verdict is loop-back. One
line per failed required case (RT# or T#) — the retrofit child works this
list. Tag each as fix or regression. Omit the section entirely on a pass.
-->
- **RT#/T#** — [fix / regression]. [what was observed] → [what would make it pass].

## Prior-Run Audit
<!--
Re-runs only. Omit on the first pass. The prior retrofit-test-report.md is
read from active/ (NOT processed/) — the retrofit loop leaves it there and
03_test overwrites it. Account for every case that failed in the prior report,
plus any new break.
-->
- **Resolved:** [case IDs that failed last pass and now pass, or "None."]
- **Still failing:** [case IDs that failed last pass and still fail, or "None."]
- **Newly broken:** [case IDs that passed last pass and fail now — fix or regression, or "None."]

## Notes for Acceptance
<!--
Pass verdict only. Failed soft cases, T# results intentionally changed by the
retrofit (cross-reference Regression Scope), observations worth carrying to
the human checkpoint. Omit on loop-back. Use "None." if clean.
-->
- [Note]

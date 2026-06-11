# Test Report: [system-name]

<!--
The test report is test-stand's verdict and evidence. Test-stand writes it;
the assembly child reads it on loop-back, acceptance reads it on pass. It is
written fresh to Work Instructions/active/ on every test pass, overwriting
any prior copy there.

Test-stand's job is function, not spec-match. Every entry confirms the built
system DOES what test-plan.md says it should. "Is the component there / does
it match the blueprint" belongs in quality-assessment.md, not here.

Verdict, Test Summary, and Test Results are mandatory on every pass.
Prior-Run Audit appears only on a re-run. Notes for Acceptance appears only
on a pass. Delete HTML comments before saving.
-->

## Verdict
<!--
One word, then one line. The verdict is mechanical over required cases:
pass if every required case passes; loop-back if one or more required cases
fail. Failed soft (stretch / known-flaky) cases do not change the verdict.
-->
**[pass / loop-back]** — [one-line statement: N of M required cases passed.]

## Test Summary
<!--
The headline counts. Keep it scannable.
-->
- **Cases run:** [count]
- **Passed:** [count]
- **Failed (required):** [count]
- **Soft failures:** [count, or "None."]
- **Discipline applied:** [_config/ files loaded, or "—"]

## Test Results
<!--
Every T-ID from test-plan.md, in the plan's fixed group order (Happy Path
first, then Edge Cases / Unhappy Paths), with result and the observed
outcome. Pass entries can be terse; fail entries must name what was observed
and what would make the case pass. For non-runnable systems, "Observed" is
the reviewer observation.

  - **T#** — [pass / FAIL]. Observed: [what actually happened].
    [On fail add:] Needs: [what would make it pass].
-->

### Happy Path
- **T1** — [pass / FAIL]. Observed: [...]. <!-- Needs: [...] on fail -->

### Edge Cases / Unhappy Paths
- **T2** — [pass / FAIL]. Observed: [...].

## Failed Cases
<!--
The loop-back action list, present only when the verdict is loop-back. One
line per failed required T-ID — the assembly child works this list. Omit the
section entirely on a pass.
-->
- **T#** — [what was observed] → [what would make it pass].

## Prior-Run Audit
<!--
Re-runs only. Omit on the first pass. Account for every case that failed in
the prior test-report.md (read from processed/), plus any regression.
-->
- **Resolved:** [T-IDs that failed last pass and now pass, or "None."]
- **Still failing:** [T-IDs that failed last pass and still fail, or "None."]
- **Regressed:** [T-IDs that passed before and fail now, or "None."]

## Notes for Acceptance
<!--
Pass verdict only. Failed soft (stretch / known-flaky) cases, observations
worth carrying to the human checkpoint, anything that worked but a reviewer
should keep an eye on. Omit on loop-back. Use "None." if clean.
-->
- [Note]

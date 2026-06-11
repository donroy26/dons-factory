# Quality Assessment: [system-name]

<!--
The quality assessment is QA's verdict and evidence. QA writes it; the
assembly child reads it on loop-back, acceptance reads it on pass. It is
written fresh to Work Instructions/active/ on every QA pass, overwriting
any prior copy there.

QA's job is spec-match, not function. Every entry confirms the built
system IS what qa-brief.md specified. "Does it work" belongs in
test-report.md, not here.

Verdict, Check Summary, and Check Results are mandatory on every pass.
Prior-Run Audit appears only on a re-run. Notes for Test-Stand /
Acceptance appears only on a pass. Delete HTML comments before saving.
-->

## Verdict
<!--
One word, then one line. The verdict is mechanical: pass if every
required check passes; loop-back if one or more required checks fail.
-->
**[pass / loop-back]** — [one-line statement: N of M checks passed.]

## Check Summary
<!--
The headline counts. Keep it scannable.
-->
- **Checks run:** [count]
- **Passed:** [count]
- **Failed (required):** [count]
- **Soft warnings:** [count, or "None."]
- **Standards applied:** [_config/ files loaded, or "—"]

## Check Results
<!--
Every Q-ID from qa-brief.md, in group order, with result and the observed
value. Pass entries can be terse; fail entries must name what was observed
and what would make the check pass.

  - **Q#** — [pass / FAIL]. Observed: [what was actually found].
    [On fail add:] Needs: [what would make it pass].
-->

### Structure
- **Q1** — [pass / FAIL]. Observed: [...]. <!-- Needs: [...] on fail -->

### Components
- **Q2** — [pass / FAIL]. Observed: [...].

### Interfaces
- **Q3** — [pass / FAIL]. Observed: [...].

### Dependencies
- **Q4** — [pass / FAIL]. Observed: [...].

### Constraints
- **Q5** — [pass / FAIL]. Observed: [...].

## Failed Checks
<!--
The loop-back action list, present only when the verdict is loop-back.
One line per failed Q-ID — the assembly child works this list. Omit the
section entirely on a pass.
-->
- **Q#** — [what is wrong] → [what would make it pass].

## Prior-Run Audit
<!--
Re-runs only. Omit on the first pass. Account for every check that failed
in the prior quality-assessment.md, plus any regression.
-->
- **Resolved:** [Q-IDs that failed last pass and now pass, or "None."]
- **Still failing:** [Q-IDs that failed last pass and still fail, or "None."]
- **Regressed:** [Q-IDs that passed before and fail now, or "None."]

## Notes for Test-Stand / Acceptance
<!--
Pass verdict only. Soft-check warnings, observations worth carrying
forward, anything fragile that passed spec but a downstream station
should keep an eye on. Omit on loop-back. Use "None." if clean.
-->
- [Note]

# Acceptance Checklist: [system-name]

<!--
The acceptance checklist is the floor's hard human checkpoint before
deployment. UNLIKE the check-station reports (quality-assessment.md,
test-report.md), the verdict here is NOT mechanical. The agent pre-walks
the full bundle and pre-fills every check with a finding; the HUMAN reads
the findings and renders accept / reject. Agent prepares, human decides.

This is the one station that reads everything — the full in-flight bundle
plus System/. The checks below reduce that holistic review to a record.

Written fresh to Work Instructions/active/ on every acceptance session.
- On ACCEPT: this file finalizes with the rest of the bundle — the whole
  bundle moves active/ -> processed/, and the folder moves to
  03_deployment/01_live-systems/. The system arrives with active/ empty.
- On REJECT: nothing finalizes. This file stays in active/ and rides back
  with the folder (build defect -> 01_assembly, design defect ->
  01_design/02_design) so the next session sees the rejection reasons.

A-IDs (A1, A2, …) are stable. Add items as a system needs them; never
renumber. Delete these HTML comments before saving.
-->

## Verdict
<!--
One word, then one line. The HUMAN renders this — not the agent, not a
count of passed checks. The agent leaves it blank and presents findings;
the human fills it in at sign-off.
-->
**[accept / reject]** — [one-line statement of the human's decision.]

## Bundle Reviewed
<!--
The full bundle the agent pre-walked. Acceptance is the holistic station:
it reads everything, the deliberate exception to bounded context. Tick what
was actually read this session.
-->
- [ ] `scope.md` (re-read — the original contract with the human)
- [ ] `blueprint.md`
- [ ] `qa-brief.md` / `quality-assessment.md`
- [ ] `test-plan.md` / `test-report.md`
- [ ] `assembly-debrief.md` (incl. Revision Log)
- [ ] `travel-sheet.md` (Notable Flags + Station Log)
- [ ] `System/` (the actual built artifact)

## Acceptance Checks
<!--
The agent fills each finding before presenting to the human. A finding is
[clear] (nothing blocks), [concern] (the human should weigh this), or
[blocker] (the agent believes this should reject). The human is free to
override any finding — these inform the verdict, they do not gate it.

  - **A#** — [clear / concern / blocker]. Finding: [what the agent observed].
-->

### Scope satisfied
<!-- Re-read scope.md. Does the built system meet the goal the human signed off on? -->
- **A1** — [clear / concern / blocker]. Goal met: [does System/ deliver scope.md's Goal?].
- **A2** — [clear / concern / blocker]. Success criteria: [each "Success Looks Like" signal — met / not met, observed].
- **A3** — [clear / concern / blocker]. Out-of-scope respected: [nothing past scope.md's cuts was built].

### Quality passed
<!-- Read quality-assessment.md. Confirm QA's verdict and review carried-forward notes. -->
- **A4** — [clear / concern / blocker]. QA verdict: [pass, per quality-assessment.md]. Soft warnings / Notes for Acceptance reviewed: [disposition].

### Function passed
<!-- Read test-report.md. Confirm test-stand's verdict and review carried-forward notes. -->
- **A5** — [clear / concern / blocker]. Test verdict: [pass, per test-report.md]. Soft failures / Notes for Acceptance reviewed: [disposition].

### Flags resolved or accepted
<!--
Walk every Notable Flag on the travel sheet. Each must be resolved or
CONSCIOUSLY accepted by the human — not silently carried into production.
One line per flag.
-->
- **A6** — [clear / concern / blocker]. Travel-sheet flags: [each flag — resolved / accepted-by-human / outstanding].

### Deployment readiness
<!--
Anything the system needs to actually run or ship: run/deploy steps,
dependencies present, config wired, target location ready. The system is
about to go live — confirm it can.
-->
- **A7** — [clear / concern / blocker]. Readiness: [can it run/ship as-is? run steps, deps, config — observed].

## Agent Recommendation
<!--
The agent's one-paragraph read of the bundle: ready to accept, or the
specific concerns/blockers the human should weigh. This is a recommendation,
explicitly NOT the verdict. The human decides.
-->
[Agent's summary. Name any [concern]/[blocker] A-IDs and why.]

## Reject Reasons and Routing
<!--
REJECT only. Omit the section entirely on accept. One line per reason, each
classified by defect type so the routing is unambiguous:
  - build defect  -> folder returns to 02_factory-floor/01_assembly (full QA->test re-run)
  - design defect -> folder returns to 01_design/02_design (+ travel-sheet flag)
  - ambiguous     -> default to 01_assembly
Acceptance never silently re-scopes. If a reason reopens design, it is named
here and flagged on the travel sheet.
-->
- **[reason]** — [build defect / design defect] → [route target].
- **Routing decision:** [where the folder goes, and why.]

## Human Sign-Off
<!--
The gate out of the station. The human's explicit accept/reject, dated. No
sign-off, no verdict — the agent does not self-accept.
-->
- [YYYY-MM-DD] — **[accepted / rejected]** by [human name or initials].

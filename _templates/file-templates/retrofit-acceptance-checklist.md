# Retrofit Acceptance Checklist: [system-name]

<!--
The retrofit acceptance checklist is field service's hard human checkpoint
before a serviced system returns to production. It is the twin of
acceptance-checklist.md. UNLIKE the check station's report
(retrofit-test-report.md), the verdict here is NOT mechanical. The agent
pre-walks the full retrofit bundle and pre-fills every check with a finding;
the HUMAN reads the findings and renders the verdict. Agent prepares, human
decides.

This is the field-service station that reads everything — the full retrofit
bundle (retrofit-scope, retrofit-debrief, retrofit-test-report) plus System/,
anchored against the ORIGINAL scope.md in processed/. The checks below reduce
that holistic review to a record.

Written fresh to Work Instructions/active/ on every retrofit-acceptance
session. There are three outcomes:
- ACCEPT: the retrofit succeeded. This file finalizes with the rest of the
  retrofit bundle — the bundle moves active/ -> processed/retrofit-YYYY-MM-DD/
  (a dated subfolder), and the folder returns to 03_deployment/01_live-systems/
  (back in service — field service is a loop, not a forward path).
- REJECT (for rework): nothing finalizes. This file stays in active/ and
  rides back with the folder (build defect -> 02_retrofit, scope defect ->
  02_field-service/01_scope) so the next session sees the rejection reasons.
- RETURN FOR RETIREMENT: the human judges no viable retrofit exists. The
  bundle finalizes (the closed, unsuccessful service cycle is recorded), and
  the folder returns to 01_live-systems flagged retirement-recommended — the
  human retires it from there (the single retirement door).

Field service is self-contained: a reject NEVER escalates into the main
01_design phase. RA-IDs (RA1, RA2, …) are stable; never renumber. Delete
these HTML comments before saving.
-->

## Verdict
<!--
One word, then one line. The HUMAN renders this — not the agent, not a count
of passed checks. The agent leaves it blank and presents findings; the human
fills it in at sign-off.
Values: accept / reject / return-for-retirement.
-->
**[accept / reject / return-for-retirement]** — [one-line statement of the human's decision.]

## Bundle Reviewed
<!--
The full retrofit bundle the agent pre-walked, anchored on the original
scope. Tick what was actually read this session.
-->
- [ ] `retrofit-scope.md` (the retrofit contract — R# items, RT# cases, Out of Scope)
- [ ] `retrofit-debrief.md` (incl. Preserved attestation and Revision Log)
- [ ] `retrofit-test-report.md` (fix + regression results)
- [ ] `processed/scope.md` (the original goal — does the retrofit still serve it?)
- [ ] `travel-sheet.md` (Notable Flags + Station Log)
- [ ] `System/` (the reworked artifact)

## Acceptance Checks
<!--
The agent fills each finding before presenting to the human. A finding is
[clear] (nothing blocks), [concern] (the human should weigh this), or
[blocker] (the agent believes this should reject). The human is free to
override any finding — these inform the verdict, they do not gate it.

  - **RA#** — [clear / concern / blocker]. Finding: [what the agent observed].
-->

### Retrofit scope satisfied
<!-- Re-read retrofit-scope.md. Does the reworked system meet the retrofit goal? -->
- **RA1** — [clear / concern / blocker]. Retrofit goal met: [does System/ deliver retrofit-scope.md's Goal?].
- **RA2** — [clear / concern / blocker]. Rework items: [each R# — delivered / not, observed in System/].
- **RA3** — [clear / concern / blocker]. Out of Scope respected: [the surgical boundary held — nothing retrofit-scope preserved was touched; cross-check retrofit-debrief's Preserved attestation against System/].

### Function and regression passed
<!-- Read retrofit-test-report.md. Confirm the verdict and review carried-forward notes. -->
- **RA4** — [clear / concern / blocker]. Fix cases: [retrofit-test-report verdict is pass; RT# fix cases green. Soft failures / Notes for Acceptance reviewed: disposition].
- **RA5** — [clear / concern / blocker]. Regression clean: [the T# regression net passed; any intended-change is named in Regression Scope and consciously accepted — no silent break enters production].

### Original goal preserved
<!--
Field-service specific. A retrofit must not drift the system away from what
it was originally built to do. Re-read processed/scope.md and confirm the
reworked system still serves the original goal.
-->
- **RA6** — [clear / concern / blocker]. Original goal still served: [does the reworked System/ still satisfy the original scope.md's Goal, not just the retrofit's?].

### Flags resolved or accepted
<!-- Walk every Notable Flag on the travel sheet. Each resolved or consciously accepted. -->
- **RA7** — [clear / concern / blocker]. Travel-sheet flags: [each flag — resolved / accepted-by-human / outstanding].

### Still deployable
<!--
The system is about to return to service. Confirm the reworked System/ still
runs or ships as-is — run/deploy steps, dependencies, config wired.
-->
- **RA8** — [clear / concern / blocker]. Readiness: [can the reworked system run/ship and return to service as-is? observed].

## Agent Recommendation
<!--
The agent's one-paragraph read of the retrofit bundle: ready to accept, the
specific concerns/blockers the human should weigh, or a recommendation to
return for retirement if no viable retrofit appears reachable. A
recommendation, explicitly NOT the verdict. The human decides.
-->
[Agent's summary. Name any [concern]/[blocker] RA-IDs and why.]

## Reject Reasons and Routing
<!--
REJECT (for rework) only. Omit on accept and on return-for-retirement. One
line per reason, each classified so routing is unambiguous:
  - build defect  -> folder returns to 02_field-service/02_retrofit
  - scope defect  -> folder returns to 02_field-service/01_scope
  - ambiguous     -> default to 02_retrofit
Field service is self-contained — a reject NEVER routes into 01_design.
-->
- **[reason]** — [build defect / scope defect] → [route target].
- **Routing decision:** [where the folder goes, and why.]

## Retirement Recommendation
<!--
RETURN-FOR-RETIREMENT only. Omit otherwise. One or two lines: why no viable
retrofit exists, and the state System/ returns to live-systems in (last-good
/ partial-reverted — the human's call). The system returns to
01_live-systems flagged retirement-recommended; the human retires it from
there. Field service never retires directly.
-->
- [Why retirement, and the state the system returns in.]

## Human Sign-Off
<!--
The gate out of the station. The human's explicit verdict, dated. No
sign-off, no verdict — the agent does not self-accept.
-->
- [YYYY-MM-DD] — **[accepted / rejected / returned-for-retirement]** by [human name or initials].

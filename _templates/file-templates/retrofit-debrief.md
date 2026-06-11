# Retrofit Debrief: [system-name]

<!--
The retrofit debrief is the rework record. 02_retrofit writes it;
retrofit-acceptance reads it. It rides in Work Instructions/active/ through
the test verify loop and finalizes at retrofit-acceptance — 02_retrofit does
not move it to processed/.

This is the field-service twin of assembly-debrief.md, with one defining
difference: the retrofit modifies System/ IN PLACE. It does not build from
scratch. So this record is as much about what was LEFT UNTOUCHED as about
what changed — surgical rework must attest to its own boundaries.

The first-pass sections (Retrofit Summary through Known Gaps) are written by
the parent session and edited only if a later revision changes what they
describe. The Revision Log is appended to by each child revision session and
never edited retroactively.

This is a rework record, not a scoping document. No rationale for WHY the
change was needed — that lives in retrofit-scope.md. Record what was
reworked, what was deliberately preserved, what was chosen mechanically,
what deviated, and what each revision changed.

Fill every first-pass section. Use "None." rather than omitting a heading.
Delete these HTML comments before saving.
-->

## Retrofit Summary
<!-- One or two sentences. What was reworked, in construction language. -->
[Summary.]

## System Type
<!-- Copy from retrofit-scope.md. -->
[type]

## Rework Items Addressed
<!--
One bullet per R# item named in retrofit-scope.md. State the ID, its rework
status, and where in System/ the change landed.
Status: reworked / reworked-with-deviation / deferred.
A deferred R# will fail its RT# case at 03_test.
-->
- **R1** — [reworked / reworked-with-deviation / deferred]. [Where in System/, terse.]
- **R2** — [reworked / reworked-with-deviation / deferred]. [Where in System/, terse.]

## Preserved (Out of Scope)
<!--
Field-service specific. Attest to the surgical boundary: name what
retrofit-scope.md's Out of Scope marked off, and confirm it was left
untouched. This is how the next station and acceptance know the rework
stayed surgical and did not sprawl into a rebuild. Use "—" only if
retrofit-scope.md genuinely listed no cuts (it should have).
-->
- [Component / behavior left untouched, per retrofit-scope Out of Scope] — confirmed unchanged.

## Rework Decisions
<!--
Mechanical choices retrofit-scope.md left open and 02_retrofit resolved
(naming, internal ordering, low-stakes implementation detail with no
external effect). One line each, with a one-line rationale.

NOT for design decisions. If a choice shapes what the system IS, or the fix
requires reconstructing a component from scratch, that is a retrofit-scope
gap — flag the travel sheet and loop back to 02_field-service/01_scope, do
not log it here. Use "None." if the scope specified everything.
-->
- [Decision] — [one-line rationale]

## Deviations from Retrofit Scope
<!--
Anything reworked differently from what retrofit-scope.md specified, with the
reason. Ideally "None." A deviation that changes what the system IS is not a
deviation — it is a scope loop-back. Deviations here are rework-level only
(e.g., a named path was adjusted, a fix landed in an adjacent file).
-->
- [Deviation] — [reason]

## Config Applied
<!--
The _config/ files actually loaded during the rework, selected by the System
Type in retrofit-scope.md (e.g., _config/build-conventions.md). Use "—" if
none exist yet.
-->
- [_config/...]

## Known Gaps
<!--
Anything left unresolved at rework exit that is not a scope gap: a mechanical
limitation, a placeholder awaiting a dependency, anything a later station
should know. Scope gaps go to the travel sheet and a scope loop-back, not
here. Use "None." if clean.
-->
- [Gap]

## Retrofit Status
<!--
Where the rework stands. One line. Updated as the loop progresses.
Values: first-pass-complete / under-revision / accepted-pending.
The parent sets this to accepted-pending when 03_test has passed and the
folder rests at 04_acceptance/.
-->
[status]

## Revision Log
<!--
Append one entry per child revision session. Never edit prior entries.
Order: oldest at top, newest at bottom. Empty on first pass.

Each entry names the report addressed (always retrofit-test-report.md), the
case IDs resolved (RT# fix cases and/or T# regression cases), the
files/components in System/ touched, a one-line fix summary, and any IDs
deferred with reason. Deferred IDs will fail again on re-test.
-->

<!-- First pass: no revisions yet. Child sessions append below. -->

### [YYYY-MM-DD] — Revision pass
- **Report addressed:** retrofit-test-report.md
- **Cases resolved:** [RT# / T# IDs]
- **Touched:** [files/components in System/ changed]
- **Fix:** [one-line summary]
- **Deferred:** [IDs deferred and why, or "None."]

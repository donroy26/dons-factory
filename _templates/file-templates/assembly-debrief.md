# Assembly Debrief: [system-name]

<!--
The assembly debrief is the build record. Assembly writes it; acceptance
reads it. It rides in Work Instructions/active/ through both verify loops
and finalizes at acceptance — it is not moved to processed/ by assembly.

The first-pass sections (Build Summary through Known Gaps) are written by
the parent session and edited only if a later revision changes what they
describe. The Revision Log is appended to by each child revision session
and never edited retroactively.

This is a build record, not a design document. No rationale for what the
system is — that lives in design-brief.md. Record what was built, what
was chosen mechanically, what deviated, and what each revision changed.

Fill every first-pass section. Use "None." rather than omitting a
heading. Delete these HTML comments before saving.
-->

## Build Summary
<!-- One or two sentences. What was built, in construction language. -->
[Summary.]

## System Type
<!-- Copy from blueprint. -->
[type]

## Components Built
<!--
One bullet per Component named in blueprint.md. Bold the name (matching
the blueprint's name exactly), then state its build status and where it
lives in System/.
Status: built / built-with-deviation / deferred.
-->
- **[Component]** — [built / built-with-deviation / deferred]. [Where in System/, terse.]

## Build Decisions
<!--
Mechanical choices the blueprint left open and assembly resolved (naming,
internal ordering, low-stakes implementation detail with no external
effect). One line each, with a one-line rationale.

NOT for design decisions. If a choice shapes what the system is, that is a
blueprint gap — flag the travel sheet and loop back to design, do not log
it here. Use "None." if the blueprint specified everything.
-->
- [Decision] — [one-line rationale]

## Deviations from Blueprint
<!--
Anything built differently from what the blueprint specified, with the
reason. Ideally "None." A deviation that changes what the system is should
not be here — it is a design loop-back. Deviations here are build-level
only (e.g., a named library was unavailable, a path was adjusted).
-->
- [Deviation] — [reason]

## Config Applied
<!--
The _config/ files actually loaded during the build, per the blueprint's
"Config to Load" section. Use "—" if none.
-->
- [_config/...]

## Known Gaps
<!--
Anything left unresolved at build exit that is not a blueprint gap: a
mechanical limitation, a placeholder awaiting a dependency, anything a
later station should know. Blueprint gaps go to the travel sheet and a
design loop-back, not here. Use "None." if clean.
-->
- [Gap]

## Build Status
<!--
Where the build stands. One line. Updated as the loop progresses.
Values: first-pass-complete / under-revision / accepted-pending.
The parent sets this to accepted-pending when both checks have passed and
the folder rests at 04_acceptance/.
-->
[status]

## Revision Log
<!--
Append one entry per child revision session. Never edit prior entries.
Order: oldest at top, newest at bottom. Empty on first pass.

Each entry names the report addressed, the check IDs resolved, the
files/components in System/ touched (so acceptance and the next revision
can see what moved), a one-line fix summary, and any IDs deferred with
reason. Deferred IDs will fail again on re-check.
-->

<!-- First pass: no revisions yet. Child sessions append below. -->

### [YYYY-MM-DD] — Revision pass
- **Report addressed:** [quality-assessment.md / test-report.md]
- **Checks resolved:** [Q# / T# IDs]
- **Touched:** [files/components in System/ changed]
- **Fix:** [one-line summary]
- **Deferred:** [IDs deferred and why, or "None."]

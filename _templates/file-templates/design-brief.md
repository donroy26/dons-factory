# Design Brief: [system-name]

<!--
The design brief is the full breakdown of the system. What it is, what it
isn't, the gritty details. Written by the agent, consulted on by the human,
pressure-tested by `03_review`, then translated into build instructions by
`04_manufacturing-kickoff`.

This document is reasoning-heavy on purpose. Build agents do not read it —
they read `blueprint.md`. The reasoning lives here so it survives.

Fill every section. If a section genuinely does not apply, write
"N/A — [one-line reason]." Do not silently omit.

Delete these HTML comments before saving the final file.
-->

## Goal (restated)
<!--
Copy the goal verbatim from scope.md. If design surfaces a need to refine
the wording, do not rewrite it here — flag it in Open Questions and let the
human decide whether to amend scope.
-->
[One sentence, copied from scope.md.]

## System Type
<!--
Copy from scope. If "other," name what type this borrows its design
emphasis from and why.
-->
[type]

## System Overview
<!--
The expanded *what*. Two to five paragraphs. A reader who has never seen
scope.md should finish this section knowing what the system is, who uses
it, what it produces, and roughly how it works. Avoid build-side detail
(no "we'll use library X"); stay at the description layer.
-->
[Prose.]

## Components / Structure
<!--
The parts the system breaks into. Emphasis depends on system type:
  - ICM workflow → stages, with layer (L0–L4) per file/folder
  - app → modules, services, packages, or UI surfaces
  - content piece → sections, segments, beats
  - research kit → workstreams, source pools, deliverables
  - script bundle → individual scripts and their roles

One bullet or short paragraph per component. Name it, say what it does,
say what it doesn't. Do not specify implementation — name the thing and
its responsibility.
-->
- **[Component name]** — [what it does, what it doesn't]
- **[Component name]** — [...]

## Behavior
<!--
How the system acts, end-to-end. The narrative of a typical run, user
journey, reader's path, or research arc — depending on type. Numbered
steps or short prose. Reference components by name. Include the unhappy
paths if they shape the design.
-->
[Numbered or prose.]

## Inputs and Outputs
<!--
Every interface the system has with the outside world.

Inputs: what feeds in, in what shape, from where.
Outputs: what comes out, in what shape, to where.

For ICM workflows, this is the docs each stage consumes/produces.
For apps, request/response shapes or user actions/screens.
For content, the source material and the published artifact.
For research, the questions in and the findings out.
For scripts, CLI signatures, file inputs, file outputs.
-->
**Inputs:**
- [name] — [shape, source]

**Outputs:**
- [name] — [shape, destination]

## Dependencies
<!--
What this system relies on. What relies on this system. External
libraries, services, APIs, other systems in the factory, human inputs
that must arrive on time. Be specific. "An LLM" is not a dependency;
"Claude API with prompt caching" is.

Use "—" if genuinely none.
-->
- [Dependency, one line each]

## Explicit Non-Goals
<!--
Design-level cuts, sharper than scope's out-of-scope. Scope ruled out
broad categories; this rules out specific components, behaviors, or
features a reasonable builder might assume should be in. At least one
entry. If you have none, you have not thought hard enough.

Bad:  "We won't gold-plate the UI."
Good: "No multi-user support — single-user only, no auth layer, no
       per-user state."
-->
- [Non-goal, specific]
- [Non-goal, specific]

## Decisions Made
<!--
Every design decision the agent made on the human's behalf. One line per
decision, plus a one-line rationale. The review station will pressure-test
these; weak rationale will come back as a finding.

Format:
- **[Decision]** — [Rationale]

Examples:
- **Single flat config file rather than per-stage configs** — Stages are few; per-stage adds folder overhead without benefit at this scale.
- **No retry logic in scripts** — Inputs are local files; failures are deterministic and re-runnable manually.
-->
- **[Decision]** — [Rationale]

## Open Questions
<!--
Things the agent could not resolve and is flagging for `03_review` or the
human. Phrase as questions. Do not bury decisions here — if it's a
decision, make it and log it in Decisions Made. Open Questions are
genuinely unresolved.

Use "—" if genuinely none. (Rare on a first pass.)
-->
- [Question, one line]

## Risks and Assumptions
<!--
Risks: things that could break the build or the system after deployment.
Assumptions: things you treated as true while designing — if any prove
false, the brief changes.

These feed the travel sheet's Notable Flags. Be honest about confidence.
-->
**Risks:**
- [Risk, one line]

**Assumptions:**
- [Assumption, one line]

## Revision Log
<!--
Empty on first pass. Populated only when the system loops back from
`03_review` with a `design-review.md` in `active/`. One entry per loop-back.

Append; never edit prior entries. Mirrors the travel sheet's discipline.

Example shape:

### [YYYY-MM-DD] — Revision pass #1
- **Findings addressed:** [list of items from design-review.md]
- **Changes made:** [what sections changed, in one or two lines]
- **Findings deferred:** [any findings not addressed, with reason — should be rare]
-->

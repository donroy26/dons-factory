# Blueprint: [system-name]

<!--
The blueprint is build instructions. Terse, imperative, no reasoning.
Assembly reads only this doc plus named _config/ files. If a sentence
answers "why," delete it — that belongs in design-brief.md, not here.

Branch emphasis by system type:
  - ICM workflow → file/folder layout, layer annotations, _config wiring
  - app → modules, runtime, external interfaces
  - content piece → sections, voice config, format constraints
  - research kit → workstreams, deliverable shape
  - script bundle → scripts, signatures, orchestration

Fill every section. If a section genuinely does not apply, write
"N/A — [one-line reason]." Delete these HTML comments before saving.
-->

## Build Target
<!--
One sentence. Construction language, not outcome language. What gets
built, not what it achieves.
Bad:  "A workflow that helps users write LinkedIn posts."
Good: "A four-stage ICM workflow under Drafts/linkedin-posts/."
-->
[One sentence.]

## System Type
<!-- Copy from scope/brief. -->
[type]

## Components
<!--
Named parts to build. One per bullet. Bold the name, follow with a terse
"what it is" — no rationale. Reference these names from Build Sequence,
Interfaces, qa-brief, and test-plan.

Bad:  - **Logger** — We chose JSON because debugging will be easier.
Good: - **Logger** — Structured JSON logger. stdout only. No file output.
-->
- **[Component]** — [what it is, terse]

## Build Sequence
<!--
Numbered steps. Imperatives. The order assembly should execute.
Reference components by name. No "why" — just what to do.
-->
1. [Step]
2. [Step]

## File / Folder Structure
<!--
The literal layout to produce inside System/. Tree form. Names only.

For non-file systems (content piece, research kit), name the deliverable
artifacts and their shape instead of a tree.
-->
```
System/
  [...]
```

## Interfaces
<!--
Inputs and outputs at the system boundary. Shape, source, destination.
Cross-reference component names from the Components section.
-->
**Inputs:**
- [name] — [shape, source, consumed by Component]

**Outputs:**
- [name] — [shape, destination, produced by Component]

## Dependencies
<!--
External libraries, services, APIs, other systems. Specific names and
versions where they matter. Use "—" if none.
-->
- [Dependency]

## Config to Load
<!--
The _config/ files assembly should read at build time. Name each one.
If a file does not exist yet, omit it — do not list anticipated files
here. Anticipation belongs in station contracts, not in build paperwork.
-->
- [_config/...]

## Constraints
<!--
Hard rules the build must respect. Imperatives — "Do not...", "Must...",
"Only...". Lifted from design-brief's Non-Goals and any constraint flags.
-->
- [Constraint]

## Out of Scope
<!--
What this build deliberately does not include. Terse. Lifted from scope's
out-of-scope and design-brief's Non-Goals. Assembly stops at these lines.
-->
- [Cut]

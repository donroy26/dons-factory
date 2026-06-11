# Travel Sheet: [System Name]

<!--
The travel sheet is the spine of a system. One per system, copied once at
creation, never replaced. Every station appends a Station Log entry on exit.
The header and Notable Flags sections are updated in place. Do not delete
prior entries — this is the system's permanent history.
-->

## Identity
- **Name:** [system-name]
- **Born:** [YYYY-MM-DD]
- **Type:** [e.g., ICM workflow / app / content piece / research kit]
- **One-line summary:** [What this system is, in one sentence. Copy from scope.md once written.]

## Current Status
- **Current station:** [e.g., `02_factory-floor/01_assembly`]
- **Last updated:** [YYYY-MM-DD]
- **State:** [in progress / awaiting human review / blocked / looped back / deployed / retired]
- **Next action:** [What needs to happen next, in one sentence.]

## Notable Flags
<!--
Running list of things future stations should know about. Risks surfaced in
design, decisions deferred, assumptions that need validation, scope changes
mid-build, anything that would surprise someone picking this system up cold.
Prepend new flags. Keep each one to one or two lines.
-->
- [YYYY-MM-DD] [flag, in one or two lines]

## Station Log
<!--
Append one entry per station on exit. Never edit prior entries. If a station
loops back, the next entry will be the destination station with a note on
why. Order: oldest at top, newest at bottom — the log reads like a timeline.
-->

### [YYYY-MM-DD] — `01_design/01_scope`
- **Produced:** scope.md
- **Consumed:** [list of inputs read, e.g., References/*, user intent]
- **Result:** [passed / looped back / blocked]
- **Notes:** [Anything the next station should know. Decisions made, ambiguities flagged, human input received. One short paragraph max.]

### [YYYY-MM-DD] — `[next station]`
- **Produced:** [output docs]
- **Consumed:** [inputs read]
- **Result:** [passed / looped back to <station> / blocked]
- **Notes:** [...]

<!-- Append further entries below as the system moves through stations. -->

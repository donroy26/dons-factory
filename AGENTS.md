# Don's Factory

## What This Is
A manufacturing-style workspace for building "systems." A system is any artifact, workflow, or collection of files that fits in a folder — an ICM workflow, an app, a content piece, a research kit, a script bundle. Anything you can deliver.

The factory takes a system from idea to deployment through a fixed sequence of stations. Every station produces a defined document, every step is logged on a travel sheet, and every handoff is explicit. Inspired by lean manufacturing: the structure is the framework; the specifics live in the station contracts, the templates, and the configs.

## Current State
- Active framework. Build new systems by creating a folder under `01_design/01_scope/` and walking it through the stations.
- The factory itself is configurable. Edit `_config/` to change quality bars or build conventions. Edit `_templates/` to change document shapes. Edit station `CONTEXT.MD` files to change what a station does.

## Structure
```
Don's Factory/
  CLAUDE.md                          # Pointer. Says "see AGENTS.md."
  AGENTS.md                          # You are here. Operating doctrine.
  CONTEXT.md                         # Stage map. How stations connect.

  01_design/                         # Phase 1: define the build.
    CONTEXT.MD                       # Phase contract.
    01_scope/                        # Station: write scope.md.
    02_design/                       # Station: write design-brief.md.
    03_review/                       # Station: write design-review.md.
    04_manufacturing-kickoff/        # Station: write blueprint.md, qa-brief.md, test-plan.md.

  02_factory-floor/                  # Phase 2: build, check, test, accept.
    CONTEXT.MD                       # Phase contract.
    01_assembly/                     # Station: build the system. Write assembly-debrief.md.
    02_quality-assurance/            # Station: run qa-brief.md. Write quality-assessment.md.
    03_test-stand/                   # Station: run test-plan.md. Write test-report.md.
    04_acceptance/                   # Station: human review. Write acceptance-checklist.md.

  03_deployment/                     # Phase 3: live, service, retire.
    CONTEXT.MD                       # Phase contract.
    01_live-systems/                 # Station: deployed systems running in production.
    02_field-service/                # Station with sub-stations: rework deployed systems.
      CONTEXT.MD                     # Sub-phase contract.
      01_scope/                      # Sub-station: retrofit-scope.md.
      02_retrofit/                   # Sub-station: retrofit-debrief.md.
      03_test/                       # Sub-station: retrofit-test-report.md.
      04_acceptance/                 # Sub-station: retrofit-acceptance-checklist.md.
    03_retired-systems/              # Station: archived systems.

  _config/                           # L3 reference. Quality standards, build rules, voice guides, etc.
  _templates/                        # L3 reference. Master document templates the factory produces.
    file-templates/                  # The 15 document templates referenced by station contracts.
```

Every folder at the lowest level with a leading number is a **station**. A system lives in exactly one station at a time. Moving to the next station is a literal folder move.

## The System Folder
Every system carries the same internal shape, no matter which station it sits in:

```
system-name/
  travel-sheet.md            # Running log. One per system. Persists across all stations.
  References/                # Inspiration, source docs, prior art. Human-curated.
  Work Instructions/         # The documents the factory produces and consumes.
    active/                  # Documents this station still needs to read.
    processed/               # Documents this station has already used.
  System/                    # The actual output of the build. The thing being made.
```

A new system is born in `01_design/01_scope/system-name/` with this shape. It stays there until `scope.md` is finished. Then it moves to `01_design/02_design/system-name/`. And so on. Same shape at every station; what changes is which Work Instructions live inside and which folder contains the system.

## How to Use

### Starting a new system
1. Create the system folder under `01_design/01_scope/` with the structure above.
2. Drop initial reference material into `References/`.
3. Open `01_design/01_scope/CONTEXT.MD` (the station contract). Follow it. Produce `scope.md`.
4. Update `travel-sheet.md`. Move the folder to `01_design/02_design/`.

### Continuing an in-flight system
1. Find the system. Its current station is its current parent folder.
2. Read AGENTS.md and CONTEXT.md (orientation). Read the station's `CONTEXT.MD` (the contract).
3. Read the system's `travel-sheet.md` for history and outstanding notes.
4. Read only the inputs the station contract names: relevant `Work Instructions/active/` docs, relevant `_config/` files, relevant `_templates/` files.
5. Produce the station's outputs. Move consumed docs from `Work Instructions/active/` to `Work Instructions/processed/`.
6. Update `travel-sheet.md` with a station entry.
7. Move the system folder to the next station.

### Fresh session per station
Every station starts with fresh context — never assume context from a prior station. Fresh context is achieved one of two ways:

- **Sub-agent spawn.** A producer station spawns a check station as a sub-agent with bounded context loading. The sub-agent loads root files (`CLAUDE.md`, `AGENTS.md`, `CONTEXT.md`), the phase contract, its own station contract, and the system folder. Sibling station contracts are not loaded.
- **Human-triggered fresh session.** The human starts a new agent session pointed at the system. The session loads root files, the phase contract, the contract at the folder's current location, and the travel sheet.

The station contract is self-sufficient under either mode. The travel sheet and the Work Instructions are the only memory that crosses station boundaries.

### Human in the loop
The design phase opens with human collaboration (`01_scope` interview, `02_design` walkthrough). Once the brief is signed off, `02_design` runs its verify loop with `03_review` autonomously until pass. Factory floor runs the same pattern: `01_assembly` spawns `02_quality-assurance` and `03_test-stand` as sub-agents and manages retries. Acceptance is a hard human checkpoint before deployment. Field service reopens human collaboration during scope and acceptance.

### Handoff modes
The factory uses two handoff modes. Which applies depends on the station boundary, not the station.

**Spawn handoff (producer → check station).**
- Applies to: `02_design ↔ 03_review`, `01_assembly ↔ 02_quality-assurance`, `01_assembly ↔ 03_test-stand`.
- The producer station, after writing its outputs and moving the folder to the check station's directory, spawns the check station as a sub-agent. The producer waits for the sub-agent to exit.
- The sub-agent communicates its verdict by the folder's location after exit: forward (pass) or back to the producer (loop-back).
- On loop-back, the producer spawns a child producer session to address findings, waits for it to exit (the child moves the folder forward to the check station again), then spawns the check station once more. The producer manages this loop until pass.
- On pass, the producer's job is done. If the next station is human-managed, the producer ends and the human triggers it. If the next station is another producer, see that station's contract.
- The parent producer is the one that wrote the original output. Child producer sessions spawned during loop-back do not manage their own loop — they revise and exit.

**Human handoff (station → human checkpoint, or system pickup).**
- Applies to: starting `01_scope` (system birth), starting `02_design` (the human triggers the first session after scope sign-off), `04_acceptance`, `02_field-service/01_scope`, `02_field-service/04_acceptance`, and any pause point.
- The producing station finishes, leaves the folder in the correct location, and ends. The human triggers the next session.

In both modes:
1. **Gate check.** The exiting agent verifies the station's Done Looks Like criteria are met. If any fail, it loops back or marks the system blocked on the travel sheet instead of advancing.
2. **Paperwork before move.** Travel sheet gets its Station Log entry, Current Status updated, any flags prepended. Inputs the station consumed are in `Work Instructions/processed/` (except where the station contract specifies otherwise, e.g., loop-back keeping a work-in-progress doc in `active/`). Documents this station produced sit in `Work Instructions/active/` for the next station to consume.
3. **Move the folder.** Agent relocates the system folder to the next station's directory.
4. **Next session.** Either spawned as a sub-agent (spawn handoff) or triggered by the human (human handoff). The new session reads root files, the phase contract, the contract at the folder's current location, and the travel sheet — and picks up where the prior station left off.

## Key Decisions

- **Manufacturing analogy is load-bearing, not decorative.** Stations, travel sheets, blueprints, QA, test stand, acceptance, field service — these map to real factory roles. The vocabulary forces clean handoffs because in a real factory, the next station does not know what happened in the previous one except through paperwork. The factory enforces that discipline.

- **Every numbered folder is a station, including sub-stations.** A system inside `01_design/` actually sits inside `01_design/01_scope/` or one of its siblings, never directly in `01_design/`. This makes the system's current state unambiguous from its path alone.

- **The system folder moves; the station folder is permanent.** Stations are the factory's infrastructure. Systems are products that travel through them. Never the reverse.

- **AGENTS.md is model-agnostic on purpose.** Any agent runtime — Claude, another LLM, or a future tool — should be able to pick this up as the entry point. CLAUDE.md is a one-line redirect so Claude finds it; if a different runtime expects a different file, add another one-line redirect at the root.

- **`_config/` is separate from `_templates/`.** Templates are document shapes (scope.md skeleton, blueprint.md skeleton). Config is doctrine (what "good" looks like for quality, what a build should never do, voice rules). They change at different rates and for different reasons. A station contract references both, but never confuses them.

- **The travel sheet is the spine.** It is the only document that persists across every station of a system's life. If a station did not update the travel sheet, the station did not complete. This is non-negotiable because it is the only way the factory keeps a paper trail without dragging full history into every session.

- **Work Instructions split into active and processed.** The split is a context-hygiene mechanism. A station opens what is in `active/` and ignores `processed/`. After consuming a doc, it moves it. The next station sees a clean workbench.

- **No "system intake" stage.** A system is born when its scope is being written. Scope is the birthplace. If you cannot write a scope, you do not have a system yet — you have an idea, which lives outside the factory.

## Layer Annotations
- `CLAUDE.md`: L0 redirect (one line).
- `AGENTS.md`: L0 (always loaded, orientation, model-agnostic).
- `CONTEXT.md` (root): L1 (loaded on entry, workflow routing).
- Phase `CONTEXT.MD` files (`01_design/CONTEXT.MD`, etc.): L1 (phase orientation).
- Station `CONTEXT.MD` files: L2 (station contract, loaded per task).
- `_config/` files: L3 (reference, loaded selectively).
- `_templates/` files: L3 (reference, loaded selectively).
- System folder contents (`travel-sheet.md`, `Work Instructions/`, `References/`, `System/`): L4 (working artifacts).

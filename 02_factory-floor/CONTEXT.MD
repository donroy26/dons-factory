# Phase 2: Factory Floor

## What This Phase Is
Where the system gets built. Design defined the system and wrote the build paperwork; the floor executes it. Assembly constructs the system from the blueprint, two check stations verify it from two different angles — does it match spec, does it work — and acceptance puts it in front of the human for the one judgment the checks cannot make: *should this ship?* The floor takes a build-ready package in and hands a deployable, human-accepted system out. It builds only from paperwork; if a builder has to reach back into design to understand what to make, the design phase failed.

## Stations
| Station | Archetype | Purpose | Output |
|---|---|---|---|
| `01_assembly` | Producer (pipeline-owner) | Build the system from the blueprint. Owns the QA→test verify pipeline. | `System/`, `assembly-debrief.md` |
| `02_quality-assurance` | Check | Spec-match: does the build match what was specified? | `quality-assessment.md` |
| `03_test-stand` | Check | Function: does the system actually do what it should? | `test-report.md` |
| `04_acceptance` | Human checkpoint | Holistic human review. Accept to deploy, or reject upstream. | `acceptance-checklist.md` |

## How They Connect

### The forward path
- **`01_design/04_manufacturing-kickoff` → `01_assembly`**: Cross-phase entry. Assembly reads `blueprint.md` (and the `_config/` files it names) only. The human triggers assembly's first session.
- **`01_assembly` → `02_quality-assurance`**: Build produces the system and a debrief; QA reads `qa-brief.md` plus the system. Every forward move from assembly — first build or any revision — re-enters at QA.
- **`02_quality-assurance` → `03_test-stand`**: QA confirms the build matches spec; test-stand then confirms it works. Different jobs — QA never tests function, test-stand never matches spec.
- **`03_test-stand` → `04_acceptance`**: On a test pass, the verify pipeline ends and the system goes to the human checkpoint.
- **`04_acceptance` → `03_deployment/01_live-systems`**: On accept, the build bundle finalizes and the system deploys.

### The verify pipeline
- **`02_quality-assurance` → `01_assembly` (loop-back)** and **`03_test-stand` → `01_assembly` (loop-back)**: A failed required check sends the system back to assembly with ID-tagged findings (Q# from QA, T# from test-stand).
- The pipeline is owned by `01_assembly` (the producer). The parent assembly session (orchestrator) dispatches the build, then dispatches QA as a bounded worker; on QA pass it dispatches test-stand; on either loop-back it dispatches a child assembly revision, which moves the folder back to QA for a **full re-run (QA then test) on every revision**. The loop runs until both checks pass. The check workers are stateless and track no loop count. Executor routing and dispatch mechanics live in `_config/build-conventions.md`.

### Where loops point
- Both checks loop back only to `01_assembly`, never to each other. A failed check assumes the *build* is wrong, not the spec — the assembly child revises and the pipeline re-enters at QA.
- If assembly finds the *blueprint itself* is insufficient (a component undefined, a constraint contradictory), it does not guess: it flags the travel sheet and escalates back to `01_design/02_design`. This is the floor's one upstream door, taken only on a genuine spec gap.
- At `04_acceptance`, a reject is classified: a **build defect** returns to `01_assembly` (full re-run); a **design defect** returns to `01_design/02_design` with a travel-sheet flag. Acceptance never silently re-scopes.

## Key Decisions
- **The blueprint is the interface.** Assembly reads only `blueprint.md` and the config it names. The check stations read only their own brief (`qa-brief.md`, `test-plan.md`) plus the system. None of them open `design-brief.md`. This is what makes the floor's handoffs clean — each station knows only its paperwork and the artifact.
- **The build bundle finalizes at acceptance — nowhere earlier.** Unlike the design phase (which finalizes the brief at review), every floor document stays in `Work Instructions/active/` through both verify loops and moves to `processed/` only when the human accepts. The check stations never finalize their briefs; a revision re-reads them every pass.
- **Two checks, full re-run every revision.** QA (spec-match) and test-stand (function) are distinct jobs and run as one pipeline. Because every revision re-enters at QA, the pipeline catches regressions a fix in one place introduces elsewhere.
- **Bounded context for the dispatched checks; acceptance is the holistic exception.** QA and test-stand each load root files, this phase contract, their own contract, and the system folder — no sibling contracts. `04_acceptance` is the deliberate exception: it reads the **whole** bundle plus `System/`, because the human is entitled to the full picture at the last gate.
- **Acceptance is a hard human checkpoint, not a rubric.** The check stations' verdicts are mechanical; acceptance is not. The agent pre-walks the bundle and recommends, but the human renders accept or reject. The agent never self-accepts. A bundle that passed every check can still be rejected on the human's judgment.

## Layer Annotation
- This contract: **L1** (phase orientation; loaded on entry into any floor station, including the dispatched `02_quality-assurance` and `03_test-stand` workers, alongside root files).
- Station contracts (`01_assembly`, `02_quality-assurance`, `03_test-stand`, `04_acceptance` `CONTEXT.MD`): L2.
- The build and check templates and any `_config/` files the stations name (`build-conventions.md`, `quality-standards.md`, `test-discipline.md`, `deployment-readiness.md`): L3.
- System folder contents (`travel-sheet.md`, `Work Instructions/`, `References/`, `System/`): L4.

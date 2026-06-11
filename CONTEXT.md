# Workflow: Don's Factory

## Overview
Three-phase pipeline with thirteen stations: Design → Factory Floor → Deployment. A system enters at `01_design/01_scope/`, moves through each station as a literal folder move, and ends in `03_deployment/01_live-systems/` (active) or `03_deployment/03_retired-systems/` (archived). Field service is a loop off live systems for rework.

Each station has a contract (its `CONTEXT.MD`), a defined input, a defined output, and a travel-sheet entry on exit. Stations are fresh sessions. The travel sheet is the spine.

## Stage Map

### Phase 1: Design — define the build
| Station | Purpose | Inputs | Outputs |
|---|---|---|---|
| `01_design/01_scope` | Define the goal in one statement. What success looks like. | User intent, `References/` | `scope.md` |
| `01_design/02_design` | Full breakdown of intent. What it is, what it isn't, gritty details. | `scope.md`, `References/`, relevant `_config/` | `design-brief.md` |
| `01_design/03_review` | Sanity-check the design-brief. Is anything missing for build? | `design-brief.md`, `scope.md`, relevant `_config/` | `design-review.md` |
| `01_design/04_manufacturing-kickoff` | Condense design-brief into build-only instructions. Strip reasoning, keep instructions. Produce QA and test plans alongside. | `design-brief.md`, `design-review.md` | `blueprint.md`, `qa-brief.md`, `test-plan.md` |

### Phase 2: Factory Floor — build, check, test, accept
| Station | Purpose | Inputs | Outputs |
|---|---|---|---|
| `02_factory-floor/01_assembly` | Build the system. All design work is done; this station executes. | `blueprint.md`, relevant `_config/` | The system itself (in `System/`), `assembly-debrief.md` |
| `02_factory-floor/02_quality-assurance` | Verify the build against the QA brief. Secondary safety net using `_config/` quality standards. | `qa-brief.md`, the system, relevant `_config/` | `quality-assessment.md` |
| `02_factory-floor/03_test-stand` | Verify function against the test plan. | `test-plan.md`, the system | `test-report.md` |
| `02_factory-floor/04_acceptance` | Human review before deployment. | All prior docs, the system | `acceptance-checklist.md` |

### Phase 3: Deployment — live, service, retire
| Station | Purpose | Inputs | Outputs |
|---|---|---|---|
| `03_deployment/01_live-systems` | Hold deployed, running systems. | Accepted system | — (system lives here) |
| `03_deployment/02_field-service/01_scope` | Define the rework needed on a live system. | Live system, problem report | `retrofit-scope.md` |
| `03_deployment/02_field-service/02_retrofit` | Execute the rework. | `retrofit-scope.md`, the system | Updated system, `retrofit-debrief.md` |
| `03_deployment/02_field-service/03_test` | Verify the retrofit. | Updated system, original `test-plan.md`, `retrofit-scope.md` | `retrofit-test-report.md` |
| `03_deployment/02_field-service/04_acceptance` | Human review of the retrofit. | All retrofit docs, updated system | `retrofit-acceptance-checklist.md` |
| `03_deployment/03_retired-systems` | Archive systems no longer in use. | End-of-life system | — (system lives here) |

## How Stations Connect

### The forward path
- **`01_scope` → `02_design`**: Scope sets the goal. Design expands it into a full brief. If `02_design` cannot proceed without re-asking what the goal is, scope was incomplete.
- **`02_design` → `03_review`**: Design produces the brief. Review pressure-tests it. Review is not editing the brief; it is checking it for build-readiness.
- **`03_review` → `02_design` (loop)**: If review finds gaps, the system returns to design with specific notes in `design-review.md`. Not vague feedback — concrete missing pieces.
- **`03_review` → `04_manufacturing-kickoff`**: When review passes, kickoff converts the design-brief into the build-side documents. This is a translation step: full reasoning becomes terse instructions. Reasoning stays in design-brief for history; build agents read blueprint only.
- **`04_kickoff` → `01_assembly`**: Cross-phase handoff. Assembly works exclusively from `blueprint.md`. If assembly has to read `design-brief.md` to figure out what to do, kickoff did not do its job.
- **`01_assembly` → `02_quality-assurance`**: Build produces the system and a debrief. QA reads the QA brief written at kickoff plus relevant config standards.
- **`02_quality-assurance` → `01_assembly` (loop)**: If QA fails, system returns to assembly with the failures noted in `quality-assessment.md`.
- **`02_quality-assurance` → `03_test-stand`**: QA verifies the build matches spec. Test verifies it does what it is supposed to do. Different jobs.
- **`03_test-stand` → `01_assembly` (loop)**: If function fails, system returns to assembly.
- **`03_test-stand` → `04_acceptance`**: Human checkpoint. Acceptance is the gate to deployment.
- **`04_acceptance` → `01_live-systems`**: System is deployed and now lives in production.

### The field service loop
- **`01_live-systems` → `02_field-service/01_scope`**: A live system needs rework. Field service scopes the change.
- **Inside field service**: Same shape as the main flow but compressed — scope, build (retrofit), test, accept.
- **`02_field-service/04_acceptance` → `01_live-systems`**: Retrofit accepted; system returns to live.

### End of life
- **`01_live-systems` → `03_retired-systems`**: System is decommissioned. Folder moves to archive.

### Where loops point back to
Loop-back targets are deliberate. A failed QA returns to assembly, not to design — the assumption is the build is wrong, not the spec. If the spec is wrong, that is a bigger problem and gets flagged on the travel sheet for a phase-1 reopen. Avoid silent re-scoping mid-build.

### Who manages the loop
Verify loops between a producer and a check station are owned by the producer. The producer spawns the check station as a sub-agent (see AGENTS.md "Handoff modes") and watches for its exit. On loop-back, the producer spawns a child producer session to address the findings, then spawns the check station again. The loop runs until pass. The producer's parent session exits only when the check station passes the system forward. The check station is stateless across iterations — it neither tracks nor knows the loop count.

Applies to: `02_design ↔ 03_review`, `01_assembly ↔ 02_quality-assurance`, `01_assembly ↔ 03_test-stand`. Acceptance is not a verify loop — it is a hard human checkpoint.

## Reference Material

### In `_config/` (L3 — doctrine, stable across systems)
Holds the factory's standing rules. A station contract names which `_config/` files it loads. Examples of what belongs here:
- Quality standards (loaded by `02_quality-assurance`)
- Build conventions (loaded by `01_assembly` and `02_field-service/02_retrofit`)
- Test discipline / what counts as a pass (loaded by `03_test-stand`)
- Voice, tone, format rules if the systems being built are content artifacts
- Domain references the design phase should consult

Add files as the factory's specialty sharpens. Reference them explicitly from the station contracts that need them.

### In `_templates/file-templates/` (L3 — document shapes, stable across systems)
The master shape of every document the factory produces. Stations copy from these into the system's `Work Instructions/active/` and fill them in. Templates:
- `scope.md`, `design-brief.md`, `design-review.md`
- `blueprint.md`, `qa-brief.md`, `test-plan.md`
- `assembly-debrief.md`, `quality-assessment.md`, `test-report.md`, `acceptance-checklist.md`
- `retrofit-scope.md`, `retrofit-debrief.md`, `retrofit-test-report.md`, `retrofit-acceptance-checklist.md`
- `travel-sheet.md` (copied once at system creation, never replaced)

## When to Add Stations
Add a station when a step keeps happening informally and would benefit from a contract. Likely candidates:
- **`01_design/00_intake`** before scope: If ideas need triage before becoming systems. Currently absent on purpose — scope is the birthplace.
- **`02_factory-floor/02a_internal-review`** between QA and test: If you want a peer-review pass before functional test.
- **`03_deployment/01a_pilot`** between acceptance and live: If systems need a staged rollout before full deployment.
- **`03_deployment/04_lessons-learned`** after retirement: If you want a forced reflection step to capture institutional knowledge before archiving.

Do not add stations preemptively. Add them when the workflow demands it and the new station has a contract you can write.

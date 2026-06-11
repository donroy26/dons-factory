# Phase 1: Design

## What This Phase Is
The front of the factory. Design takes a human's idea and turns it into a build-ready package: a one-statement goal, a full design brief, a passed review, and the three terse build documents the factory floor runs on. Nothing is constructed here — design defines *what* the system is and *how* it will be verified, then hands the floor instructions clean enough to build from without ever re-reading the reasoning. A system is **born** in this phase (scope is the birthplace) and leaves it only when it can be built from paperwork alone.

## Stations
| Station | Archetype | Purpose | Output |
|---|---|---|---|
| `01_scope` | Human-handoff (birth) | Turn an idea into a one-statement goal with a thin frame. | `scope.md` |
| `02_design` | Producer (loop-owner) | Expand scope into a full design brief. Owns the review verify loop. | `design-brief.md` |
| `03_review` | Check | Pressure-test the brief for build-readiness. Mechanical rubric verdict. | `design-review.md` |
| `04_manufacturing-kickoff` | Human-handoff (translation) | Condense the brief into terse, build-only documents for the floor. | `blueprint.md`, `qa-brief.md`, `test-plan.md` |

## How They Connect

### The forward path
- **`01_scope` → `02_design`**: Scope sets the goal and the human signs off. The human then triggers `02_design` (human handoff). If `02_design` cannot proceed without re-asking what the goal is, scope was incomplete and loops back before drafting.
- **`02_design` → `03_review`**: Design produces the brief; review pressure-tests it. Review checks build-readiness — it does not edit the brief.
- **`03_review` → `04_manufacturing-kickoff`**: On a `pass` verdict, review finalizes the brief and kickoff translates it into the floor's three build documents.
- **`04_manufacturing-kickoff` → `02_factory-floor/01_assembly`**: Cross-phase handoff. Kickoff writes `blueprint.md`, `qa-brief.md`, and `test-plan.md`, then ends; the human triggers assembly's first session. The blueprint is the interface — if assembly must open `design-brief.md`, kickoff failed.

### The verify loop
- **`03_review` → `02_design` (loop-back)**: One or more blocker findings. The brief returns to `02_design` with concrete, addressable findings.
- The loop is owned by `02_design` (the producer). The parent design session spawns `03_review` as a bounded sub-agent, reads the verdict from the folder's post-exit location, and on a loop-back spawns a child design session to address findings, then re-spawns review. The loop runs until pass. `03_review` is stateless across iterations and tracks no loop count.

### Where loops point
- Review loops back only to `02_design`, never re-scoping silently. If a finding reveals that scope itself is wrong, that is escalated as a travel-sheet flag, not quietly fixed mid-design.

## Key Decisions
- **Scope is the birthplace.** A system does not exist until its scope is being written. There is no intake stage upstream — an idea that cannot be scoped is not yet a system.
- **Human collaboration opens, then the loop runs autonomously.** The human is in the room for the `01_scope` interview and the `02_design` walkthrough, and signs off the initial brief. After that one sign-off, the `02_design ↔ 03_review` loop runs without the human until the brief passes. The next human touchpoint is `04_manufacturing-kickoff`, which the human triggers.
- **The design-brief finalizes at review, not at the end of the phase.** This is a deliberate contrast with the floor, which defers all finalization to acceptance. `03_review` moves `design-brief.md` to `processed/` on pass; kickoff reads it from there. The brief is done being revised once it passes review.
- **Kickoff is a translation boundary.** Reasoning (the *why*) stays behind in `design-brief.md`; the three build documents carry only the *what* and *how*. A downstream agent never reads the brief — it reads the blueprint, the QA brief, or the test plan. Translation failures surface later as floor loop-backs, not here (kickoff has no check station).
- **Bounded context for the spawned check.** `03_review` loads root files, this phase contract, its own contract, and the system folder — never the sibling station contracts. The rubric is its interface.

## Layer Annotation
- This contract: **L1** (phase orientation; loaded on entry into any design station, including the spawned `03_review` sub-agent, alongside root files).
- Station contracts (`01_scope`, `02_design`, `03_review`, `04_manufacturing-kickoff` `CONTEXT.MD`): L2.
- The design and build templates and any `_config/` files the stations name (`design-*.md`, `review-standards.md`, `build-conventions.md`, `quality-standards.md`, `test-discipline.md`): L3.
- System folder contents (`travel-sheet.md`, `Work Instructions/`, `References/`, `System/`): L4.

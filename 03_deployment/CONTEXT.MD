# Phase 3: Deployment

## What This Phase Is
The end of the line. Deployment is where an accepted system lives, gets serviced, and eventually retires. It is not a build phase — nothing here constructs a system from a brief. Two of its three stations are **rest stations**, a third archetype beyond the producer / check / human-handoff stations of the earlier phases: a system arrives, comes to rest, and waits. The middle station is a self-contained rework loop. A system enters deployment once, from the floor's acceptance, and from then on only rests, loops out to service and back, or retires.

## Stations
| Station | Archetype | Purpose | Output |
|---|---|---|---|
| `01_live-systems` | Rest | Hold accepted, running systems in production. The hub of the phase. | — (travel sheet only) |
| `02_field-service` | Sub-phase (loop) | Rework a live system in place: scope → retrofit → test → accept. | retrofit bundle (see its sub-phase contract) |
| `03_retired-systems` | Rest (terminal) | Archive end-of-life systems. No exit. | — (travel sheet only) |

The rest stations produce no document — the travel sheet is the only record they touch. `02_field-service` is a compressed mirror of the factory; its four sub-stations and their loop are governed by `02_field-service/CONTEXT.MD`.

## How They Connect

### Entry into deployment
- **`02_factory-floor/04_acceptance` → `01_live-systems`**: On accept, the floor finalizes the full build bundle to `processed/` and the system deploys. `01_live-systems` records the deployment on arrival (State → `deployed`) and the system goes into service.

### The service loop
- **`01_live-systems` → `02_field-service/01_scope`**: A live system needs rework. The human pulls it; the folder leaves live-systems for field service. Its absence from live-systems is the in-service signal.
- **`02_field-service/04_acceptance` → `01_live-systems`**: On retrofit accept, the system returns to service. Field service is a **loop off live-systems, not a forward path** — a serviced system goes back, it does not advance.

### End of life
- **`01_live-systems` → `03_retired-systems`**: The human decommissions a system. This is the **single retirement door** — retirement is reached only from live-systems. `03_retired-systems` is terminal: no exit, no revive. Reviving a retired system means scoping a new one at `01_design/01_scope`.

## The Three Archetypes Meet Here
The earlier phases established producer, check, and human-handoff stations. Deployment adds the **rest station**: custody without production. `01_live-systems` and `03_retired-systems` are both rest stations — the difference is that live-systems has exits (to service, to retirement) and retired-systems has none. Between them sits `02_field-service`, which reuses all three earlier archetypes in miniature (human-handoff scope and acceptance, producer retrofit, check test) on an already-live system. Every transition into and out of a rest station is a **human handoff** — the human triggers deployment confirmation, the pull for service, and the decommission.

## Key Decisions
- **Verdict-by-location holds through deployment.** A system at rest in `01_live-systems` is in service; pulled to `02_field-service` it is being worked; moved to `03_retired-systems` it is decommissioned. The folder's location is its state, the same discipline as the build phases.
- **Field service is self-contained.** Every loop-back and reject inside field service routes to a field-service station. A deployed system's problems never reopen the main `01_design` phase. (See `02_field-service/CONTEXT.MD`.)
- **One retirement door.** A system retires only from `01_live-systems`. If field service judges a system unfixable, it returns it to live flagged for retirement; the human retires it from there. This keeps the decommission decision in one place.
- **Rest stations produce nothing.** Deployment adds no document templates — `the 15 templates` are closed (the four `retrofit-*` templates serve field service; live-systems and retired-systems produce none). A rest station's only record is the travel-sheet entry it appends on arrival.
- **The travel sheet is the through-line of a system's whole life.** It is born at `01_design/01_scope`, crosses every station, accumulates a deployment entry, one decommission entry, and a Station Log entry per service cycle, and is finally sealed at retirement. It is the one artifact that spans idea to archive.

## Layer Annotation
- This contract: **L1** (phase orientation; loaded on entry into any deployment station alongside root files).
- The sub-phase contract `02_field-service/CONTEXT.MD`: L1.
- Station contracts (`01_live-systems`, `03_retired-systems`, and the four field-service stations): L2.
- The `retrofit-*` templates and any `_config/` files the stations name: L3.
- System folder contents (`travel-sheet.md`, `Work Instructions/`, `System/`): L4.

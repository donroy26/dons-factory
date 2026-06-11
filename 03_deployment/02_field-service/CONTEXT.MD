# Sub-Phase: 02_field-service

## What Field Service Is
The rework loop for deployed systems. Field service is a **compressed mirror of the whole factory**, operating on an already-live system: scope the change, rework it, test it, accept it. A system enters when it is pulled from `01_live-systems`, travels the four sub-stations, and — on acceptance — returns to `01_live-systems`. Field service is a **loop off live systems, not a forward path**: nothing advances past it; a serviced system goes back into service.

The system is **modified in place**. Field service reworks the existing `System/` surgically against a retrofit scope; it does not rebuild from scratch. If a change cannot be made surgically, the work does not belong in field service — it returns to the main line.

Field service is **self-contained**. Every loop-back and reject routes to a field-service station. Nothing here ever reopens the main `01_design` phase.

## Sub-Stations
| Sub-station | Purpose | Output |
|---|---|---|
| `01_scope` | Turn an in-service problem into a surgical retrofit scope. Human-handoff birth of the rework. | `retrofit-scope.md` (carries `R#` rework items and `RT#` test cases) |
| `02_retrofit` | Rework `System/` in place per the `R#` items. Producer; owns the single verify loop. | reworked `System/`, `retrofit-debrief.md` |
| `03_test` | Verify the rework: `RT#` fix cases plus the original `test-plan.md` `T#` cases as a regression net. The only check station. | `retrofit-test-report.md` |
| `04_acceptance` | Human checkpoint. Holistic read of the retrofit bundle; human renders the verdict. | `retrofit-acceptance-checklist.md` |

## How They Connect

### The forward path
- **`01_scope` → `02_retrofit`**: Scope defines the rework (the `R#` items) and its test cases (`RT#`). Human-triggered after the human pulls the system from live and signs off the retrofit goal.
- **`02_retrofit` → `03_test`**: Retrofit reworks `System/` in place, then spawns `03_test`. Every forward move from retrofit re-enters at `03_test` — there is no QA leg.
- **`03_test` → `04_acceptance`**: On pass, the rework is verified and the system advances to the human checkpoint.
- **`04_acceptance` → `01_live-systems`**: On accept, the retrofit bundle finalizes and the system returns to service. (Or, on return-for-retirement, it returns to live flagged for the human to decommission.)

### The single verify loop
- **`03_test` → `02_retrofit` (loop-back)**: One or more required cases fail (an `RT#` fix case or a `T#` regression). The system returns to `02_retrofit` with ID-tagged findings.
- The loop is owned by `02_retrofit` (the producer), exactly as `01_assembly` owns the floor's verify pipeline. The parent retrofit session spawns `03_test` as a sub-agent, reads the verdict from the folder's post-exit location, and on a loop-back spawns a child retrofit to revise, then re-spawns `03_test`. The loop runs until pass. `03_test` is stateless across iterations and tracks no loop count.
- There is exactly **one** check station. Field service has no QA — so there is no QA→test pipeline, only the single test-only loop. The loop-back target is always `02_retrofit`.

### Where rejects and escalations point
- **`02_retrofit` scope gap → `01_scope`**: If the retrofit scope itself is insufficient (an `R#` is impossible, a fix needs a from-scratch rebuild), retrofit flags the travel sheet and loops back to `01_scope`, never to `01_design`.
- **`04_acceptance` reject → `02_retrofit` (build defect) or `01_scope` (scope defect)**: Default to `02_retrofit` when ambiguous. A reject never escalates into the main `01_design` line.

## Entry and Exit
- **Entry:** the human pulls a live system — the folder moves from `01_live-systems/<system-name>/` to `02_field-service/01_scope/<system-name>/`. The system arrives at rest (`active/` empty, the original build bundle and any prior dated retrofit bundles in `processed/`, `System/` live, travel sheet State `deployed`). The system's absence from live-systems is the signal it is in service.
- **Exit:** on retrofit acceptance the folder returns to `01_live-systems/<system-name>/` — back in service, or flagged for retirement. Field service never advances a system forward and never sends one to `03_retired-systems` directly.

## Divergences From the Main Line (carried by every sub-station)
- **One check, not two.** No QA station; a single test-only loop; loop-back target `02_retrofit`.
- **Rework, not build.** `02_retrofit` modifies `System/` in place; the debrief attests to what was **preserved**.
- **Two case families at test.** `03_test` runs `RT#` fix cases and re-runs the original `test-plan.md` `T#` cases as a regression net, every pass. Its prior report is read from `active/` (the loop leaves it there), not `processed/`.
- **Dated finalization.** The whole retrofit bundle finalizes as one unit at `04_acceptance` into `processed/retrofit-YYYY-MM-DD/`. Nothing in the bundle touches `processed/` mid-loop.
- **Self-contained.** Loop-backs and rejects stay inside field service. The main `01_design` phase is never reopened.
- **A return, not a forward step.** Acceptance sends the system back to `01_live-systems`. Field service is a loop.

## Layer Annotation
- This contract: **L1** (sub-phase orientation; loaded by the field-service stations, including the spawned `03_test` sub-agent, alongside root files and the station's own contract).
- Station contracts (`01_scope`, `02_retrofit`, `03_test`, `04_acceptance` `CONTEXT.MD`): L2.
- The retrofit templates and any `_config/` files the stations name: L3.
- System folder contents: L4.

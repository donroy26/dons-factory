# Station: 01_live-systems

## Purpose
First station of deployment. The in-service **rest station**. An accepted system arrives here from `02_factory-floor/04_acceptance` and goes into production. This is not a producer, a check, or a human-handoff-with-output station — it is a station of a third archetype: the rest station. The system comes to rest and runs. No document is produced; the travel sheet is the only record. The station holds the system in service until one of two doors opens — it is pulled for field service, or it is decommissioned to `03_retired-systems`.

Live-systems is also where a serviced system returns. When `02_field-service/04_acceptance` accepts a retrofit, the system comes back here and resumes service. Field service is a **loop off this station**, not a forward path. Deployment is the end of the build line.

## Arrival State
A system lands here in one of two ways. Both arrive **finalized** — nothing is in flight, because the upstream acceptance station performed all finalization before the move.

**First deployment (from `02_factory-floor/04_acceptance`):**
- `Work Instructions/active/` is empty. Acceptance finalized the full build bundle.
- `Work Instructions/processed/` holds the complete original build bundle: `scope.md`, `blueprint.md`, `qa-brief.md`, `quality-assessment.md`, `test-plan.md`, `test-report.md`, `assembly-debrief.md`, `acceptance-checklist.md`.
- `System/` is the built, accepted artifact — the thing that goes live.
- `travel-sheet.md` sits at the system root. Its last Station Log entry is acceptance's "Accepted" closeout; State = `passed`; Next action = `Move to 03_deployment/01_live-systems`.

**Return from service (from `02_field-service/04_acceptance`):**
- `active/` is empty. Retrofit acceptance finalized the retrofit bundle.
- `processed/` holds the original build bundle at its root, plus one dated retrofit bundle per completed service cycle (`processed/retrofit-YYYY-MM-DD/`).
- `System/` is the retrofitted artifact.
- `travel-sheet.md`'s last entry is retrofit acceptance's "Accepted — returning to service."

## While At Rest
The station's responsibility is custody, not production. In order:

1. **Record the deployment (arrival).** Entering live-systems is a human-triggered handoff (every transition into and out of a rest station is a human handoff). Confirm `System/` actually runs or ships as the live artifact — the same readiness acceptance checked, now confirmed in place. If `_config/deployment-readiness.md` is present, it is the standing definition of ready; check the folder and load it if it exists. (This follows the flat-filename no-op convention the floor stations declare — `_config/quality-standards.md`, `_config/test-discipline.md`, `_config/deployment-readiness.md` — while the live `_config/` currently uses subfolders. That flat-vs-subfolder convention is unsettled factory-wide and belongs to a dedicated pass, not a piecemeal fix here.) Then append a Station Log entry (`Deployed` on first arrival, `Returned to service` on a retrofit return), set State = `deployed`, set Next action = `In service — awaiting field-service or retirement trigger`. This is a travel-sheet entry, not a produced document.
2. **Hold the system in service.** While at rest the station takes no further action. It does not edit `System/`, does not reopen the bundle, does not produce paperwork. The system runs.
3. **Keep the travel sheet as the live record.** It stays at the system root, never finalized. Any in-service observation worth carrying forward — a problem report that will seed a retrofit, a deprecation note, an end-of-life signal — is prepended as a Notable Flag so the field-service or retirement session reads it cold.

## Exits
Two doors, no forward path. Both are human-triggered. The folder **physically leaves** live-systems on either — a system in service is not simultaneously sitting in another station; its absence from live-systems is the signal that it is being worked or has been retired (verdict-by-location).

- **Pulled for field service → `02_field-service/01_scope`.** A live system needs rework. The human triggers a field-service session; the folder moves to `01_scope` and the field-service loop begins. The unit leaves the line, gets worked, and returns here on retrofit acceptance.
- **Decommissioned → `03_retired-systems`.** The system has reached end of life. This is the **single retirement door** — retirement happens only from live-systems, never directly from field service. If field service judges a system unfixable, it returns the system here with a travel-sheet flag, and the human retires it from here. One retirement door keeps the decommission decision in one place.

From here a system only rests, loops out to service and back, or retires. There is no station downstream of live-systems except retirement.

## Done Looks Like
"Done" for a rest station is correct custody, not a finished document.
- On arrival: deployment is recorded on the travel sheet (State = `deployed`, a Station Log entry appended), and `System/` was confirmed actually running or shipping in place.
- `active/` is empty and the full record — the original build bundle, plus any dated retrofit bundles from prior service cycles — is in `processed/`. The workbench is clean.
- The travel sheet is current and is the only record touched; no document was produced.
- On an exit: the folder has physically left to `02_field-service/01_scope` (service) or `03_retired-systems` (retirement), the move is logged in the Station Log, and the trigger was the human's.

## Common Failure Modes
- **Treating the rest station like a producer.** Live-systems writes no document. If you find yourself drafting a deployment report, stop — the travel-sheet entry is the record.
- **Servicing in place.** Reworking `System/` while the folder still sits in live-systems. A system under service is pulled to `02_field-service/01_scope`; its presence in live-systems must always mean "at rest, in service," never "being worked."
- **Retiring from the wrong door.** Moving a folder to `03_retired-systems` from anywhere but live-systems. Retirement has one door. A field-service dead end returns to live-systems first, flagged.
- **Leaving a non-empty workbench.** A system at rest with documents still in `active/`. Acceptance finalizes before the move; if `active/` is not empty on arrival, the upstream finalization was incomplete — flag it, do not paper over it.
- **Skipping the arrival confirmation.** Letting the folder land without confirming `System/` actually runs in place and without flipping State to `deployed`. Arrival is the one active moment at this station; do not skip it.

## Layer Annotation
- This contract: **L2** (station contract, loaded per task).
- Inputs: `System/`, the finalized bundle in `processed/`, and `travel-sheet.md` are L4 (system-specific). No L3 template — a rest station produces no document. `_config/deployment-readiness.md` (when it exists) is L3, loaded only to confirm in-place readiness on arrival.
- Output: none produced. `travel-sheet.md`, updated in place, is L4.

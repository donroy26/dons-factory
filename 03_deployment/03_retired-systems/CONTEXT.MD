# Station: 03_retired-systems

## Purpose
Last station of deployment, and the end of a system's life. The terminal **rest station** — the archive. A decommissioned system arrives here from `01_live-systems` and comes to permanent rest. Like `01_live-systems`, this is a rest station, not a producer, check, or human-handoff-with-output: no document is produced, and the travel sheet is the only record. Unlike `01_live-systems`, it has **no exit**. A system that reaches retirement stays retired. This is where the paper trail ends.

Retirement produces no new document — there is no retirement template, by design. A system is retired by a final travel-sheet entry and the folder move, nothing more.

## Arrival State
A system lands here from `01_live-systems` on decommission — the **single retirement door**. Retirement is never reached from field service directly; a field-service dead end returns the system to `01_live-systems` first, and the human retires it from there.

On arrival the system is fully finalized:
- `Work Instructions/active/` is empty. Every bundle finalized upstream (acceptance for the build, retrofit-acceptance for each service cycle).
- `Work Instructions/processed/` holds the complete record: the original build bundle at its root, plus one dated `retrofit-YYYY-MM-DD/` subfolder per service cycle the system ever went through. The full history is here.
- `System/` is the final state of the artifact at decommission.
- `travel-sheet.md` is at the system root. The `01_live-systems` decommission session has already appended the retirement-decision Station Log entry and set State toward `retired`. The sheet is the system's complete life record.

## While At Rest
The station's responsibility is custody of the archive — and a clean seal.

1. **Seal the record (arrival).** Entering retirement is a human-triggered handoff. Confirm the archive is complete and clean: `active/` is empty, the full record (original bundle plus every dated retrofit bundle) is in `processed/`, and the travel sheet carries the decommission entry. If anything is incomplete — `active/` not empty, a bundle missing — flag it on the travel sheet rather than papering over it; an incomplete archive is the one thing worth catching here. Then append the single final Station Log entry — `Archived — system at permanent rest` — and set State = `retired`. This is a travel-sheet entry, not a produced document.
2. **Hold the archive.** Once sealed, the station takes no further action. `System/` is not edited, the record is not reopened, nothing is produced. The system is decommissioned.
3. **The travel sheet is sealed.** It stays at the system root, the complete and now-closed life record. No further entries are appended after the archival seal — there is no exit to log.

No `_config/` loads are required to hold an archive. (A `_config/retirement-readiness.md` could one day gate *whether* a system should be retired, but that judgment is the human's at `01_live-systems`; the archive itself loads nothing. Declared here only so the muscle memory exists if such a file is ever added — flat-filename no-op convention, with the flat-vs-subfolder tension still unsettled factory-wide.)

## Exits
**None. This station is terminal.** A retired system does not move again. There is no revive door: reviving a decommissioned system means scoping a new system (or a fresh build) at `01_design/01_scope`, not pulling this folder back out. The absence of any exit is the defining property of the archive — it is where the factory's paper trail comes to rest.

## Done Looks Like
- The archive is complete: `active/` is empty and the full record — original build bundle plus every dated retrofit bundle — is in `processed/`.
- The travel sheet carries the final `Archived — system at permanent rest` Station Log entry, State = `retired`, and is sealed (no further entries).
- `System/` holds the final state of the artifact, untouched.
- No document was produced. No exit was taken. The folder rests at `03_deployment/03_retired-systems/<system-name>/` permanently.

## Common Failure Modes
- **Treating the archive like a producer.** Retired-systems writes no document. There is no retirement note, report, or post-mortem template — by design (`the 15 templates` stay a closed set). The travel sheet's final entry is the record.
- **Retiring from the wrong door.** A folder should only ever arrive here from `01_live-systems`. If a folder reaches retirement from field service or the floor, the single-retirement-door rule was broken upstream — flag it.
- **Reopening a retired system.** Editing `System/` or appending new work to a sealed system. A retired system is done. New work is a new system at `01_design/01_scope`.
- **Sealing an incomplete archive.** Marking a system retired while `active/` still holds in-flight documents or a service cycle never finalized. The arrival integrity check exists to catch exactly this — confirm the record is whole before sealing.
- **Appending after the seal.** The archival entry is the last line of the travel sheet. There is no exit, so there is no further Station Log entry.

## Layer Annotation
- This contract: **L2** (station contract, loaded per task).
- Inputs: the complete record in `processed/`, `System/`, and `travel-sheet.md` are L4 (system-specific). No L3 template — a rest station produces no document. `_config/retirement-readiness.md` (were it ever added) would be L3.
- Output: none produced. `travel-sheet.md`, sealed in place, is L4.

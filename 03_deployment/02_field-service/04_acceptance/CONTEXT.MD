# Station: 02_field-service/04_acceptance

## Purpose
Last station of field service. The hard human checkpoint before a serviced system returns to production — the twin of the floor's `04_acceptance`. The verify loop is done: `03_test` confirmed the rework does what it should and broke nothing the system already did. Acceptance asks the one question the check station cannot: *should this serviced system go back into service?* That verdict belongs to the human. The agent's job is to assist — pre-walk the full retrofit bundle, surface anything that should block, pre-fill the checklist — and then record the human's verdict. On accept, the retrofit bundle finalizes and the system returns to live. On reject, nothing finalizes and the folder routes back inside field service with the reasons.

Acceptance is field service's holistic station. Unlike the bounded `03_test` — which reads only its test cases — acceptance reads **everything**: the retrofit scope, the retrofit debrief, the retrofit test report, the travel sheet, the original `scope.md` (for the goal the system must still serve), and `System/` itself. This is the deliberate exception to bounded context, and the right one: this is the last gate before the system rejoins production.

Two things distinguish this from the floor twin. **Accept is a return, not a forward step** — field service is a loop, so an accepted retrofit sends the system back to `01_live-systems`, not onward. **Reject stays inside field service** — a build defect routes to `02_retrofit`, a scope defect to `01_scope`, never into the main `01_design` line.

## Trigger and Handoff Context
Acceptance is **human-triggered**, not spawned. There is no parent session watching. The `02_retrofit` parent session already concluded the verify loop (`03_test` pass), left the folder resting at `03_deployment/02_field-service/04_acceptance/<system-name>/`, did its closeout — closed the `retrofit-debrief.md` Revision Log (Retrofit Status = accepted-pending), set the travel sheet's Next action to `Human retrofit-acceptance review` — and exited. The human starts the acceptance session fresh, pointed at the system.

This is a single human-driven session: no sub-agent spawn, no parent/child modes, no loop count. The agent prepares; the human decides; the session records the decision and moves the folder. It runs once per acceptance attempt. A rejected retrofit that is later re-accepted comes back as a new fresh session.

When the folder arrives, the retrofit bundle is in a known state: `retrofit-scope.md`, `retrofit-debrief.md`, and `retrofit-test-report.md` sit in `Work Instructions/active/` (nothing has finalized — the field-service loop deferred all finalization to this station), `System/` is reworked and has passed `03_test`, the original build bundle (and any prior dated retrofit bundles) sit in `processed/`, and the travel sheet's last Station Log entry is the retrofit closeout.

## Inputs
Acceptance reads the **full retrofit bundle**, anchored on the original scope:

- `Work Instructions/active/retrofit-scope.md` — the retrofit contract. Re-read it: acceptance judges the rework against the retrofit goal, the `R#` items, and the Out-of-Scope boundary the human signed off on.
- `Work Instructions/active/retrofit-debrief.md` — what was reworked, what was **preserved** (the surgical-boundary attestation), and what changed across revisions, incl. the closed Revision Log.
- `Work Instructions/active/retrofit-test-report.md` — the function-and-regression check and its verdict. Confirm the verdict was `pass`. Read its Notes for Acceptance (soft-case failures, intended `T#` changes carried forward).
- `Work Instructions/processed/scope.md` — the **original** scope. Re-read it: a retrofit must not quietly drift the system away from what it was originally built to do. Read from `processed/`; do not move it.
- `travel-sheet.md` — read every Notable Flag and the full Station Log. Flags are the running list of things prior stations wanted the human to know; acceptance is where they get resolved or consciously accepted.
- `System/` — the reworked artifact. The proof. The checklist is confirmed against what is really here, not against the documents' claims.
- `_templates/file-templates/retrofit-acceptance-checklist.md` — the checklist template.
- `_config/deployment-readiness.md` — deployment-readiness doctrine (what a system must satisfy to return to service). **Does not exist yet.** Check the folder; load if present. (Flat-filename no-op convention, matching the floor; the live `_config/` uses subfolders — that tension is unsettled factory-wide and not for a piecemeal fix here.)

Unlike `03_test`, acceptance does not treat any of these as off-limits. Reading the whole retrofit bundle plus the original scope is the job.

## Process

### 1. Read the full bundle
Read every input above end-to-end. Re-read `retrofit-scope.md` (the retrofit contract) and the original `scope.md` (the system's enduring purpose) — together they anchor the review. Then the debrief and the test report. Inspect `System/` against what the documents claim, and specifically confirm the **Preserved** attestation in the debrief against the artifact — that the surgical boundary actually held. Check `_config/` for `deployment-readiness.md`; load it if present.

### 2. Pre-walk and pre-fill the checklist
Copy `_templates/file-templates/retrofit-acceptance-checklist.md` into `Work Instructions/active/`. Fill every RA-item with a finding before involving the human — **clear**, **concern**, or **blocker**, with the observed basis:

- **Retrofit scope satisfied (RA1–RA3):** Does `System/` deliver `retrofit-scope.md`'s Goal? Is each `R#` rework item delivered and observable? Did the Out-of-Scope boundary hold — does the debrief's Preserved attestation match `System/`?
- **Function and regression passed (RA4–RA5):** Is `retrofit-test-report.md`'s verdict `pass`? Are the `RT#` fix cases green? Did the `T#` regression net pass, and is every intended-change named in Regression Scope and worth consciously accepting — no silent break?
- **Original goal preserved (RA6):** Does the reworked `System/` still satisfy the **original** `scope.md`'s Goal — not just the retrofit's? A retrofit that fixes its target but drifts the system off its purpose is at least a concern.
- **Flags resolved or accepted (RA7):** Walk every Notable Flag. Each must end resolved or consciously accepted.
- **Still deployable (RA8):** Can the reworked system run/ship and return to service as-is?

Write the Agent Recommendation: a one-paragraph read naming any concern/blocker RA-IDs. If no viable retrofit appears reachable, the recommendation may flag a return-for-retirement. This is a recommendation, explicitly not the verdict.

### 3. Present findings to the human and get the verdict
Surface the pre-filled checklist and the recommendation. Lead with anything marked concern or blocker. The human renders **accept**, **reject**, or **return-for-retirement** — no mechanical rubric gates; the count of clear checks does not decide. Do not self-accept. If the human is not present to decide, the station is not done: leave the system at `04_acceptance` with the travel sheet State = `awaiting human review` and stop.

### 4. Record the verdict
Write the human's decision into the checklist's Verdict line and the Human Sign-Off line (dated, with the human's name/initials).

- **On reject (for rework):** classify each rejection reason as a build defect or a scope defect and fill the Reject Reasons and Routing section. Acceptance never silently re-scopes — if a reason reopens the retrofit scope, it is named here and flagged on the travel sheet. A reject never routes into `01_design`.
- **On return-for-retirement:** fill the Retirement Recommendation section — why no viable retrofit exists and the state `System/` returns in (last-good / partial-reverted — the human's call).

### 5. Finalize or hold the bundle
- **On accept — the retrofit bundle finalizes here, into a dated subfolder.** Create `Work Instructions/processed/retrofit-YYYY-MM-DD/` (today's date) and move the in-flight retrofit bundle into it: `retrofit-scope.md`, `retrofit-debrief.md`, `retrofit-test-report.md`, and this `retrofit-acceptance-checklist.md`. The original build bundle stays at the `processed/` root; each service cycle gets its own dated subfolder. The system returns to live with `active/` empty. (The travel sheet stays at the system root and persists.)
- **On reject — nothing finalizes.** The bundle stays in `active/` (in flight, same logic as a check-station loop-back). `retrofit-acceptance-checklist.md` stays in `active/` and rides back with the folder so the next session reads the rejection reasons.
- **On return-for-retirement — the bundle finalizes** (the service cycle is closing, not looping), the same dated-subfolder move as accept, so `01_live-systems` receives a clean workbench before the human retires the system. The verdict on the checklist records that this cycle ended unsuccessfully and the system is retirement-recommended.

### 6. Update the travel sheet
- Set Current Status: Current station, Last updated, State, Next action.
  - **Accept:** State = `passed`, Next action = `Return to 03_deployment/01_live-systems (back in service)`.
  - **Reject:** State = `looped back`, Next action = `Return to 02_retrofit (rework)` or `Return to 02_field-service/01_scope (re-scope)`, per the routing decision.
  - **Return-for-retirement:** State = `passed`, Next action = `Return to 01_live-systems flagged for retirement`.
- Prepend any Notable Flags surfaced — accepted-with-known-concerns (intended `T#` changes the human waved through, readiness caveats the live station should know), or the retirement recommendation.
- Append a Station Log entry naming the verdict. On accept: "Accepted by [human] — retrofit bundle finalized, returning to service." On reject: "Rejected by [human] — [build/scope] defect, returning to [target]." On return-for-retirement: "Returned by [human] — no viable retrofit, recommending retirement."

### 7. Move the system folder
- **Accept** → relocate to `03_deployment/01_live-systems/<system-name>/`. The system rejoins production.
- **Reject, build defect** → relocate to `03_deployment/02_field-service/02_retrofit/<system-name>/`. A fresh retrofit session re-enters the verify loop.
- **Reject, scope defect** → relocate to `03_deployment/02_field-service/01_scope/<system-name>/`, with the travel-sheet flag set.
- **Ambiguous defect** → default to `02_retrofit/`.
- **Return-for-retirement** → relocate to `03_deployment/01_live-systems/<system-name>/`, flagged retirement-recommended. The human retires it from there (the single retirement door).

The session ends after the move. The folder's location is the verdict: live-systems means accepted (or returned for retirement); a return inside field service means rejected for rework. There is no parent watching — the human triggers whatever comes next.

## Output
- `retrofit-acceptance-checklist.md` — filled, with the human's verdict and sign-off. On accept / return-for-retirement it is in `processed/retrofit-YYYY-MM-DD/` with the finalized retrofit bundle; on reject it is in `active/`, riding back with the folder.
- `travel-sheet.md` — updated with a Station Log entry naming the verdict and any new flags.
- **On accept / return-for-retirement:** the retrofit bundle moved `active/` → `processed/retrofit-YYYY-MM-DD/`; the system folder relocated to `03_deployment/01_live-systems/`.
- **On reject:** the bundle left in `active/`; the system folder relocated to `02_retrofit/` (build defect / default) or `02_field-service/01_scope/` (scope defect).

## Done Looks Like
- The full retrofit bundle was read, including `retrofit-scope.md` and the original `scope.md` re-read, and `System/` inspected against the documents' claims (incl. the Preserved attestation).
- Every RA-item carries an agent finding (clear / concern / blocker) grounded in an observable, not an assumption.
- Every travel-sheet Notable Flag ends resolved or consciously accepted by the human — none silently carried back into production.
- The human rendered the verdict and signed off, dated. The agent did not self-accept.
- **On accept / return-for-retirement:** the entire retrofit bundle is in `processed/retrofit-YYYY-MM-DD/`, `active/` is empty, and the folder is at `03_deployment/01_live-systems/`.
- **On reject:** every rejection reason is classified and routed inside field service, the bundle (incl. the checklist) is still in `active/`, and the folder is at the routed target with the travel sheet flagged.

## Common Failure Modes
- **Agent self-accepting.** Counting clear checks and declaring accept. The verdict is the human's; the agent prepares and recommends. If the human is absent, hold at `awaiting human review`.
- **Mechanical-rubric thinking.** Treating acceptance like `03_test`, where the count decides. A retrofit can pass every case and still be rejected on the human's judgment (the fix works but drifts the system off its original purpose, a readiness gap, a regression the human won't accept even though it was "intended").
- **Judging only against the retrofit, not the original scope.** `03_test` already verified the rework against its cases. Acceptance also re-reads the **original** `scope.md` and confirms the system still serves the goal it was built for. RA6 exists for exactly this.
- **Skipping the Preserved check.** Accepting on the debrief's word that the surgical boundary held. Confirm it against `System/` — a retrofit that quietly touched a preserved component is a rebuild in disguise.
- **Routing a reject into `01_design`.** Field service is self-contained. A build defect goes to `02_retrofit`, a scope defect to `02_field-service/01_scope`. The main design phase is never reopened from here.
- **Finalizing on reject.** Nothing moves to `processed/` unless the verdict is accept or return-for-retirement. On reject the bundle stays in `active/`, in flight.
- **Flat finalization on accept.** The retrofit bundle goes into a **dated** `processed/retrofit-YYYY-MM-DD/` subfolder, not loose in `processed/` root alongside the original build bundle. Flat accumulation makes repeated service cycles illegible.
- **Partial finalization on accept.** All four retrofit documents move to the dated subfolder, including this checklist. Leaving any in `active/` means the system returns to live with a non-empty workbench.
- **Stranding the rejection reasons.** On reject, the checklist must stay in `active/` and ride back. Moving it to `processed/` strands the reasons the next session needs.
- **Retiring directly from field service.** Acceptance never moves a folder to `03_retired-systems`. Retirement has one door — `01_live-systems`. The return-for-retirement path sends the system back to live, flagged; the human retires it there.
- **Returning a non-clean system to live on retirement.** Even on return-for-retirement, the bundle finalizes so `01_live-systems` receives an empty `active/`. The system comes to rest cleanly before the human retires it.

## Layer Annotation
- This contract: **L2** (station contract, loaded per task).
- Inputs: the retrofit bundle (`retrofit-scope.md`, `retrofit-debrief.md`, `retrofit-test-report.md`), the original `scope.md`, `travel-sheet.md`, and `System/` are L4 (system-specific). The checklist template is L3. `_config/deployment-readiness.md` (when it exists) is L3.
- Output: `retrofit-acceptance-checklist.md` and `travel-sheet.md` are L4.

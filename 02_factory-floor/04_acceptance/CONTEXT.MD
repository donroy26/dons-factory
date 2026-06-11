# Station: 04_acceptance

## Purpose
Last station of the factory floor. The hard human checkpoint before deployment. The verify pipeline is done — QA confirmed the build matches spec, test-stand confirmed it works. Acceptance asks the one question neither check station can: *should this ship?* That verdict belongs to the human. The agent's job is to assist — pre-walk the full bundle, surface anything that should block, pre-fill the checklist — and then record the human's accept or reject. On accept, the bundle finalizes and the system deploys. On reject, nothing finalizes and the folder routes back upstream with the rejection reasons.

Acceptance is the floor's holistic station. Unlike the bounded check stations — each of which reads only its own brief — acceptance reads **everything**: scope, blueprint, both briefs, both check reports, the assembly debrief, the travel sheet, and `System/` itself. This is a deliberate exception to bounded context, and the right one: this is the last gate, and the human is entitled to the whole picture before committing the system to production.

## Trigger and Handoff Context
Acceptance is **human-triggered**, not spawned. There is no parent session watching for it. The `01_assembly` parent session already concluded the verify pipeline (QA pass, then test-stand pass), left the folder resting at `02_factory-floor/04_acceptance/<system-name>/`, did its closeout — closed the `assembly-debrief.md` Revision Log, set the travel sheet's Next action to `Human acceptance review` — and exited. The human starts the acceptance session fresh, pointed at the system.

This is a single human-driven session: no sub-agent spawn, no parent/child modes, no loop count. The agent prepares; the human decides; the session records the decision and moves the folder. It runs once per acceptance attempt. A rejected system that is later re-accepted comes back as a new fresh session.

When the folder arrives, the bundle is in a known state: the full set of in-flight documents sits in `Work Instructions/active/` (nothing has finalized — the floor deferred all finalization to this station), `System/` is built and has passed both checks, and the travel sheet's last Station Log entry is assembly's closeout.

## Inputs
Acceptance reads the **full bundle**. All of these live in `Work Instructions/active/` (the floor finalizes nothing before acceptance):

- `scope.md` — the original contract with the human. Re-read it: acceptance judges the build against the goal the human signed off on, not against the blueprint alone.
- `blueprint.md` — the build spec. Context for what assembly was told to build.
- `qa-brief.md` and `quality-assessment.md` — the spec-match check and its verdict. Confirm the verdict was `pass`.
- `test-plan.md` and `test-report.md` — the function check and its verdict. Confirm the verdict was `pass`. Read its Notes for Acceptance (soft-case failures, observations carried forward).
- `assembly-debrief.md` — what was built and what changed across revisions, incl. the closed Revision Log.
- `travel-sheet.md` — read every Notable Flag and the full Station Log. Flags are the running list of things prior stations wanted the human to know; acceptance is where they get resolved or consciously accepted.
- `System/` — the actual built artifact. The proof. The checklist is confirmed against what is really here, not against the documents' claims.
- `_templates/file-templates/acceptance-checklist.md` — the checklist template.
- `_config/deployment-readiness.md` — deployment-readiness doctrine (what a system must satisfy to ship). **Does not exist yet.** Check the folder; load if present. Declared here so the muscle memory exists when the file arrives. (Naming note: this follows the flat-filename convention the other floor stations declare — `_config/quality-standards.md`, `_config/test-discipline.md` — while the actual `_config/` currently uses subfolders. That flat-vs-subfolder convention is unsettled factory-wide and should be resolved in a dedicated pass, not piecemeal here.)

Unlike every other floor station, acceptance does not treat any of these as off-limits. Reading the whole bundle is the job.

## Process

### 1. Read the full bundle
Read every input above end-to-end. Re-read `scope.md` first — it anchors the whole review. Then the blueprint, both briefs and their check reports, the debrief, and the travel sheet's flags and log. Inspect `System/` against what the documents claim. Check `_config/` for `deployment-readiness.md`; load it if present.

### 2. Pre-walk and pre-fill the checklist
Copy `_templates/file-templates/acceptance-checklist.md` into `Work Instructions/active/`. Fill every A-item with a finding before involving the human. For each check, mark **clear** (nothing blocks), **concern** (the human should weigh it), or **blocker** (you believe it should reject), with the observed basis:

- **Scope satisfied (A1–A3):** Does `System/` deliver `scope.md`'s Goal? Is each "Success Looks Like" signal met and observable? Was anything past the Out-of-Scope cuts built?
- **Quality passed (A4):** Is `quality-assessment.md`'s verdict `pass`? Review its soft warnings / Notes for Acceptance and give each a disposition.
- **Function passed (A5):** Is `test-report.md`'s verdict `pass`? Review its soft failures / Notes for Acceptance and give each a disposition.
- **Flags resolved or accepted (A6):** Walk every Notable Flag on the travel sheet. Each must end resolved or consciously accepted — name its disposition. An outstanding flag is at least a concern.
- **Deployment readiness (A7):** Can the system actually run or ship as-is — run/deploy steps, dependencies present, config wired, target ready?

Write the Agent Recommendation: a one-paragraph read naming any concern/blocker A-IDs. This is a recommendation, explicitly not the verdict.

### 3. Present findings to the human and get the verdict
Surface the pre-filled checklist and the recommendation to the human. Lead with anything marked concern or blocker. The human renders **accept** or **reject** — this is the one floor station where no mechanical rubric gates; the count of clear checks does not decide. Do not self-accept. If the human is not present to decide, the station is not done: leave the system at `04_acceptance` with the travel sheet State = `awaiting human review` and stop.

### 4. Record the verdict
Write the human's decision into the checklist's Verdict line and the Human Sign-Off line (dated, with the human's name/initials).

- **On reject:** classify each rejection reason as a build defect or a design defect and fill the Reject Reasons and Routing section. Acceptance never silently re-scopes — if a reason reopens design, it is named here and flagged on the travel sheet.

### 5. Finalize (accept) or hold (reject) the bundle
- **On accept — the bundle finalizes here.** Acceptance is the station that performs the move the rest of the floor deferred. Move the entire in-flight bundle from `Work Instructions/active/` to `Work Instructions/processed/`: `scope.md`, `blueprint.md`, `qa-brief.md`, `quality-assessment.md`, `test-plan.md`, `test-report.md`, `assembly-debrief.md`, and this `acceptance-checklist.md`. The system arrives at deployment with `active/` empty and the full record in `processed/`. (The travel sheet is not a Work Instruction — it stays at the system root and persists.)
- **On reject — nothing finalizes.** The bundle stays in `active/` (in flight, same logic as a check-station loop-back). `acceptance-checklist.md` stays in `active/` and rides back with the folder so the next session reads the rejection reasons — mirroring how `test-report.md` rides back to assembly on a fail.

### 6. Update the travel sheet
- Set Current Status: Current station, Last updated, State, Next action.
  - **Accept:** State = `passed`, Next action = `Move to 03_deployment/01_live-systems` (the move itself follows in step 7).
  - **Reject:** State = `looped back`, Next action = `Return to 01_assembly (rebuild)` or `Return to 01_design/02_design (re-design)`, per the routing decision.
- Prepend any Notable Flags surfaced — accepted-with-known-concerns (flags the human consciously waved through to production), design defects that triggered a re-design, readiness caveats the live station should know.
- Append a Station Log entry naming the verdict. On accept: "Accepted by [human] — bundle finalized, deploying." On reject: "Rejected by [human] — [build/design] defect, returning to [target]."

### 7. Move the system folder
- **Accept** → relocate to `03_deployment/01_live-systems/<system-name>/`.
- **Reject, build defect** → relocate to `02_factory-floor/01_assembly/<system-name>/`. A fresh assembly session re-enters the full pipeline (QA, then test).
- **Reject, design defect** → relocate to `01_design/02_design/<system-name>/`, with the travel-sheet flag set.
- **Ambiguous defect** → default to `02_factory-floor/01_assembly/<system-name>/`.

The session ends after the move. The folder's location is the verdict: live-systems means accepted; a return upstream means rejected. There is no parent watching — the human triggers whatever comes next (deployment confirmation, or the rebuild/re-design session).

## Output
- `acceptance-checklist.md` — filled, with the human's verdict and sign-off. On accept it is in `Work Instructions/processed/` with the finalized bundle; on reject it is in `active/`, riding back with the folder.
- `travel-sheet.md` — updated with a Station Log entry naming the verdict and any new flags.
- **On accept:** the full bundle moved `active/` → `processed/`; the system folder relocated to `03_deployment/01_live-systems/`.
- **On reject:** the bundle left in `active/`; the system folder relocated to `01_assembly/` (build defect / default) or `01_design/02_design/` (design defect).

## Done Looks Like
- The full bundle was read, including `scope.md` re-read and `System/` inspected against the documents' claims.
- Every A-item carries an agent finding (clear / concern / blocker) grounded in an observable, not an assumption.
- Every travel-sheet Notable Flag ends resolved or consciously accepted by the human — none silently carried into production.
- The human rendered the verdict and signed off, dated. The agent did not self-accept.
- **On accept:** the entire bundle is in `Work Instructions/processed/`, `active/` is empty, and the folder is at `03_deployment/01_live-systems/`.
- **On reject:** every rejection reason is classified and routed, the bundle (incl. `acceptance-checklist.md`) is still in `active/`, and the folder is at the routed target with the travel sheet flagged.

## Common Failure Modes
- **Agent self-accepting.** Counting clear checks and declaring accept. The verdict is the human's; the agent prepares and recommends. If the human is absent, the station is not done — hold at `awaiting human review`.
- **Mechanical-rubric thinking.** Treating acceptance like QA or test-stand, where the count decides. It does not. A bundle can pass every prior check and still be rejected on the human's judgment (wrong fit, scope drift the checks could not see, a readiness gap).
- **Judging against the blueprint instead of scope.** The check stations already verified the build against the blueprint and test-plan. Acceptance re-reads `scope.md` and judges against the goal the human originally signed off on — the blueprint could itself be wrong.
- **Finalizing on reject.** Nothing moves to `processed/` unless the verdict is accept. On reject the bundle stays in `active/`, in flight, exactly like a check-station loop-back.
- **Partial finalization on accept.** Acceptance moves the *entire* bundle to `processed/` — all eight documents, including its own checklist. Leaving any in `active/` means the system reaches live-systems with a non-empty workbench, defeating the clean handoff.
- **Stranding the rejection reasons.** On reject, `acceptance-checklist.md` must stay in `active/` and ride back with the folder. Moving it to `processed/` (or leaving it behind) strands the reasons the next session needs.
- **Silent re-scoping.** Routing a design defect quietly back to assembly, or reopening design without a travel-sheet flag. Every reject names its defect class and routes explicitly. Default to `01_assembly` only when the defect is genuinely ambiguous.
- **Carrying flags into production unexamined.** An outstanding Notable Flag waved through without the human consciously accepting it. Every flag gets a disposition at A6.
- **Skipping `System/`.** Accepting on the strength of the documents alone. The reports claim the system works; acceptance confirms against the artifact itself, because this is the last gate before it ships.

## Layer Annotation
- This contract: **L2** (station contract, loaded per task).
- Inputs: the full bundle (`scope.md`, `blueprint.md`, both briefs, both check reports, `assembly-debrief.md`, `travel-sheet.md`) and `System/` are L4 (system-specific). The checklist template is L3. `_config/deployment-readiness.md` (when it exists) is L3.
- Output: `acceptance-checklist.md` and `travel-sheet.md` are L4.

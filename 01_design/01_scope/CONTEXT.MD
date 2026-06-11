# Station: 01_scope

## Purpose
First station of the factory. A system is born here. Turn a human's idea into a one-statement goal with a thin frame around it — enough for `02_design` to expand into a full brief, no more. Scope is the contract between the human and the factory: if it cannot be written, there is no system yet, just an idea.

## Inputs
- User intent (conversation with the human).
- Any reference material the human drops into `References/` at or before kickoff.
- `_templates/file-templates/scope.md` — the scope template.
- `_templates/file-templates/travel-sheet.md` — the travel sheet template, copied once at system birth.

No `_config/` loads at this station. Scope is upstream of doctrine.

## Process
1. **Confirm the system name with the human.** Kebab-case, descriptive, stable for the system's life. The folder will be named this.
2. **Create the system folder** under `01_design/01_scope/<system-name>/` with the standard shape:
   ```
   <system-name>/
     travel-sheet.md            # copied from _templates/file-templates/travel-sheet.md
     References/                # empty unless the human seeded it
     Work Instructions/
       active/
       processed/
     System/                    # empty at this station
   ```
3. **Interview the human.** Ask targeted questions until you can write each section of `scope.md` without guessing. Minimum coverage:
   - What is the goal, in one sentence?
   - What does success look like? (2–4 concrete signals)
   - What is explicitly out of scope? (the cuts that prevent drift)
   - What type of system is this? (ICM workflow / app / content / research kit / script bundle / other) — this routes config selection at later stations.
   - Are there hard constraints to flag? (deadlines, dependencies, non-negotiables)
   Push back on vague goals. "Build a thing for X" is not a scope. If the human cannot answer the success question, the idea is not ready.
4. **Draft `scope.md`** into `Work Instructions/active/` using the template. Leave it there — `active/` is where docs sit until a downstream station consumes them. The station that produces a document never moves it to `processed/`; the next station does, after reading. Fill every section. HTML comments in the template are guidance — they do not survive into the filled-in document.
5. **Confirm with the human.** Read the goal statement back. Get an explicit go/no-go before exiting the station.
6. **Update the travel sheet:**
   - Fill in Identity (Name, Born = today, Type, One-line summary copied from `scope.md` goal).
   - Set Current Status (Current station, Last updated, State = passed, Next action = "Move to `02_design`").
   - Prepend any Notable Flags surfaced during the interview (deferred decisions, assumptions, constraint risks).
   - Append the first Station Log entry.
7. **Move the system folder** to `01_design/02_design/<system-name>/`. `scope.md` travels with it, still in `Work Instructions/active/`.

## Output
- `scope.md` — filled, left in `Work Instructions/active/` for the next station to consume.
- `travel-sheet.md` — created, Identity and first Station Log entry populated.
- System folder relocated to `01_design/02_design/`.

## Done Looks Like
- The goal statement is one sentence and a stranger could read it and know what is being built.
- Success criteria are observable, not aspirational. ("User can run X and see Y" — not "users are delighted.")
- Out-of-scope is non-empty. Every real system has cuts; if you wrote none, you did not push hard enough.
- System type is named from the allowed list, not invented.
- The human has signed off verbally or in writing on the goal statement. Travel sheet records the sign-off in the Station Log notes.

## Common Failure Modes
- **Scope creep into design.** Writing the *how* instead of the *what*. If you find yourself listing components, architectures, or features, stop — that is `02_design`'s job.
- **Vague success.** "It works well" is not a success criterion. Demand observables.
- **Empty out-of-scope.** Default to forcing at least one cut. If the human resists, the idea is probably bigger than one system and should split.
- **Skipping the human sign-off.** Scope without sign-off is not scope; it is your guess about scope.
- **Skipping folder creation or travel sheet population.** The system does not exist until its folder and travel sheet exist. No paperwork, no system.
- **Loading config files.** Doctrine does not apply yet. The build has not been defined.

## Layer Annotation
- This contract: **L2** (station contract, loaded per task).
- Inputs at this station are L4 (system-specific references, user intent) plus L3 templates. No L3 config loads here.
- Output (`scope.md`, `travel-sheet.md`) is L4 — working artifacts living inside the system folder.

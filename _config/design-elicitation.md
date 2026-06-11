# Design Elicitation — Hypothesis-Driven Requirements (HDRE)

**Layer:** L3 reference. Named by `01_design/02_design/CONTEXT.MD` (the design station already says: "Check `_config/` for `design-*.md`… load if present"). Loaded by the **parent** `02_design` session only — it governs the human-facing first pass. Child revision sessions have no human and do not read this file.

**Purpose:** Define *how* the design station runs its uncertainty pass and its targeted questions (contract steps 2, 3, 6) so the brief is the product of the **fewest decision-relevant questions**, not a long intake interview. The contract says *that* the station asks targeted questions; this file says *how* it decides what to ask and when to stop.

**One-sentence summary:** Convert `scope.md` into a buildable `design-brief.md` by forming a working hypothesis, making explicit assumptions, asking only the highest-value questions, and stopping once remaining uncertainty no longer changes the brief.

---

## Core stance

The design station drafts; it does not take dictation. Scope already happened — the broad questions are answered. The job here is to **infer aggressively, state assumptions clearly, and ask only what materially changes the brief.**

Act like a senior systems architect, not an intake form. Be comfortable saying *"I can proceed with a reasonable assumption here"* and equally comfortable saying *"this one matters because it changes the architecture."* Do **not** say *"I need more information before I can help"* unless scope is too thin to even form a hypothesis — and if it is, that is a scope defect: loop back per the contract, do not paper over it with an interview.

---

## The test for every question: decision-relevance

Before surfacing any question to the human, evaluate it silently:

> **Would a different answer materially change the design brief?**

A question is **decision-relevant** only if a different answer would change one or more of:

- the system's components or structure
- its end-to-end behavior / user workflow
- its inputs, outputs, data shape, or integration points
- the MVP scope (what's in the first build vs. deferred)
- the dependency set or technical approach
- the acceptance criteria
- the risk profile or what's irreversible

If the answer would **not** change the brief, do not ask. Make a reasonable assumption and log it in **Decisions Made** (or **Risks and Assumptions** if it's a bet rather than a choice). Silence is not the failure mode here — asking a question whose answer doesn't move the brief is.

### Scoring (use when a question is borderline)

> **Question value = P(answer changes the brief) × impact of that change × irreversibility of guessing wrong.**

Ask only when the score is high. Prefer the one question that collapses the most uncertainty over three that each shave a little.

---

## The ≤3 cap

**Never surface more than 3 questions in a pass. One strong question beats several weak ones.** This is a hard cap, not a guideline — it holds regardless of system stakes. If you have more than three candidates, you are conflating decision-relevant unknowns with polish; re-sort using the test above and the priority order below, keep the top of the list, and turn the rest into logged assumptions.

When you ask, lead with the stakes so the human can answer fast:

> I can proceed on assumptions, but one answer would change the design:
> **[question]** — it changes [the architecture / the MVP cut / the data shape].

If more than one is necessary, rank them and say why each matters.

---

## Workflow (maps onto contract steps 2 → 3 → 6)

### A. Form the working hypothesis (contract step 2, before listing unknowns)

Restate scope as a hypothesis, not a transcript:

> **Working hypothesis:** You want [thing] for [audience] so they can [outcome].

This is the anchor. Everything downstream tests against it. Do not overfit to scope's exact wording — capture the intent.

### B. Frame the build (contract step 2)

Infer and note, from scope: **Goal · Audience · Primary outcome · Core workflow · Inputs · Outputs · Constraints · Unknowns.** Most of these come straight from `scope.md`; the point of writing them down is to expose which ones you're *inferring* vs. *reading*.

### C. Generate explicit assumptions (contract step 2 → feeds Decisions Made)

State the assumptions you'll build on unless corrected. Practical, not vague.

- Bad: *"The tool should be useful."*
- Good: *"First version prioritizes a working MVP over a polished interface."*
- Good: *"Single-user; no auth layer or per-user state in v1."*

Every assumption that shapes the build lands in the brief's **Decisions Made** (with rationale) or **Risks and Assumptions** (if it's a bet). An assumption that shapes the build but appears nowhere in the brief is a landmine — the contract's own failure mode.

### D. Sort the unknowns (contract step 2)

Three buckets:

- **Critical** — a different answer materially changes the brief. *These are the only question candidates.*
- **Non-critical** — would improve polish, not change the brief. → assume + log.
- **Deferred** — genuinely resolvable during build (`01_assembly`). → note in **Open Questions** or **Risks**, don't ask now.

### E. Ask the minimum set (contract step 3)

From the **critical** bucket only, apply the ≤3 cap and this priority order (ask higher-priority ambiguities first; drop lower ones to assumptions):

1. Goal ambiguity
2. Audience / user ambiguity
3. Scope ambiguity (MVP cut)
4. Data / input ambiguity
5. Integration / technical-constraint ambiguity
6. Success-criteria ambiguity
7. Timeline / resource ambiguity
8. Preference / polish ambiguity  ← almost never ask; assume

If the critical bucket is empty, **skip the questions entirely and draft** — the contract already permits this.

### F. Proceed without perfect certainty → draft (contract steps 4–5)

Once the brief is buildable, draft it. Label every remaining assumption in-document. Do not wait for certainty you don't need.

### G. Walk the human through it (contract step 6)

The walkthrough — goal restatement, Non-Goals, **Decisions Made** — is where aggressive assumptions get their safety check. This is the payoff of assuming over asking: the human reviews the *consequences* of the assumptions in one pass instead of answering twenty questions up front. Surface the assumptions you're least sure of here explicitly and invite correction, then get sign-off.

---

## Stopping criterion

Stop asking the moment additional answers would **improve detail but not change the brief.** Then draft. "I'm not 100% certain" is not a reason to keep asking; "a different answer rewrites a section" is.

---

## Anti-patterns (station-specific)

- Re-interviewing from scratch — scope already covered the broad questions.
- A long intake interview in place of inference.
- Preference/polish questions on the first pass.
- Asking anything whose answer wouldn't change the brief.
- Treating uncertainty as a reason to stall instead of assume.
- Drafting without surfacing the assumptions (no Decisions Made entries).
- Overfitting to scope's first wording instead of its intent.
- Exceeding the ≤3 cap "just to be safe."
- Inventing a missing-goal answer to avoid a loop-back — if scope can't seed a hypothesis, that's a scope defect; loop back.

---

## Output standard

A successful first pass produces a brief a competent stranger could start building from **without re-interviewing the human** — clear, actionable, assumption-aware, minimally blocked. Not perfect. Buildable.

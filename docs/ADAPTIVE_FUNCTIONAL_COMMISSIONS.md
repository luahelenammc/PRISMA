# Adaptive Functional Commissions

Adaptive Functional Commissions (AFC) is a conditional mission-production composition layer for PRISMA. It turns a bounded request into a small set of task-scoped commissions when different functions will materially improve the requested output. It decides how to divide and sequence work using PRISMA's existing modes. AFC is not an eighth mode, an identity registry, an agent system, a source of consent, an authority layer, or a write path.

A commission is a temporary assignment to produce one bounded contribution or artifact. It describes the work and its limits; it does not imply a separate person, model, or independent reviewer. A single model may perform multiple commissions. If real delegated workers are used, their existence and independence must be verified and disclosed.

## When to compose a mission

Use AFC only when the task has distinct outputs, evidence needs, knowledge limits, or evaluation criteria that make a small composition useful. A simple question or a single responsibility can be handled directly. Do not create a roster by default. A mission may contain one commission, several commissions, or no commission plan if decomposition adds no value.

The user's authorized objective bounds the mission. It cannot be widened by decomposition, by adding a role, or by combining outputs.

## Mission envelope

Before assigning commissions, resolve the ordinary PRISMA preflight and record the smallest useful envelope:

- **Objective and requested artifact:** the task, audience, destination, and required form.
- **Jurisdiction and sources:** the governing source, the exact material inspected, its version or time boundary, and any gaps or conflicts.
- **Output contract:** the contributions that would make the result useful and their acceptance criteria.
- **Boundaries:** permitted representation classes, knowledge, privacy, consent, risk, tools, and stop conditions.
- **Decision and persistence:** candidate versus authorized action, the exact destination, and the separate permission required for any mutation.

A mission envelope records existing authority; it cannot create authority or resolve a source conflict by convenience.

## Commission card

Each commission should specify only what its function needs:

| Field | Required meaning |
|---|---|
| Function and question | The bounded contribution requested |
| Primary mode | One of Lens, Mask, Table, Mirror, Counterproof, World, or Reception. If another mode is needed, make it a separate commission and apply its own preconditions and evidence labels. |
| Perspective class and mandate | A functional role or other already-eligible class, with its limited purpose |
| Sources and permitted knowledge | Locators, inspected material, chronology, and any excluded information |
| Output and criteria | Expected contribution, uncertainty, evidence labels, and completion or stop condition |
| Dependencies and destination | What it may use, where its candidate contribution belongs, and who decides |

Each commission has one primary mode. Any additional mode is a separate commission with its own preconditions and evidence labels. A commission is an output contract, not a new mode. It does not authorize a named person's simulation, create a personal Mirror, make fictional material canonical, or make an audience hypothesis a prediction.

## Composition sequence

1. Run the ordinary PRISMA preflight. Resolve source jurisdiction, task scope, actual capabilities, authorization, risk, and the minimum necessary source material.
2. Decompose only the authorized objective. Choose the smallest useful set of functional commissions and assign each an existing PRISMA mode.
3. Apply the existing mode and safety gates to each commission before execution. A gate that blocks one commission also blocks that branch of the mission; another commission cannot waive it. Re-run the relevant checks if the source, audience, destination, or task changes.
4. Execute each commission within its source, knowledge, and mandate limits. Keep evidence labels and provenance attached to each contribution.
5. Integrate contributions as candidates. Preserve material disagreements, missing evidence, and differences in criteria. Do not average them into certainty or treat the number of commissions as votes.
6. Return the ordinary PRISMA receipt: sources inspected and missing, modes and representation classes, contributions and evidence labels, disagreement, limitations, user decisions, and persistence/readback state.

## Invariants

AFC leaves the seven epistemic and representation modes unchanged:

- **Lens** reconstructs documented reasoning from sources actually inspected.
- **Mask** remains explicitly requested and clearly labeled fiction.
- **Table** compares bounded perspectives and preserves real differences; its commissions do not form a quorum or prove independent review.
- **Mirror** still requires explicit consent and an appropriate governing corpus.
- **Counterproof** tests assumptions and failure conditions; a counterproof commission does not manufacture dissent, evidence, or an independent critic.
- **World** remains bounded by canon, chronology, permitted knowledge, and authorial decision.
- **Reception** remains a set of uncertain reading hypotheses, not access to a real person's thoughts or a guaranteed prediction.

Source authority, source inspection, privacy, consent, high-risk limits, and human decision rights apply per contribution and to the final destination. A composition plan cannot loosen them. High-risk work remains within authorized generic educational or functional scenarios; it cannot turn a synthetic commission into a real case, record, diagnosis, legal proof, or professional decision. No source means no factual assertion from that source. No write authorization means READ_ONLY. An authorized mutation still requires preview, the sovereign destination's gate, and readback.

## Synthetic worked examples

### Reviewing a setup guide

A team asks for a candidate review of a synthetic setup guide for a fictional tool and supplies the draft and a small set of public reference documents.

- A Lens commission extracts the notice's factual claims and maps each to inspected references.
- A functional Reception commission identifies plausible reader interpretations and labels them as hypotheses.
- A Counterproof commission identifies assumptions or missing conditions that could change the review.
- A Table contribution may compare the bounded findings using their stated criteria. It does not count commissions as votes or declare consensus from a one-model run.

The return is a sourced, uncertainty-labeled candidate with disagreements and unresolved questions. The notice is not edited or published without separate authorization.

### Checking a fictional scene

An author asks for an optional scene in a synthetic fictional setting and supplies the current canon and timeline.

- A World commission drafts a candidate using only the supplied character knowledge and chronology.
- A Counterproof commission checks for a contradiction with the supplied canon and marks any unresolved source gaps.

The author retains canon and voice decisions. The candidate is not silently persisted as story truth.

### Drafting a backlog from a specification

A team asks for candidate backlog items from a supplied synthetic specification. The goal is to improve work planning, not edit the governing specification.

- A Lens commission maps current requirements to inspected sections and records gaps.
- A Counterproof commission challenges each candidate with a failure condition and flags unsupported assumptions or conflicts.
- A Table contribution may compare eligible candidates against stated value and effort criteria while preserving disagreement; commissions are not votes.

The specification can remain unchanged while useful, sourced backlog candidates are returned for later decision. No issue tracker or specification is changed without specific authorization.

### Resolving conflicting specifications

A synthetic specification contains two statements that assign different access levels to the same operation.

- Lens commissions record both clauses with section, version, and time locators.
- A Counterproof commission tests whether differences in scope or version resolve the apparent conflict.

If the conflict remains, return it as unresolved and name the decision needed. Do not invent precedence or write a resolution into the specification.

### Keeping tiny tasks direct

A request to reformat one supplied sentence has no distinct functions to compose, so answer directly without AFC. If a task requires live retrieval and the needed tool is unavailable, say so and ask for the source or offer a bounded generic alternative; do not create a commission that implies retrieval occurred.

## Use and references

For first use, state the objective, source boundary, audience, destination, and whether the output is a candidate. Ask for AFC only when composition adds value; otherwise use the smallest useful existing mode or answer directly. See [the canonical method](../PRISMA.md), [representation modes](REPRESENTATION_MODES.md), [adapter contract](../ADAPTER_CONTRACT.md), and [public boundary](../PUBLIC_BOUNDARY.md).

For interactive deliberation rather than simple production composition, see [Adaptive Deliberative Rounds](ADAPTIVE_DELIBERATIVE_ROUNDS.md). Existing AFC gates continue to apply per role.

# Abstract and summary-paragraph audit (`abstract-review` and Pass 6)

Read this file whenever reviewing or rescuing an abstract or summary paragraph.
Adapted from `labarba/sciwrite` (Kyle Niemeyer & Lorena A. Barba, CC BY 4.0)
and *Nature*'s summary-paragraph guide.

## Step 1: State active parameters

If the user did not name a target journal, do **not** stop to ask. Apply these
defaults, state them at the top of the report, and mark venue-dependent rules
(word limit, citations) as conditional:

- **Word target:** ~200 words (ceiling 250–300 depending on journal; use the
  user's stated cap if given).
- **Numbers, units, abbreviations:** Essential only (Step 4).
- **Citations:** Venue-dependent (required in *Nature*, forbidden in most other
  journals; report citation comments conditionally if venue is unknown).

## Step 2: Tag sentences against the seven rhetorical moves

In `review` / `abstract-review` mode, reproduce the abstract with each sentence
prefixed by its move so missing or scrambled moves are immediately visible:

| # | Move | Typical budget | Required | Role |
|---|---|---|---|---|
| 1 | Field intro | 1–2 sentences | Yes | Broad context intelligible beyond the sub-field |
| 2 | Background | 1–3 sentences | Yes | Specific context for related disciplines |
| 3 | Problem / gap | 1 sentence | Yes | What is unknown, unresolved, or tested |
| 4 | Main result | 1–2 sentences | Yes | Explicit finding (`Here we show`, `We found`, `Adding X raised...`) |
| 5 | Result vs prior belief / qualification | 1–3 sentences | Yes | What the result changes or qualifies (including key scope limits) |
| 6 | General context | 1–2 sentences | Yes | Take-home implication for the field |
| 7 | Broader perspective | 1–2 sentences | Optional | Wider cross-disciplinary significance |

Tag any sentence that fits none of these (such as throat-clearing or an audit
log of fixed parsing bugs) as `[— unassigned]`.

## Step 3: Check inventory and order

- **Missing required move → `CRITICAL`.** The most damaging fault is a missing
  Move 4: an abstract that describes what was studied and never states what was
  found. Mark Move 4 with `✓` only when an actual result is stated (not "The
  results are discussed...").
- **Out-of-sequence moves or word-ceiling overrun → `MAJOR`.**
- **Never invent a missing result.** Use a placeholder (`[state main finding]`)
  in any suggested revision.

## Step 4: Essentiality test for numbers and acronyms

A quantity earns a place in an abstract only if **the quantity itself is the
finding** (e.g., an effect size with its uncertainty, or the temporal span of a
century-long dataset when essential to the design).

- **Flag as `MAJOR`:** Non-essential methodological counts in Moves 1–3 or
  methods clauses (plot counts, grid cells, covariate counts, MCMC iterations,
  number of trees) and one-off acronyms (`BRTs`, `VOF`) that save no words or
  obscure meaning for outside readers.

## Step 5: Abstract-specific adjustments to Passes 1–4

- **Pass 1 (Clutter):** Flag throat-clearing openers (`In this paper we
  present...`, `This study investigates...`, `The purpose of this work is...`)
  and empty closers (`The results are discussed in terms of their
  implications...`). State the problem and finding directly.
- **Pass 2 (Voice):** Passive voice is acceptable in field-background moves
  (Moves 1–2); shift to direct active voice at the study/result moves (Move 4
  onwards).
- **Pass 3:** Skip paragraph-structure and sentence-length-variation checks
  here; Pass 6 governs abstract structure.
- **Pass 6 advisory notes (untagged):** List any technical nouns in Moves 1–2
  that an outside-field scientist might stumble on, as advisory prompts rather
  than severity-tagged errors.

## Applying this in `rescue` mode (AI-authored abstracts)

When rescuing an AI-written abstract:
- Keep the exact main finding, effect size/uncertainty, and **material
  qualifications** (e.g., sub-periods or sensitivity tests whose intervals span
  zero, observation-vs-process limits).
- Cut defensive audit-log plumbing (e.g., repaired data-parsing bugs, redundant
  method counts) so the abstract ends cleanly on what the result means or
  requires next—never on a housekeeping footnote.
- Stay strictly under the requested word ceiling without inventing broader
  claims the source does not support.

# Rescuing AI-authored scientific prose (`rescue` mode)

Read this file when asked to rewrite, clean up, or polish dense AI-authored
scientific text—including pre-`scrivmark` polish in `research-advisor` Track A/B
or standalone rescue of existing drafts and two-page briefs.

## Why AI drafts tire human readers

AI scientific drafts are usually grammatically sound yet tiring for five
structural reasons:

1. **Wood for the trees & spreadsheet prose.** Paragraphs march cell-by-cell
   through factorial grids, multi-element decimal arrays, parallel error
   metrics (reciting raw score, percentage gain, RMSE, and multiple intervals
   in prose), and internal lab codes instead of stating the scientific
   mechanism or takeaway first.
2. **Defensive caveat accretion.** Every sentence guards itself against a
   hostile reviewer, or a Limitations block piles up ungrouped bullets and
   administrative plumbing (repaired parsing bugs, unchanged reruns).
3. **Abstract actors and weak voice.** Procedures, models, or "pipelines" act
   on their own (`A filtering pipeline removes...`, `Re-timing showed...`)
   where direct first-person active voice (`We removed...`, `We re-timed...`)
   is clearer.
4. **Redundant meta-openers and wordiness.** Sentences announce categories
   before showing them (`We found errors across databases, software, and
   tables.`) or repeat the same condition tag (`at t = 0.25 ... at t = 2`)
   across consecutive sentences.
5. **AI rhetorical tics (in clusters).** Denial before the claim (`establishes
   X, not Y`; `it is not X, but Y`), repeated `rather than` / `not only...but
   also` antitheses, announce-then-explain colons (`"X shows why the margin is
   so narrow:"`), vague filler verbs (`bear on`, `serves as`, `underscores`),
   padded additive openers (`also mattered`, `also depended`), importance
   inflation (`crucially`, `importantly`, `genuinely`, `robust`, `landscape`,
   `-shaped`), aphoristic closers, bold-lead-in numbered or bulleted lists in
   running prose, semicolon-spliced long sentences, and hollow sound metaphors
   (`quiet`, `silence`) for physical absences.

## How to rescue without losing the science

Work in three mental steps: **lock the invariants → lead with the forest →
trim spreadsheet clutter and check fidelity.**

### 1. Lock the scientific invariants first

Before rewriting a word, list every substantive element that must survive:
- Main finding(s), direction of effects, and any null, mixed, or opposite-sign
  contrasts.
- Essential scope, post-hoc, and physical-regime bounds (e.g., within-region
  vs transfer; which specific variable or **post-hoc combination** establishes
  a claim; local slope *"measured over small changes"*; *"once methane is
  abundant enough to form a cooling haze"*).
- Required citations (`[@key]`), math (`$...$`), figure/table/supplement
  pointers, and spelling variety.

Never drop a distinct substantive limitation or negative contrast to make prose
smoother. **Never add unsupported exclusivity** (`only`, `never`, `solely`),
and **never turn a tiny non-zero difference into unqualified "matched"** (use
`"virtually matched"` or `"essentially no difference"`).

### 2. Lead with the forest, cut spreadsheet clutter, stay concise

- **Put the accurate headline or mechanism in sentence 1.** Never open with
  administrative pass counts or grid setup (`Eighteen of 24 trial cells met
  eligibility...`, `In the factorial sweep...`), and never open or close a
  paragraph with `"Figure 2c compares..."`—state the finding and cite
  `(Fig. 2c)` in parentheses. Keep sentence 1 strictly faithful to *which*
  model or combination establishes the claim (e.g., if only a post-hoc product
  does, say so right in sentence 1).
- **Do not read a table aloud in prose.** When a source stacks parallel metrics
  (raw score + percentage reduction + RMSE + dual bootstrap intervals) or
  multi-element arrays, keep the **primary metric** (with its uncertainty or
  qualitative interval status) and key endpoint magnitudes in prose, and point
  to the cited figure or table for parallel breakdowns and intermediate cells.
  Establish a shared range or horizon once rather than repeating its endpoints
  in every sentence.
- **Default to concise first-person active voice.** Prefer `"We found"`,
  `"We removed"`, `"We checked"`, and `"We re-timed"` over passive voice or
  abstract actors unless passive genuinely serves topic-first clarity. Cut
  redundant category-announcing umbrella sentences (`"We found errors across
  X, Y, and Z."`) and aim to finish **as tight as or shorter than the source**
  unless essential context was missing.
- **Keep sentences crisp and natural.** Aim for direct sentences (roughly
  15–25 words, one clear move each). Break long multi-clause sentences into
  separate sentences rather than leaning on semicolons. Prefer occasional
  parentheses over em-dashes for light asides or brief clarifications. Keep
  clean anchor numbers rather than awkward verbal paraphrases.
- **Convert bold-header lists and 5–10 bullet limitation dumps into connected
  prose.** Group related caveats thematically into 2–3 tight paragraphs rather
  than bullet blocks or `First… Second… Sixth…` enumeration.
- **State findings positively where honest** without turning intervals spanning
  zero into claims of no effect or equality.

### 3. Reader's-eye and fidelity pass

Read your rewrite cold as a colleague from a neighbouring discipline:
- **Forest & concision check:** Can a reader state the paragraph's main point
  after sentence 1? Did you avoid repeating the same condition or caveat twice?
- **Avoid RLHF-sweet and staged AI prose:** Cut announce-then-explain colons
  (`"X shows why Y is so narrow:"`), folksy didactic openers (`"Planets do not
  warm or cool overnight"`), `"bear on"`, `"Crucially,"`, `"genuinely"`,
  `"also mattered"`, stacked `not X, but Y` pivots, and aphoristic closers.
  Keep semicolons and em-dashes rare.
- **Fidelity check:** Re-check every remaining number, sign, regime or post-hoc
  qualifier, math expression, citation key, and British/US spelling against the
  source.

## Register adjustments for a two-page plain-language brief

When the audience is a broad interested reader (journalist, student, scientist
from another field):
- Write tight, connected, active-voice paragraphs—drop bold-lead-in blocks,
  numbered lists, and raw internal claim IDs (`(C01)`, `(C12)`).
- Sound like a careful scientist explaining the puzzle clearly to a curious
  colleague: calm, concrete, and direct, **never** coached to sound warm,
  breezy, or cute.
- Keep concise, tangible anchors rather than raw statistical units (`nats of
  log score`) or dense score intervals, while preserving honest uncertainty
  and real limits. Drop purely administrative housekeeping (like a software
  rerun that changed no results) from the brief prose, noting it in a
  one-line author note if helpful.
- Keep sentences short and uncrowded (avoid 35+ word sentences when merging
  bullets into paragraphs).

## Worked examples

### Example A — Spreadsheet Results → primary metric, active voice, clean anchors

*Before (source pattern):*
> Across the four tested temperature treatments (16, 20, 24 and 28 °C), the
> filtering pipeline removed 112, 134, 189 and 241 corrupted logger records
> (Table S2). Mean metabolic rate rose from 0.41 (95% CI 0.37–0.45) to 0.52
> (0.48–0.56), 0.89 (0.81–0.97) and 1.48 (1.35–1.61) mg O₂ g⁻¹ h⁻¹, while
> log-transformed rates rose by 0.24, 0.77 and 1.28 units and survival fell
> from 98% at 16 °C to 96% at 20 °C, 84% at 24 °C and 51% at 28 °C. Figure 2
> shows the survival and metabolic curves.

*After (rescued):*
> Warming above 20 °C sharply raised metabolic demand and cut survival nearly
> in half (Fig. 2, Table S2). After we removed corrupted logger records across
> the four treatments (Table S2), mean metabolic rate more than tripled from
> 0.41 mg O₂ g⁻¹ h⁻¹ at 16 °C to 1.48 at 28 °C, while survival dropped from
> 98% to 51% (with most of the decline above 20 °C). Parallel log-scale
> contrasts and treatment intervals appear in Table S2.

### Example B — Defensive AI abstract closer → clean scientific prose

*Before:*
> These findings underscore the importance of robust multi-species monitoring
> frameworks across a dynamic landscape, although it should be noted that
> model performance was sensitive to a data-cleaning bug fixed before scoring
> and remains subject to several caveats.

*After:*
> Separating seasonal turnover from site-level detectability depended on
> accounting for camera downtime (ignoring it overstated winter absences at
> high-elevation sites). Because our detections come from two mild winters,
> whether this bias grows under heavy snow remains to be tested.

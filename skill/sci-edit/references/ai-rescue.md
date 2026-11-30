# Rescuing AI-authored scientific prose (`rescue` mode)

Read this file when asked to rewrite, clean up, or polish dense AI-authored
scientific text—including pre-`scrivmark` polish in `research-advisor` Track A/B
or standalone rescue of existing drafts and two-page briefs.

## Why AI drafts tire human readers

AI scientific drafts are usually grammatically sound yet tiring for five
structural reasons:

1. **Wood for the trees.** Paragraphs march sequentially through factorial
   grids, four-element decimal arrays, and internal lab codes (`primary panel`,
   `fitted-end clock`, `processing script`) instead of stating the scientific
   mechanism or punchline first.
2. **Numeral avalanches.** Results paragraphs dump 10–30 values into prose so
   no table cell is left behind, burying the pattern.
3. **Defensive caveat accretion.** Every sentence guards itself against a
   hostile reviewer, or a Limitations block piles up ungrouped edge cases and
   administrative plumbing.
4. **Abstract actors and weak voice.** Procedures, models, or "pipelines" act
   on their own (`A filtering pipeline removes...`, `Re-timing showed...`)
   where direct active voice (`We removed...`, `We re-timed...`) is clearer.
5. **AI rhetorical tics (in clusters).** Denial before the claim (`establishes
   X, not Y`; `it is not X, but Y`), repeated `rather than` / `not only...but
   also` antitheses, announce-then-explain colons (`"X shows why the margin is
   so narrow:"`), padded additive openers (`also mattered`, `also depended`),
   announcing importance (`crucially`, `importantly`, `what matters is`),
   filler intensifiers (`genuinely`), aphoristic closers (`An absence is an
   absence.`), bold-lead-in numbered or bulleted lists in running prose,
   semicolon-spliced long sentences, copulative avoidance (`serves as`,
   `underscores`, `landscape`, `robust`, `-shaped`), and hollow sound metaphors
   (`quiet`, `silence`) for physical absences.

## How to rescue without losing the science

Work in three mental steps: **lock the invariants → lead with the forest →
check flow, voice, and fidelity.**

### 1. Lock the scientific invariants first

Before rewriting a word, list every substantive element that must survive:
- Main finding(s), direction of effects, and any null, mixed, or opposite-sign
  contrasts (e.g., a taxon, region, or sub-period where an effect disappeared
  or reversed).
- Essential scope and physical-regime bounds (e.g., within-region vs transfer;
  local slope *"measured over small changes"*; *"once methane is abundant
  enough to form a cooling haze"*; one-way vs two-way invasion success;
  post-hoc/exploratory status).
- Required citations (`[@key]`), math (`$...$`), figure/table/supplement
  pointers, and spelling variety.

Never drop a distinct substantive limitation or negative contrast to make prose
smoother, and **never add unsupported exclusivity** (`only`, `never`, `solely`)
when summarising tested endpoints.

### 2. Lead with the forest, then anchor cleanly

- **Put the mechanism or headline takeaway in sentence 1.** Never open with the
  grid or analysis setup (`In the factorial parameter sweep...`) and bury the
  scientific explanation in sentence 3. Never open or close a paragraph with
  `"Figure 2c compares..."` or `"Figure 3 shows..."`—state what was found or
  compared and put `(Fig. 2c)` in parentheses.
- **Break out of "wood for trees" recitation.** Do not walk cell-by-cell
  through multi-element decimal arrays (`0.12, 0.24, 0.51 and 0.88`) or
  sub-case parameter grids when the pattern can be stated directly across its
  endpoints (pointing to the figure or table for the full series). Replace or
  briefly orient internal lab labels (`the screening pipeline`, `baseline B2`,
  `primary panel`) with what they actually test scientifically.
- **Default to active voice.** Prefer `"We removed"`, `"We re-timed"`, and
  `"We compared"` over passive constructions or nominalised subjects unless
  passive genuinely serves topic-first clarity.
- **Keep sentences crisp and natural.** Aim for direct sentences (roughly
  15–25 words, one clear move each). Break long multi-clause sentences into
  separate sentences rather than leaning on semicolons. Use occasional
  parentheses (rather than em-dashes) for light asides or brief clarifications.
  Keep clean anchor numbers rather than awkward verbal paraphrases (`"roughly
  half those gains"`), and do not inflate a tight paragraph into padded prose.
- **Prefer connected paragraphs over bold-header lists.** Unless the source is
  genuinely a lookup table or checklist, convert bold-lead-in numbered or
  bulleted items into short, well-linked paragraphs. Group related limitations
  thematically rather than stacking `First… Second… Sixth…` enumeration.
- **State findings positively where honest** without turning intervals spanning
  zero into claims of no effect or equality.

### 3. Reader's-eye and fidelity pass

Read your rewrite cold as a colleague from a neighbouring discipline:
- **Forest check:** Can a reader state the paragraph's one scientific point
  after sentence 1, without wading through parameter grids first?
- **Avoid RLHF-sweet and staged AI prose:** Cut announce-then-explain colons
  (`"X shows why Y is so narrow:"`), folksy didactic openers (`"Planets do not
  warm or cool overnight"`), `"Crucially,"`, `"genuinely"`, `"also mattered"`,
  stacked `not X, but Y` pivots, and aphoristic closers. Keep semicolons and
  em-dashes rare.
- **Fidelity check:** Re-check every remaining number, sign, regime or post-hoc
  qualifier, math expression, citation key, and British/US spelling against the
  source.

## Register adjustments for a two-page plain-language brief

When the audience is a broad interested reader (journalist, student, scientist
from another field):
- Write clear, connected, active-voice paragraphs—avoid bold-lead-in numbered
  lists.
- Sound like a careful scientist explaining the puzzle clearly to a curious
  colleague: calm, concrete, and direct, **never** coached to sound warm,
  breezy, or cute.
- Anchor on tangible physical examples and rounded memorable quantities rather
  than exact six-digit table counts or raw statistical units (`nats of log
  score`), while preserving regime conditions and uncertainty honestly.
- Keep sentences short and uncrowded (watch for 35–50 word sentences sneaking
  in when merging bullet lists into paragraphs).

## Worked examples

### Example A — Wood-for-trees Results → forest first, active voice, clean anchors

*Before (source pattern):*
> Across the four tested temperature treatments (16, 20, 24 and 28 °C), the
> filtering pipeline removed 112, 134, 189 and 241 corrupted logger records
> (Table S2). Mean metabolic rate rose across the four temperatures from 0.41
> to 0.52, 0.89 and 1.48 mg O₂ g⁻¹ h⁻¹, while survival fell from 98% to 96%,
> 84% and 51% across the same sequence. Figure 2 shows the survival and
> metabolic curves.

*After (rescued):*
> Warming above 20 °C sharply raised metabolic demand and cut survival nearly
> in half (Fig. 2, Table S2). After we removed corrupted logger records across
> the four treatments (Table S2), mean metabolic rate more than tripled from
> 0.41 mg O₂ g⁻¹ h⁻¹ at 16 °C to 1.48 at 28 °C, while survival dropped from
> 98% to 51% (with most of the decline occurring above 20 °C).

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

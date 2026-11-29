# Rescuing AI-authored scientific prose (`rescue` mode)

Read this file when asked to rewrite, clean up, or polish dense AI-authored
scientific text—including pre-`scrivmark` polish in `research-advisor` Track A/B
or standalone rescue of existing drafts and two-page briefs.

## Why AI drafts tire human readers

AI scientific drafts are usually grammatically sound yet tiring for five
structural reasons:

1. **Numeral avalanches.** Results paragraphs pack 10–30 values into prose so no
   figure is left behind, burying the pattern.
2. **Defensive caveat accretion.** Every sentence guards itself against a
   hostile reviewer, or a Limitations block piles up ungrouped edge cases and
   administrative plumbing (e.g., repaired parsing bugs in an abstract).
3. **Private project dialect.** Internal shorthand (`primary bird panel`,
   `conventional-model contrast`, `the step, the rises`, `model of (e)`)
   assumes the reader already knows the analysis scripts.
4. **Analysis order instead of argument order.** Paragraphs open with factorial
   grids, data splits, or figure labels (`Figure 2c compares...`) instead of
   the finding.
5. **AI rhetorical tics (in clusters).** Denial before the claim (`establishes
   X, not Y`; `it is not X, but Y`), repeated `rather than` / `not only...but
   also` antitheses, padded additive openers (`also mattered`, `also depended`),
   announcing importance (`crucially`, `importantly`, `what matters is`),
   filler intensifiers (`genuinely`), abstractions as actors (`the record
   holds`), aphoristic paragraph closers (`An absence is an absence.`),
   bold-lead-in numbered or bulleted lists in running prose, semicolon-spliced
   long sentences, copulative avoidance (`serves as`, `underscores`,
   `landscape`, `robust`, `-shaped`), and hollow sound metaphors (`quiet`,
   `silence`) for physical absences.

## How to rescue without losing the science

Work in three mental steps: **lock the invariants → rebuild for the reader →
check flow, fidelity, and tells.**

### 1. Lock the scientific invariants first

Before rewriting a word, list every substantive element that must survive:
- Main finding(s), direction of effects, and any null, mixed, or opposite-sign
  contrasts (e.g., a taxon, region, or sub-period where an effect disappeared
  or reversed).
- Essential scope and physical-regime bounds (e.g., within-region vs transfer;
  local slope *"measured over small changes"*; *"once methane is abundant
  enough to form a cooling haze"*; one-way vs two-way invasion success;
  exploratory/post-hoc status).
- Required citations (`[@key]`), math (`$...$`), figure/table/supplement
  pointers, and spelling variety.

Never drop a distinct substantive limitation or negative contrast to make prose
smoother, and **never add unsupported exclusivity** (`only`, `never`, `solely`)
when summarising tested endpoints. If granular secondary numbers clog a
sentence, let the cited figure, table, or supplement carry them while keeping
the pattern clear in words.

### 2. Rebuild each unit around the reader

- **Lead with the finding, not the design or the figure.** Open paragraphs with
  the pattern or contrast, not the factorial grid. Never open or close a
  paragraph with `"Figure 2c compares..."` or `"Figure 3 shows..."`—state what
  was compared or found in words and put `(figure 2c)` in parentheses.
- **Keep sentence flow ahead of mechanical numeral-cutting.** Aim for crisp,
  direct sentences (roughly 15–25 words, one clear move each). Break long
  multi-clause sentences into separate sentences rather than leaning on
  semicolons or parenthetical em-dashes. Keep the anchor numbers that make the
  magnitude concrete rather than replacing two clear figures with an awkward
  verbal paraphrase (`"roughly half those gains"`), and avoid inflating a tight
  paragraph into a padded wall of text.
- **Ground private terms on first use, or use plain words.** Translate internal
  labels (`development prediction` → `within-region prediction`; `target-only`
  → `single-species network`) and explain symbols (`f`, the fraction of acetate
  recycled) where they appear. Keep one consistent name for each thing.
- **Prefer connected paragraphs over bold-header lists.** Unless the source is
  genuinely a lookup table or checklist, convert bold-lead-in numbered or
  bulleted items into short, well-linked paragraphs. Group related limitations
  thematically rather than stacking `First… Second… Sixth…` enumeration.
- **Use literal phrasing.** Prefer concrete, positive statements where honest
  (without turning intervals spanning zero into claims of no effect or
  equality).

### 3. Step back from the trees (final pass)

Read your rewrite cold as a colleague from a neighbouring discipline:
- **Reader's-eye check:** Does any shorthand (`the step, the rises`, `model of
  (e)`, `fitted-end clock`) leave a reader guessing? Orient it briefly in plain
  words (or flag it in a short author note if its definition sits earlier in
  the paper).
- **Avoid RLHF-sweet prose:** Cut folksy didactic openers (`"Planets do not
  warm or cool overnight"`), chirpy pop-science flourishes, `"Crucially,"`,
  `"genuinely"`, `"also mattered"`, stacked `not X, but Y` pivots, and
  aphoristic closers. Keep em-dashes and semicolons sparse.
- **Fidelity check:** Re-check every remaining number, sign, regime qualifier,
  math expression, citation key, and British/US spelling against the source.

## Register adjustments for a two-page plain-language brief

When the audience is a broad interested reader (journalist, student, scientist
from another field):
- Write clear, connected, plain-language paragraphs—avoid bold-lead-in bullet
  blocks.
- Sound like a careful scientist explaining the puzzle clearly to a curious
  colleague—calm, concrete, and direct, **never** coached to sound breezy or
  cute.
- Translate technical units and jargon into tangible meaning (`nats of log
  score` → anchor on concrete effect size like a 9% shift in wait time or
  one-seventh of the timing baseline; `281.5 K` → `about 8 °C`; `e-fold` →
  `nearly threefold increase`) while preserving regime conditions in plain
  words (`"once enough methane builds up to form a cooling haze"`).
- Keep sentences short and uncrowded (watch for 35–50 word sentences sneaking
  in when merging bullets into prose).

## Worked examples

### Example A — Dense Results paragraph (numeral avalanche → balanced anchors + crisp sentences)

*Before:*
> Vascular plants can be older if early fossils were scarcer, or recognisable
> later. At a steady recording rate, the 95% older limit on their body record
> is about 429 Ma, or 432–434 Ma if the finds are counted as fewer independent
> places. A retrospective scenario that halves the earlier rate reaches only
> 431.0 Ma. Dates of 444–452 Ma fit if such fossils were found 8 to 12 times
> less often before the oldest find than after it (2.4 to 4.5 times if counted
> cautiously), or at a steady rate if recognisable bodies appeared at least
> 15–23 million years after the ancestor.

*After:*
> Vascular plants could have lived long before their oldest body fossil only if
> early members were rarely found or became recognisable millions of years
> later. Under a steady finding rate, the body record extends back to at most
> about 429 Ma, or 432–434 Ma under cautious site counts (Table 2). Reconciling
> the record with molecular-clock dates of 444–452 Ma therefore requires early
> fossils to have been found roughly 8–12 times less often than later ones
> (2.4–4.5 times under cautious counts), or a delay of 15–23 million years
> before recognisable bodies evolved (Table 2).

### Example B — Defensive AI abstract closer → clean scientific prose

*Before:*
> These findings underscore the importance of robust multi-species monitoring
> frameworks across a dynamic landscape, although it should be noted that
> model performance was sensitive to a data-cleaning bug fixed before scoring
> and remains subject to several caveats.

*After:*
> Separating seasonal turnover from site-level detectability depended on
> accounting for camera downtime; ignoring it overstated winter absences at
> high-elevation sites. Because detections come from two mild winters, whether
> this bias grows under heavy snow remains to be tested.

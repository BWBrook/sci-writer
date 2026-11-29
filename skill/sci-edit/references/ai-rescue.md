# Rescuing AI-authored scientific prose (`rescue` mode)

Read this file when asked to rewrite, clean up, or polish dense AI-authored
scientific text—including pre-`scrivmark` polish in `research-advisor` Track A/B
or standalone rescue of existing drafts and two-page briefs.

## Why AI drafts tire human readers

AI scientific drafts are usually grammatically sound and free of student wordiness
("due to the fact that"), yet unpleasant to read for five structural reasons:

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
5. **AI rhetorical tics (in clusters).** Denial before the claim (`X is not Y;
   it is Z`), repeated `rather than` / `not only...but also` antitheses,
   announcing importance (`what matters is`, `importantly`), abstractions as
   actors (`the record holds`, `the limit points to`), aphoristic paragraph
   closers (`An absence is an absence.`), bold-label bullet blocks in running
   prose, copulative avoidance (`serves as`, `underscores`, `landscape`,
   `robust`, `-shaped`), and hollow sound metaphors (`quiet`, `silence`) for
   physical absences.

## How to rescue without losing the science

Work in three mental steps: **extract the invariants → rebuild the paragraph →
strip tics and verify.**

### 1. Lock the scientific invariants first

Before rewriting a word, identify every substantive element that must survive:
- Main finding(s), direction of effects, and any null or opposite-sign contrasts
  (e.g., a taxon or sub-period where the effect disappeared or reversed).
- Essential scope bounds and material qualifications (e.g., within-region vs
  transfer; exploratory/post-hoc status; observation vs physical process).
- Required citations (`[@key]`), math (`$...$`), figure/table/supplement
  pointers, and spelling variety.

Never drop a distinct substantive limitation or negative contrast to make the
prose smoother. If a secondary breakdown clogs a sentence, move its granular
numbers out of prose by pointing cleanly to the cited figure, table, or
supporting information—keep the pattern in words.

### 2. Rebuild each unit around the reader

- **Lead with the finding or point.** Open paragraphs with the pattern,
  contrast, or governing question—not the factorial design or figure number.
- **Keep only the numbers that carry the inference.** In Results, aim for the
  one to three anchoring values a reader needs to grasp the magnitude and
  uncertainty (treat an estimate and its interval as one value). Let the cited
  figure, table, or supplement carry the rest. (Methods keep exact procedural
  numbers.)
- **Ground private terms on first use, or use plain words.** Translate internal
  labels (`development prediction` → `within-region prediction`; `target-only`
  → `matched single-species network`) and explain symbols (`f`, the fraction of
  acetate recycled) when they appear. Keep one consistent name for each thing.
- **Group caveats cleanly.** In a Limitations/Conditions passage, cluster
  related assumptions (e.g., fossil-count assumptions, geographic scope,
  post-hoc exploration, sampling bias) into crisp sentences or short paragraphs
  so each limitation is legible rather than stacked in 45-word run-ons. Keep
  material qualifiers beside the claims they govern; move purely procedural
  housekeeping (like a pre-scoring parsing fix) out of an abstract's close.
- **Use literal phrasing.** Prefer plain, concrete words over metaphor, and
  state findings positively where honest (without turning an inconclusive
  result into a claim of no difference).

### 3. Moderate AI tells on a final pass

Check your own rewrite before returning it:
- Cut repeated `not X, but Y` / `rather than` pivots, throat-clearing openers,
  stacked triads, and aphoristic one-line closers.
- Keep em-dashes sparse (0–1 per short passage); use commas, parentheses, or
  two clean sentences instead.
- Check every number, sign, scope bound, math expression, citation key, and
  British/US spelling against the source.

## Register adjustments for a two-page plain-language brief

When the audience is a broad interested reader (journalist, student, scientist
from another field):
- Convert slide-like bold-header numbered catalogues into short, connected
  paragraphs (or crisp plain subheads) that flow as an explanation.
- Assume no specialist jargon: translate terms like `haze-cooling branch`,
  `e-fold`, `disturbance runs`, or Kelvin temperatures into concrete physical
  sense (e.g., `nearly threefold increase in hydrogen supply`, `around 8 °C`).
- Keep only a few memorable, rounded numbers that anchor the trade-off; drop
  parameter grids and secondary sub-cases.
- Keep the tone calm, concrete, and genuinely interesting—no hype, no forced
  analogies, no dumbing down of the core trade-off.

## Worked examples

### Example A — Dense Results paragraph (numeral avalanche → pattern + anchors)

*Before (source pattern):*
> Vascular plants can be older if early fossils were scarcer, or recognisable
> later. At a steady recording rate, the 95% older limit on their body record
> is about 429 Ma, or 432–434 Ma if the finds are counted as fewer independent
> places. A retrospective scenario that halves the earlier rate reaches only
> 431.0 Ma. Dates of 444–452 Ma fit if such fossils were found 8 to 12 times
> less often before the oldest find than after it (2.4 to 4.5 times if counted
> cautiously), or at a steady rate if recognisable bodies appeared at least
> 15–23 million years after the ancestor.

*After (rescued):*
> Vascular plants could have lived long before their oldest body fossil only if
> early members were rarely found or became recognisable millions of years
> later. If early fossils turned up at the same steady pace seen after their
> first appearance, the body record would extend at most a few million years
> further back (to around 429 Ma, or 432–434 Ma under cautious site counts;
> Table 2). Reconciling the record with molecular-clock dates 15–25 million
> years older (444–452 Ma) therefore requires early vascular plants to have
> been found roughly an order of magnitude less often than their descendants—or
> a comparably long delay before recognisable bodies evolved (Table 2).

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

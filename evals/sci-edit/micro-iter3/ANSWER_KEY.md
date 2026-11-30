# Iteration 3 micro-snippet answer key (`evals/sci-edit/micro-iter3/`)

Five single-paragraph (or tight two-paragraph) real AI-accreted excerpts harvested from the four public `BWBrook` repositories requested by Barry (CC BY-SA 4.0), each paired with a neutral one-sentence paper context to eliminate artificial snippet amnesia while isolating genuine "wood for trees" rescue quality.

## `m06` — `m06-insurance-amplitude.md` (`insurance_hypothesis@8352232`, `L134`)
- **Context:** Stochastic Ricker competition model testing whether sharing a common environment buffers total-abundance variability (`R` = ratio of shared-to-independent mean squared CV; `R < 1` buffers, `R > 1` amplifies; `SD` = environmental innovation SD).
- **Hard invariants:**
  1. As environmental fluctuations grow (`SD` 0.1 to 1.3), the buffering advantage of shared exposure declines steeply in balanced 4-species communities (ratio rising from ~0.017 to ~0.96, confirmed by the independent-seed grid; Fig. 2A).
  2. Higher richness accelerates this loss: in balanced 8-species communities, the ratio crosses 1 to 1.55 (1.52–1.58) at `SD = 1.0` (sharing the environment becomes destabilising), whereas 2-species communities reach only 0.55.
  3. Matched aligned communities remain amplified across amplitudes (though falling from 3.19 to 2.31), and opposing signs still outperform aligned responses under shared exposure (about 190× lower mean squared CV at `SD = 0.1`, narrowing to 2.4× at `SD = 1.3`).
  4. Keep `(Fig. 2A)` and British spelling (`destabilising`).

## `m07` — `m07-species-richness-horizon.md` (`SpeciesRichness@53ae43d`, `L126–128`)
- **Context:** Forecasting additional species discovered when a biological survey is extended by a multiple `t` (`0.25×` to `2×` initial sample size) across 14,736 Ecological Register test cases from held-out references, comparing calibrated singleton shrinkage against Shen–Chao–Lin and smoothed Good–Toulmin baselines.
- **Hard invariants:**
  1. Overall across the 14,736 cases, calibrated singleton shrinkage cut reference-balanced normalised loss by 16.3% (12.0–20.4%) relative to Shen–Chao–Lin and 33.0% (28.2–37.4%) relative to smoothed Good–Toulmin, achieving lower RMSE (2.78 vs 3.40 and 4.00 species; `@fig-discovery`, Table S1).
  2. The gain over Shen–Chao–Lin grew steeply with horizon `t` — negligible at `t = 0.25` (−0.02%) up to 42.6% at `t = 2` (median realised discoveries 1 to 4 species).
  3. Calibrated shrinkage showed a modest negative bias (underprediction, −0.21 to −0.58 species) and kept severe-overprediction rates below the prespecified 5% ceiling across all horizons (rising from 0% to 3.08% at `t = 2`).
  4. Preserve `@fig-discovery`, `Table S1`, and `$t$`. Do NOT turn the −0.02% at `t = 0.25` into a claim of "worse" or "identical" — it is negligible/virtually no difference.

## `m08` — `m08-eprp-triton.md` (`eprp@913fbd4`, `L162–169`)
- **Context:** Audit of shared palaeobiology databases and software; this paragraph reports duplicate rows in the 2023 Triton planktonic foraminifera database (`@fenton2021TritonSpecieslevelDatabase`) and how conservative deduplication affects a downstream palaeolatitude analysis.
- **Hard invariants:**
  1. The 2023 Triton update contains 28,832 excess (duplicate) rows under the specified key (Supplement S2); conservatively removing lower-priority-source rows from cross-source groups with recorded depth removes 16,260 rows.
  2. In a downstream lineage-mean absolute palaeolatitude analysis, removing those rows altered 1,388 of 2,267 comparable bin means (Fig. 2C), shifting 411 of them by at least 1°, and changed lineage-pair classifications in 1–8 of 491 pairs across four rules.
  3. Preserve `[@fenton2021TritonSpecieslevelDatabase]`, `(Supplement S2)`, and `(Fig. 2C)`. Keep original US/UK spelling consistent (`paleolatitude` in source, or note if normalised consistently).

## `m09` — `m09-silurian-rock-area.md` (`silurian_plants@b0c7467`, `L319–330`; `{.Cxx}` stripped)
- **Context:** Testing whether lower preserved non-marine rock area in North America or a lower share of palynological studies reporting trilete spores before the oldest vascular-plant body fossil (426.7 Ma) can explain why older ancestors (444–452 Ma) left no body fossils.
- **Hard invariants:**
  1. Before the oldest find, North American non-marine rock area was ~3.2–3.5× lower, trilete-spore study share ~5.1–7.1× lower, and their post-hoc stage-by-stage product ~22–30× lower — large enough in principle to account for the pre-426.7 Ma gap with zero delay across all four reviewed counts (electronic supplementary material, S5.8 and S5.10).
  2. Crucially, however, rock area (and the product) fails a late-Silurian check: if finding tracked rock area, the reviewed inventory would expect only 0.45 finds in the Gorstian–Pridoli, where at least 13 of the 48 finds actually occur (a shortfall persisting across every occurrence inventory and an independent compilation).
  3. The spore share alone also predicts too few late-Silurian finds in the two literature-augmented inventories, while on database-backed finds its verdict depends on the fossils' ages (electronic supplementary material, S5.12).
  4. Preserve the post-hoc disclosure (`chosen after seeing both`), and references to `electronic supplementary material, S5.8 and S5.10` and `S5.12`.

## `m10` — `m10-eprp-brief.md` (`eprp@913fbd4`, `brief.md L27–39`; `{.Cxx}` stripped)
- **Context:** "What we found" section of a two-page plain-language brief summarising what AI agents uncovered when auditing shared fossil databases, analysis packages, and published spreadsheets.
- **Audience:** Broad interested lay reader.
- **Hard invariants:**
  1. Preserve all four concrete failure modes with accurate, un-exaggerated examples:
     - Missing deposited records (~1 in 5 of ~369,000 mollusk records from a recent study's file were absent from the public Paleobiology Database on 23 October 2026).
     - Shifting / inconsistent ages (460 time intervals changed their most common starting age between database downloads; >4,100 of ~56,400 microfossil ages differed by >10,000 years from their own reference points).
     - Software bugs (one package miscalculated ages for nearly half of ~8,300 test points by up to 3 million years; another sorted numbers alphabetically as text so a difference of 100 slipped past a threshold of 5).
     - Failed recomputations (a printed probability of ~1 in 3,000 trillion is actually ~1 in 3, or 0.316, under the described test; two published spreadsheets differed from source files in 2,967 and 220 rows).
  2. Drop the bold-header numbered slide-list layout in favour of clear, active, connected paragraphs without RLHF-sweet hype or hollow metaphors.

# Iteration 4 micro-snippet answer key (`evals/sci-edit/micro-iter4/`)

Eight real AI-accreted excerpts (86–148 words each) from six public `BWBrook` repositories (CC BY-SA 4.0), covering Results (4), Discussion/Limitations (2), and two-page Briefs (2). Each pairs with a one-sentence neutral context.

## `m11` — `m11-species-richness-rmse.md` (`SpeciesRichness@53ae43d`, `L114–116`)
- **Invariants:**
  1. Across 268 common-support test inventories, full EcoStack lowered RMSE by 18.9% relative to ACE (14.43 vs 17.79 species; paired difference −3.36 species, both inventory and source-reference 95% intervals clearly below zero; `@fig-high-effort`), yet absolute error remained substantial beside a median endpoint of 19 species (`Table S1`).
  2. The advantage persisted on the stricter subset of 126 inventories whose source references were absent from model development (RMSE 14.45 vs 18.59, difference −4.14 species, both intervals below zero).
  3. Keep the scope qualification: this tests robustness to unseen source references within the Ecological Register, not external programme validation. Keep `@fig-high-effort` and `Table S1`.

## `m12` — `m12-insurance-onset.md` (`insurance_hypothesis@8352232`, `L140`)
- **Invariants:**
  1. All 23 parameter settings eligible under the prespecified small-fluctuation rule (out of 27 tested, including 22 new combinations plus the independent-seed repeat of the focal setting) passed both acceptance criteria (`Fig. 3C`; `Supporting information`).
  2. At innovation SD 0.1, simulated ratios fell within ~3.5% of the second-order prediction (0.965–1.015× across `$c$` from 0.52 to 7.14), and doubling innovation SD raised the ratio by 3.50–3.98× (close to the predicted factor of 4).
  3. The approximation over-predicts once the ratio is no longer small (e.g., 0.414 predicted vs 0.320 simulated in the focal community at SD 0.5). Keep `$c$`, `Fig. 3C`, `Supporting information`.

## `m13` — `m13-insurance-discussion.md` (`insurance_hypothesis@8352232`, `L174`)
- **Invariants:**
  1. Opposing responses still lower variability relative to aligned responses under shared exposure (even when shared exposure adds little extra buffering), separating the benefit of response direction from the benefit of environmental correlation.
  2. Natural communities typically covary positively (`[@houlahan2007CompensatoryDynamicsAre]`), and our results add that negative aggregate covariance (or low synchrony) does not establish that shared environmental fluctuations stabilise a community.
  3. Negative covariance persists even during reversals because some population fluctuations still offset one another; synchrony metrics describe that accounting without isolating the underlying process (`[@loreau2008SpeciesSynchronyIts; @loreau2013BiodiversityEcosystemStability]`).
  4. Preserve all three citation keys and British spelling (`stabilises`, `stabilise`), and eliminate the duplicate sentence saying `"negative covariance does not establish..."` twice in a row.

## `m14` — `m14-eprp-nsb.md` (`eprp@913fbd4`, `L171–177`)
- **Invariants:**
  1. In the Neptune Sandbox Berlin (NSB) database (`[@renaudie2020NsbNeptuneSandbox]`, 61,862 sample records), we recomputed sample ages by linear interpolation between each drill hole's depth–age tie points (taking the first age at shared depths).
  2. Among 56,387 samples with both stored and recomputed ages, 4,111 samples across 56 holes differed by >0.01 Myr (`Fig. 2D`), and using the last age at shared depths removed only 8 of those discrepancies.
  3. Preserve the practical consequence: analyses using stored ages and those recomputing ages from tie points work from different numbers. Keep `[@renaudie2020NsbNeptuneSandbox]` and `(Fig. 2D)`.

## `m15` — `m15-silurian-inventories.md` (`silurian_plants@b0c7467`, `L343–355`)
- **Invariants:**
  1. Locality counts depend strongly on how the fossil record was assembled: restoring broadly dated Early Devonian collections and counting only database-backed localities leaves 5–7 of 59 finds in the late Silurian (Gorstian–Pridoli), below the 12.6 predicted by steady finding (one-sided lower-tail *p* = 0.0076–0.047, counting against the steady later rate assumed in `(*d*)–(*f*)`).
  2. Keep the caveats: a two-sided test rejects at 5–6 finds but retains steady finding at 7, and the interval was chosen after seeing the ages.
  3. The other three inventories each admit a locality count compatible with steady finding (*p* up to 0.42–0.98). As upper exponential benchmarks, the 59 finds allow finding to rise up to ~34-fold (33.9-fold) by locality and age, or ~18-fold by region–stage cell (`electronic supplementary material, S5.12 and table S20`).

## `m16` — `m16-dsdm-limitations.md` (`dSDM@3b774ae`, `L161–172`)
- **Invariants:**
  1. Convert the 10-bullet slide list into concise, grouped connected prose without losing any substantive group of limitations:
     - *Inputs & architecture:* tabular climate/habitat summaries only (spatial context/imagery may transfer better, `[@deneu2021]`); bird single-species network inherited an architecture chosen for fine-tuning (`[@cawley2010]`); larger auxiliary pools added records and species together.
     - *Design & inference scope:* shared geography/taxa/auxiliaries make summaries descriptive; several diagnostics (extent rescoring, target-only averaging, survey-only evaluation) were post hoc; mainland-to-Tasmania transfer was near chance so bird regions carry the transfer test; cannot separate niche structure, recording processes, and optimisation effects such as feature distortion (`[@kumar2022]`).
     - *Observation & metric bounds:* background cells and camera nondetections are not ecological absences; recording richness conflates effort, community richness, and environment; absolute AUCs across development and geographic assessments are not directly comparable as transfer loss.
  2. Preserve all three citations (`[@deneu2021]`, `[@cawley2010]`, `[@kumar2022]`) and British spelling (`optimisation`).

## `m17` — `m17-transit-brief-results.md` (`transit-forecast-audit@c0fee43`, `brief.md L29–33`)
- **Audience:** Broad interested lay reader (two-page plain-language brief).
- **Invariants:**
  1. Drop the bold-header blocks and raw claim IDs (`C062`, `C052`, `C063`, `C043`, `C046`) into concise, connected, active-voice prose.
  2. Earlier 2022 catalogue predictions also stayed within 37 minutes for all 128 measurable planets up to four years later — noting this reflects measurable transits, not a catalogue-wide failure guarantee.
  3. Combined uncertainty ranges fell short of their 95% label (~91%), depending on both forecast and measurement uncertainty descriptions and which timings were accepted (so it does not prove catalogue uncertainties alone are too narrow).
  4. Widening ranges (~1.7×) via the learned correction gave an inconclusive overall score change (95% interval spanning substantial benefit and harm), improved scores for only 40 of 151 planets, drew most of its average gain from HR 858 b, and still failed to contain HR 858 b's transits.

## `m18` — `m18-transit-brief-limits.md` (`transit-forecast-audit@c0fee43`, `brief.md L47–51`)
- **Audience:** Broad interested lay reader (two-page plain-language brief).
- **Invariants:**
  1. Drop the bold-header bullets and raw claim IDs (`C046`, `C044`, `C045`) into concise, connected, active-voice prose.
  2. Preserve the real limits: single locked test of one catalogue edition and one TESS observing season with one major miss; scoring requires a measurable transit (we measured 70% of predicted opportunities, and 92% when TESS was watching at the predicted time, so badly off-schedule or poorly observed transits can be missed); independent checks re-analysed the same TESS light curves with no new telescope or pixel-level checks; exploratory multi-planet subset was too small to inform.
  3. Handle the administrative rerun note (`One measurement run was repeated...`) cleanly — either omit from lay brief prose (noting in author note) or keep as one crisp clause without letting a housekeeping note dominate the closing.

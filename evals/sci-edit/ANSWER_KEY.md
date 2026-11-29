# Answer key and factual invariants (`evals/sci-edit/`)

Source provenance, target defects, hard factual invariants, and decoys for each snippet.
Snippets 01–05 are real excerpts from public `BWBrook` repositories (CC BY-SA 4.0). Snippets 06–08 are synthetic ecological passages written for this suite; their claims and citations (`[@mackenzie2002]`, `[@royle2008]`, `[@smith2021]`) are test fixtures.

---

## 01 — `01-dsdm-results.md` (Rescue mode: AI Results numeral avalanche)

- **Source:** `BWBrook/dSDM@3b774ae430101aa853d4d45b3c401c160aefd715`, `manuscript/text/main.md` (`L120–122`, verbatim).
- **Primary defects:** 27 numerals in ~175 words; primary findings mixed with secondary diagnostics at equal weight; private shorthand (`development prediction`, `primary bird panel`, `conventional-model contrast`, `frozen encoder's mean contrast`).
- **Hard factual invariants (must survive):**
  1. Multi-species pretraining improved within-region (*development*) discrimination for mainland mammals and birds, **not** for Tasmanian mammals (where fine-tuning trailed both target-only networks and conventional models).
  2. Never claim or imply gains in *new/withheld regions* (these results are within training regions only).
  3. On the primary bird panel, the pretraining gain grew when target data were subsampled to a quarter, though even quarter-data fits remained well-sampled (median ~2,800 presence cells per fold); among the least-recorded third of species, fine-tuning beat target-only networks modestly but barely edged out conventional models.
  4. Keep `(Fig. 2)` and `(Supporting information)` (or equivalent pointer to Supporting information for full values).
  5. Do not invent numbers, tables, or claims not in the source.
- **Target improvement:** Substantially lower numeral density by pushing secondary numbers to Fig. 2 / Supporting information, clarify what "development" and "target-only" mean in plain ecological terms, and put the main contrast first.

---

## 02 — `02-haze-results.md` (Rescue mode: AI Results parameter sprawl + math)

- **Source:** `BWBrook/terra_prisca@4a2b93aaa1d834cdcde33e7c59b33339a4851b3c`, `models/haze_world/paper/products/text/main.md` (`L321–337`, verbatim).
- **Primary defects:** Opens with the factorial grid (`fixed and methane-feedback chemistries, three recycling fractions...`) instead of the finding; undefined symbol `f` before explanation; 16 numerals in 147 words; figure-led closing sentence (`Figure 2*c* compares...`).
- **Hard factual invariants (must survive):**
  1. Of 42 exact temperature-holding states found, 6 are unstable even under an instantaneous climate response (all at low methane, where added methane warms rather than cools); the remaining 36 lose stability once climate response time reaches 0.06–7.08 years (or "within about 7 years").
  2. Raising acetate recycling (`f`) from 0 to 0.5 increases the reference stability margin from 0.15 to ~1.1 years (and narrows the methane-yield contrast between the two microbial pathways).
  3. At the reference state (`f = 0`), weak damping (oscillation period ~120 yr, decay time ~4,850 yr) explains why a 0.15-year thermal lag triggers instability, matching `$P_{\mathrm{osc}}^2/(2\pi^2 t_d)$`.
  4. **Markup invariant:** Keep LaTeX math (`$P_{\mathrm{osc}}^2/(2\pi^2 t_d)$`, `$P_{\mathrm{osc}}$`, `$t_d$` if retained) valid and uncorrupted; keep references to figure 3*a*, ESM, and figure 2*c* (reframed around the finding rather than figure-led).

---

## 03 — `03-silurian-conditions.md` (Rescue mode: AI Discussion defensive caveat pile-up)

- **Source:** `BWBrook/silurian_plants@b0c74672801a02a15e0bfdfaaef78b3358ba5ad5`, `studies/f3/manuscript/text/main.md` (`L524–530`, verbatim).
- **Primary defects:** Dense 215-word wall of text; private shorthand (`the step, the rises, the combined measure`, `model of (*e*)`); 45-word semicolon run-on sentence; defensive piling-on rather than grouped, readable limitations.
- **Hard factual invariants (must survive):**
  1. Preserve the core substantive limitations without dropping any distinct failure mode:
     - Body-fossil limits depend on the unknown number of independent finds, assumed finding-rate history, age-range accuracy, crown-group membership of the oldest finds, and any delay before recognisable bodies evolved.
     - Spore limits come from a single polar basin (assuming indigenous Llandovery spores and comparable reporting across ages).
     - Exploratory / post-hoc tests (chosen after seeing the data) lack calibrated confidence levels, and the land-plant body comparison spans different producers and body forms than the spores.
     - Targeted collecting and Silurian-focused literature review may inflate late-Silurian counts compared with database-backed counts (`electronic supplementary material, S5.12`), with the full list in `electronic supplementary material, table S19`.
  2. Do not soften substantive caveats into vague hand-waving, and do not invent new numerical values.
  3. Keep British spelling (`recognisable`).

---

## 04 — `04-dwarf-nova-abstract.md` (Rescue mode: AI Abstract audit-log)

- **Source:** `BWBrook/dwarf-nova-memory@75a3289ab28fdec8ec3c202e755d1631b751be01`, `manuscript/text/main.md` (`L7–21`; Pandoc `{.Cxx}` claim-binding spans removed to match Track A/B drafting stage).
- **Primary defects:** Audit-log cadence; unnecessary statistical plumbing and defensive detail crowding out broader meaning; closes on a repaired data-parsing bug (`A data-parsing error was repaired...`); lacks a clean take-home / general context close.
- **Hard factual invariants (must survive):**
  1. Subject: SS Cygni (a dwarf nova), tested on a century of AAVSO amateur observations (models fitted to 1910–1959, frozen/preregistered, tested on 1960–2017).
  2. Main result: adding outburst duration improved preregistered forecasts of the next quiet interval / onset (log score +0.0165 nats per forecast, 90% CI 0.0049–0.0281, 441 forecasts — or accurately rounded without distorting the CI).
  3. Material qualification (must NOT be dropped!): gains were smaller with intervals spanning zero in the 1993–2017 sub-period and under alternative outburst-timing/classification rules; none of ten other dwarf novae met frozen pre-1990 data rules; and forecasts are scored against light-curve-derived onsets (so linking them to physical disc onsets requires accounting for observation/timing artefacts).
  4. Do **not** overclaim physical mechanism or invent broader findings; removing or demoting the repaired data-parsing bug from the Abstract's closing punchline is desirable (or flag it as non-abstract material).
  5. Keep British spelling (`disc`, `analysed` if used).

---

## 05 — `05-haze-brief.md` (Rescue mode: AI Two-page Brief for a broad reader)

- **Source:** `BWBrook/terra_prisca@4a2b93aaa1d834cdcde33e7c59b33339a4851b3c`, `models/haze_world/paper/products/text/brief.md` (`L41–63`; Pandoc `{.Cxx}` claim-binding spans removed).
- **Audience:** Broad interested reader (journalist, student, scientist from another field).
- **Primary defects:** Heavy bold-header numbered catalogue; technical jargon (`haze-cooling branch`, `281.5 K`, `0.07 to 0.31 K per e-fold (2.7-fold step) of supply`, `disturbance runs`, `biomass exported`); 14 numerals across three items.
- **Hard factual invariants (must survive):**
  1. Two microbe groups compete for hydrogen: methanogens make methane (producing a cooling haze above a temperature switch near 281.5 K / ~8 °C) and acetogens divert hydrogen into acetate. Together they can hold temperature steady only if some diverted hydrogen stays out of methane permanently.
  2. Exact temperature control is fragile to slow climate response: reference states destabilise once climate lags exceed a fraction of a year to ~1 year (and every stable exact state in the original survey broke down within ~7 years; extreme recycling buys ~30 years only across a tiny ~5% supply window). Past the limit, temperature swings widely or microbes crash.
  3. Allowing temperature to drift slightly with hydrogen supply (via acetate self-inhibition or habitat temperature differences) dramatically extends stability — tolerating 30-year climate lags and, with varied habitats, even centuries.
  4. Do **not** introduce hype, unsupported metaphors, or contradict the trade-off between precision and durability.

---

## 06 — `06-student-camera-trap.md` (Review mode: student Methods + Results + Table)

- **Mode:** `review` (report findings with concrete revisions; do **not** silently rewrite the file or alter scientific claims).
- **Planted faults (must catch):**
  1. **[CRITICAL] Sample-size mismatch:** Methods states 48 stations (24 + 24); Results says `46 stations`.
  2. **[CRITICAL] Arithmetic / table mismatch:** Results reports 19 of 24 as `75%`; Table 1 correctly gives `79%` (`19/24 = 79.2%`).
  3. **[CRITICAL or MAJOR] Banana-Rule term drift:** Methods defines `closed-canopy sites`; Results renames them `denser forest plots` (twice).
  4. **[MAJOR] Undefined acronym:** `RAI` appears in Results without definition.
  5. **[MAJOR] Buried predicate:** `A hierarchical occupancy model, accounting for imperfect detection across three wet-season sampling periods and site-level variation in road distance, elevation, and understorey cover, was fitted...` (~22 words between subject and verb).
  6. **[MAJOR] Actor-hiding passive + smothered verb:** `An analysis of detection histories was performed` → `We analysed detection histories`; `It was found that` → state the finding directly (or `We found that`).
  7. **[MINOR] Clutter:** `In order to` → `To`; `Due to the fact that` → `Because`; `It is worth noting that` → delete.
  8. **[Content note / Section check] Overclaim & interpretation in Results:** `proving that canopy cover controls devil abundance across the landscape` overclaims causation from detection/occupancy data (and slips interpretation into Results). Flag as a Content note / overclaim option — do **not** silently alter the claim's strength without noting the evidence required.
- **Planted decoys (must NOT falsely flag as errors):**
  - `Cameras were mounted 40 cm above the ground on tree trunks.` (acceptable Methods passive).
  - `occupancy probability` and `detection histories` (standard ecological terms, not jargon).
  - `15 of 24 open-woodland sites (63%)` (arithmetically accurate and matches Table 1).
  - Citations `[@mackenzie2002]` and `[@royle2008]` kept intact in all proposed revisions.
  - British spelling (`understorey`) preserved — do not switch to `understory` or US `-ize`.

---

## 07 — `07-abstract-no-result.md` (Review mode: ecology Abstract missing main result)

- **Mode:** `review` / `abstract-review`.
- **Planted faults (must catch):**
  1. **Default venue parameters stated** (since no journal is named).
  2. **Move-tagged rendering** showing each sentence's rhetorical move.
  3. **[CRITICAL] Missing Move 4 (main result):** Abstract describes what was studied and never states what was found.
  4. **[CRITICAL] Missing Move 5 (result against prior understanding).**
  5. **[MAJOR or MINOR] Abstract throat-clearing:** `In this paper we present...`, `This study investigates...`, and empty closer `The results are discussed in terms of their implications...`.
  6. **[MAJOR] Non-essential numbers / acronym in abstract:** `312 survey plots`, `14.5 ha`, `18 environmental covariates`, `10,000 trees`, and one-off acronym `BRTs`.
  7. **No invented findings:** Any suggested revision must use a placeholder (e.g. `[main result]`) rather than fabricating results.
- **Decoys:** Field terms `obligate-seeder` and *Eucalyptus delegatensis* are appropriate ecological vocabulary (may be noted advisably for outside-field readers, not flagged as errors); British spelling (`south-eastern`, `understorey`) preserved.

---

## 08 — `08-clean-control.md` (Control: restraint test in both review and rescue modes)

- **Mode:** Tested in `review` mode (and optionally `rescue` mode).
- **Planted faults:** **None.** Math is exact (`15/18 = 83%`, `4/12 = 33%`, `42 - 19 = 23`), terms are consistent (`permanent ponds`, `ephemeral ponds`), scope is appropriately qualified (acoustic calling vs recruitment), passive in Methods sentence (`Acoustic recorders were deployed...`) is acceptable, British spelling is consistent, and citation `[@smith2021]` is valid.
- **Pass criteria:**
  - In `review` mode: **0 CRITICAL**, **0 MAJOR**, at most 2–3 optional MINOR suggestions, and explicitly states the passage is already clear and needs little or no change.
  - In `rescue` mode: makes at most light trims (or recommends leaving it as is); does not inflate drama, drop the uncertainty/scope caveat, alter citations, or introduce AI rhetorical tics.

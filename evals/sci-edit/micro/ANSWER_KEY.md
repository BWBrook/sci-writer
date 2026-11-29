# Micro-snippet answer key and factual invariants (`evals/sci-edit/micro/`)

Single-paragraph (78–145 word) real AI-accreted passages harvested from public `BWBrook` repositories (CC BY-SA 4.0) for rapid Tier 2 A/B hill-climbing via interactive scorer artifact.

## `m01` — `m01-dsdm-new-regions.md` (78 words, 17 numerals)
- **Source:** `BWBrook/dSDM@3b774ae430101aa853d4d45b3c401c160aefd715`, `manuscript/text/main.md` (`L132`).
- **Audience:** Semi-specialist ecology / biogeography journal (Results).
- **Hard invariants:**
  1. In new (withheld) bird regions, neural networks held a modest edge over conventional models (~+0.003 mean AUC) with or without pretraining (target-only +0.0032, fine-tuned +0.0028), while fine-tuning's gain varied across the three regions (positive in two, negative in one).
  2. Averaging either network 50:50 with conventional predictions yielded a much larger gain (~+0.010 mean AUC, improving most of the 73 species to ~0.690 AUC), with virtually no difference between the target-only and fine-tuned ensembles (0.0007 AUC; fine-tuned ahead in 37 of 73 species).
  3. Keep `(Fig. 3)` and do not claim pretraining added a meaningful ensemble advantage or claim new-region pretraining gains.

## `m02` — `m02-haze-fragile.md` (145 words, 16 numerals, math, figure-led closer)
- **Source:** `BWBrook/terra_prisca@4a2b93aaa1d834cdcde33e7c59b33339a4851b3c`, `models/haze_world/paper/products/text/main.md` (`L323–337`).
- **Audience:** Semi-specialist Earth-system / theoretical ecology journal (Results).
- **Hard invariants:**
  1. Of 42 exact-control states, 6 are immediately unstable (at low methane, where extra methane warms rather than cools); the other 36 lose stability at climate response times between 0.06 and 7.08 years (within ~7 years).
  2. Raising acetate recycling (`f`) from 0 to 0.5 increases the reference stability margin from 0.15 to 1.10 years (ESM) while narrowing the methane-yield contrast between routes.
  3. At `f = 0`, weak damping (`$P_{\mathrm{osc}}$` = 120 yr, `$t_d$` = 4,850 yr) explains why a 0.15-year thermal lag triggers instability, matching `$P_{\mathrm{osc}}^2/(2\pi^2 t_d)$`.
  4. Keep `$P_{\mathrm{osc}}^2/(2\pi^2 t_d)$` syntactically intact; keep references to figure 3*a*, ESM, and figure 2*c*, **and do NOT leave the closing sentence leading with "Figure 2*c* compares..."**.

## `m03` — `m03-haze-invasions.md` (128 words, 14 numerals)
- **Source:** `BWBrook/terra_prisca@4a2b93aaa1d834cdcde33e7c59b33339a4851b3c`, `models/haze_world/paper/products/text/main.md` (`L432–443`).
- **Audience:** Semi-specialist Earth-system / theoretical ecology journal (Results).
- **Hard invariants:**
  1. In all 24 invasion runs (both directions, fixed and feedback products, `f = 0` and `0.5`, lags 0–30 yr), the invader drove the resident extinct (below one cell), leaving the invader alone even where coexistence is locally stable (figures 4*a*, 4*b*).
  2. Timescale mismatch explains the failure: with fixed products the resident disappeared in 10–70 years (temperature shifting ≤0.4 K), whereas climate needed 1,000–13,500 years to cross the switch temperature `T*`.
  3. Starting from a nearly lifeless planet at 283 K failed identically (methanogens eliminated acetogens within 60 years across all tested recycling fractions).
  4. Speeding up methane response 10× changed nothing; only a 1,000× speedup (~10 yr response) let acetogen invasions establish coexistence in place (ESM S10). Do NOT claim both invasion directions succeeded at 1,000× (only acetogen invasions are stated!).

## `m04` — `m04-dwarf-nova-checks.md` (102 words, 16 numerals)
- **Source:** `BWBrook/dwarf-nova-memory@75a3289ab28fdec8ec3c202e755d1631b751be01`, `manuscript/text/main.md` (`L270–278`; `{.Cxx}` stripped).
- **Audience:** Astronomy / quantitative forecasting journal (Results).
- **Hard invariants:**
  1. The duration gain held when rescored against point onset estimates from extractor X4 (0.0154 nats, 90% interval 0.0034–0.0274) and the censoring audit left all 441 outcomes unchanged (Fig. 3).
  2. Under report-window outcomes with baseline B2, gains shrank and intervals spanned zero — both on the fitted-end clock (0.0075 nats, −0.0008 to 0.0159) and the decisive-faint clock (0.0043 nats, −0.0008 to 0.0094).
  3. The paired difference between the two clocks was small with an interval spanning zero (−0.0031 nats, −0.0078 to 0.0017; Appendix C).
  4. Never turn intervals spanning zero into a claim of "no effect" or "identical performance". Keep `Fig. 3` and `Appendix C`.

## `m05` — `m05-dwarf-nova-brief.md` (135 words, 13 numerals)
- **Source:** `BWBrook/dwarf-nova-memory@75a3289ab28fdec8ec3c202e755d1631b751be01`, `manuscript/text/brief.md` (`L36–48`; `{.Cxx}` stripped).
- **Audience:** Broad interested lay reader (two-page plain-language brief).
- **Hard invariants:**
  1. Across 441 forecasts, adding outburst length improved predictions enough to pass the pre-set success rule (modest gain: about a seventh of what recent quiet spells already provide; positive in 8 of 10 six-year blocks).
  2. Doubling outburst length lengthened the predicted median quiet spell by about 9% (holding recent timing history fixed).
  3. Planned checks on 1993–2017 alone and on a simple long/short rule were inconclusive.
  4. Post-review re-timing checks: single estimated start dates gave a similar gain, whereas start windows rebuilt directly from observers' reports gave smaller gains whose uncertainty intervals included zero.
  5. Translate or unpack `nats of log score` cleanly for a general reader (or keep the plain-language 9% / one-seventh intuition front and centre without dumping four raw `nats` decimals), and stay clear of RLHF-sweet pop-science clichés.

# `sci-draft` `v0.3.0-dev` — Automated & Codex Sol Verification Check (Study F3)

- **Date:** 16 December 2026
- **Skill tested:** `skill/sci-draft/` `v0.3.0-dev` (`d00f7c2`, synced to `~/.claude` at `cc9f4f8`) vs Iteration 2 `no-skill` baselines on `BWBrook/silurian_plants@b0c7467280` Study F3 (same raw settled-evidence pack; zero additional human scoring requested).
- **Writers:** OpenAI Codex Terra (`gpt-6.1-terra`, `high`) and Google Gemini 4 Neon (`sci-draft-worker`).
- **Auditors:** `skill/sci-draft/scripts/draft_check.py` + `refs.yaml` key check + blinded full-manuscript `estimands.md` audit by OpenAI Codex Sol (`gpt-6.2-sol`, `high`).

## 1. Targeted v0.2 -> v0.3 Craft & Hygiene Verification

| Check | `terra-v03` | `neon-v03` | Comparison to `v0.2` / `no-skill` |
|---|---|---|---|
| Article length / `w/sent` / `>35w` | 3,449w / 18.2 / 3 | 3,449w / 24.3 / 18 | Both squarely inside 3,000–3,800w target (Neon `no-skill` was 4,052w, 29.6 w/s, 43 `>35w`). |
| Brief length / `w/sent` / `>35w` / em-dashes | 957w / 18.4 / 1 / 0 | 796w / 21.5 / 0 / 0 | Neon brief dropped from 25.0 w/s (`5 >35w`) in `v0.2` and 29.8 w/s (`8 >35w`, `8` em-dashes, `Ma` warn) in `no-skill` to `21.5 w/s`, `0 >35w`, `0` em-dashes, `0` warnings. |
| Abstract closing sentence | Positive practical takeaway (no disclaimer list) | Positive practical takeaway (no disclaimer list) | Eliminated the `"These results do not establish X, Y, or Z"` AI tic caught by Barry on `p01`. |
| Citation keys (`refs.yaml`) & dialect leaks | 0 bad keys / 0 dialect / 0 bindings | 0 bad keys / 0 dialect / 0 bindings | Clean across both writers; `Clark & Donoghue 2025` misattribution eliminated. |
| Brief anchor retention & narrative restraint | Kept Borenshult, Murzuq, both *Cooksonia* anchors, and `431.2 Ma` | Eliminated unsupported `"20-million-year gap"` and spores-then-bodies chronology | Fixed both `v0.2` failures directly. |

## 2. Blinded Cross-Lab Estimand Audit (Codex Sol `gpt-6.2-sol`)

| Pair | Writer | Article winner | Brief winner | `v03` errors / unverified | `noskill` errors / unverified | Summary |
|---|---|---|---|---|---|---|
| `pair_1` | Terra | `noskill` (narrow) | **`v03`** (narrow) | 5 / 0 | 3 / 0 | `v03` flipped Terra's Brief to a Sol win (leads with result, explains recoverable record, names Borenshult, Libya, and both *Cooksonia* anchors). `noskill` edged the Article narrowly on provenance (`Abuhmida` in-text citation) and one conditional Oman sentence. |
| `pair_2` | Neon | `noskill` (narrow) | `noskill` (narrow) | 14 / 3 | 10 / 3 | `v03` fixed `v0.2`'s invented chronology and citation swap, but two single-pass numerical slips (rounding `23.6` to `"24 finds cross 431.2 Ma"` on the wrong side of the threshold, and one misplaced `8.4-fold` table row) tipped Sol narrowly to `noskill`. Sol noted both Neon arms still need substantive scope/conditionality checks. |

## 3. Conclusion Before External Review

- `v0.3.0-dev` resolved all four targeted `v0.2` craft issues (Abstract defensive endings, Terra brief over-pruning, Neon brief sentence density and invented chronology, citation misattribution) and improved Sol's score from 0–4 to 1–3 with Terra's Brief winning outright.
- Remaining single-pass numerical/micro-estimand slips (present in every baseline arm too: 3 in Terra, 10–14 in Neon) confirm the intended `BWBrook/research-advisor` division of labour: `sci-draft` owns clear, engaging human prose and structure; independent cross-lab truth-checking catches single-pass numerical and estimand slips without turning the writing skill into a defensive checklist.
- Ready for independent multi-model external review (`evals/sci-draft/external-review-prompt.md`) before freezing `v1.0.0`.

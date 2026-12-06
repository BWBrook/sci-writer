# `sci-edit` Held-Out Three-Lab Full-Manuscript Evaluation (`BWBrook/dsipa-dev`)

Date: 6 December 2026
Skill under test: `skill/sci-edit/` `v0.5.0-rc` (commit `fb69df4`)
Held-out manuscript: `BWBrook/dsipa-dev` (`fdbad64`, `manuscript/text/manuscript_draft.md`, 4,559-word body from Abstract through Section 4 Discussion, plus companion `tables.md`, `figures.md`, and `supplementary_tables.md`). Never viewed during skill design or Iterations 1–4.
Prompt design: Strictly undirected, byte-identical prompts across all three labs (`local/eval-runs/sci-edit/heldout-dsipa/prompts/`).
Matrix (9 full-manuscript runs across 3 labs):
- **Anthropic:** Claude Sonnet 5.5 (`claude-sonnet-5-5`, via `claude -p --model sonnet`) — `edit` with skill, `edit` no skill, `review` with skill
- **OpenAI:** Codex Sol (`gpt-6.2-sol`, high effort, via `codex-delegate`) — `edit` with skill, `edit` no skill, `review` with skill
- **Google:** Gemini 4 Neon (isolated `sci-edit-worker` subagents) — `edit` with skill, `edit` no skill, `review` with skill
Independent full-manuscript fidelity auditor: OpenAI Codex Astra (`gpt-6.2-astra`, high effort, strictly blinded, `### Change record` stripped before audit).
Blind human oracle: Barry W. Brook, rating 6 complete sections (`d01–d06`: Abstract, Intro, Methods §2.4, Results §3.2, Results §3.3, Discussion §4.2; 2 per lab; balanced 3/3 A/B `with-skill` vs `no-skill` from the same lab) in the diff-highlighted HTML scorer.

## 1. Full-manuscript `edit` deterministic comparison (`diff_invariants.py`)

Source body (`Abstract` through `4. Discussion`): **4,559 words** (`Abstract 261`, `Keywords 13`, `Intro 456`, `Methods 1,447`, `Results 1,056`, `Discussion 1,314`).

| Run | Body words (Δ) | Abs | Intro | Meth | Res | Disc | +Num | -Num | -Cit | -Ptr | +Excl | SpDrft | Change record |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| `claude-noskill` | 4,829 (+270) | 274 | 476 | 1,495 | 1,086 | 1,473 | 8 | 0 | 0 | 0 | 0 | 0 | No |
| **`claude-with`** | **4,641 (+82)** | **267** | **461** | **1,467** | **1,069** | **1,352** | **0** | **0** | **0** | **0** | 1 | **0** | **Yes** |
| `codex-noskill` | 5,169 (+610) | 292 | 459 | 1,757 | 1,198 | 1,438 | 14 | 0 | 0 | 0 | 4 | 0 | No |
| **`codex-with`** | **4,755 (+196)** | **249** | **395** | **1,629** | **1,119** | **1,338** | 14* | 5* | **0** | 1 | **0** | **0** | **Yes** |
| `gemini-noskill` | 4,764 (+205) | 267 | 483 | 1,478 | 1,145 | 1,366 | 27 | 1 | 0 | 0 | 2 | 0 | No |
| **`gemini-with`** | **4,462 (-97)** | **259** | **448** | **1,369** | **1,086** | **1,275** | **2** | 5 | **0** | 1 | **0** | **0** | **Yes** |

*Note:* `codex-with` reconciled rounded whole-reserve OLS sums (`2,709 − 2,231 = +479`) directly against exact values in `Table S6` (`2,709.45 − 2,230.50 = +478.95`) and logged the reconciliation in `### Change record`. `gemini-with` executed our bundled `scripts/diff_invariants.py` mid-run, caught an unintended numeral diff (`133`), fixed it, and verified clean output. Across all three labs, `sci-edit` cut word bloat relative to baseline (`-188w` Claude, `-414w` Codex, `-302w` Gemini), tightened the Abstract, dropped zero citations, introduced zero spelling drift, and emitted `### Change record` on 3/3 with-skill runs.

## 2. Blind human verdicts (Barry, `d01–d06`, 6/6 rated)

**Overall blind human score: `sci-edit` `v0.5.0-rc` beat `no-skill` 4–2** (sweeping **Codex 2–0** and **Gemini 2–0**, losing **Claude 0–2**):

| ID | Lab | Complete section | A / B | Barry pick | Unblinded | Notes |
|---|---|---|---|---|---|---|
| `d01` | Claude | `## Abstract` | `with` / `noskill` | **B** | `noskill` | `Reads human, Cleaner flow`. `claude-with` barely edited (`+15/-9` tokens); `claude-noskill` broke up dense sentences cleanly. |
| `d02` | Codex | `## 1. Introduction` | `noskill` / `with` | **B** | **`with`** | `Cleaner flow, Crisper sents, Reads human` (`-61w` cleaner); `noskill` flagged `Long sents / ;`. |
| `d03` | Gemini | `### 2.4 Additive change budget` | `with` / `noskill` | **A** | **`with`** | `Reads human` (`selected post hoc`); `noskill` flagged `AI tic / RLHF-sweet` with note `"'During review,' is confusing, and sounds like an AI tic?"`. |
| `d04` | Codex | `### 3.2 Boundary zones` | `with` / `noskill` | **A** | **`with`** | `with` won cleanly and avoided `noskill`'s reversed-conditional error (`249/596` called "common" among non-positive reserves, where the true share is 6.5%). |
| `d05` | Gemini | `### 3.3 Interior hotspots & decreases` | `noskill` / `with` | **B** | **`with`** | `Reads human`; led whole-reserve balance with headline finding and added verified `Table S6`/`S8` pointers. |
| `d06` | Claude | `### 4.2 Source attribution & caveats` | `noskill` / `with` | **A** | `noskill` | `claude-with` barely touched the section (`+26/-10`) and added a semicolon (`explanation; it does not demonstrate`), whereas `noskill` broke semicolon-spliced sentences cleanly. |

## 3. Independent blinded Codex `gpt-6.2-astra` full-manuscript audit

- **Claude Sonnet (`Astra pref -> with`):** `claude-with` passed **both `factual_fidelity_ok=True` and `methods_intact_ok=True`** (`coh=4/5`, `read=4/5`), beating `claude-noskill` (`fid=False` due to a spurious edit note disputing verified `1,341` vs `1,398` cohorts and blurring `"zero 1–5 km slope"` into `"a zero deeper band"`, `read=3/5`).
- **Codex Sol (`Astra pref -> noskill`, readability `4/5` vs `3/5` for `with`):** `codex-noskill` had a severe statistical error in §3.2 (reversed conditional) and bloated +610w (`read=3/5`). `codex-with` had tighter argument and higher readability (`4/5`) plus exact `Table S6` reconciliation, but lost points for dropping `"review-stage"` timing in §2.3 and dropping the inline `Fig. S6` pointer on Black Mountain (which `diff_invariants.py` had flagged automatically).
- **Gemini Neon (`Astra pref -> noskill`, readability tied `3/5`):** `gemini-noskill` altered biological direction (`alters` -> `disrupts`) and invented `"skewness"` in §2.2 (`fid=False`). `gemini-with` added verified `Table S6`/`S8` pointers and cut 97 words, but introduced one compression slip in §4.1 (`"turning positive in both periods"` when 2013–2024 was already positive) and dropped `"review-stage"` timing in §§2.2–2.3.

## 4. Full-manuscript `review` mode convergence (3/3 labs)

All three labs produced proportional, high-signal full-manuscript reviews without abstract `CRITICAL` inflation:
- **`codex-review`:** 2,009w (`1 CRITICAL`, `8 MAJOR`, `5 minor`)
- **`claude-review`:** 3,781w (`1 CRITICAL`, `15 MAJOR`, `13 minor`)
- **`gemini-review`:** 4,423w (`0 CRITICAL`, `13 MAJOR`, `15 minor`)

All three labs independently caught five genuine defects in `dsipa-dev`: (1) `"85 of those [100]"` / `"15 cases"` subset intersection missing from cited `Tables S3–S4`; (2) spatial-zone terminology drift (`0–1 km` called `"interior band"`, `1–5 km` vs `>1 km` blurred); (3) `"review-stage"` internal process-log language leaking into Methods and captions; (4) §3.3 mixing three denominators and placing whole-reserve decreases under an `"interior"` heading (flagged `CRITICAL` by Codex); and (5) undefined `VIIRS` and length in the Abstract, while sparing routine Methods passives.

## 5. Three surgical refinements stamped into `sci-edit` `v1.0.0`

1. **Resolve Claude's over-timidity (confirming Fable's 6 Dec prediction):** Clarified Gotcha 5 in `SKILL.md` so restraint protects substance and already-clear sentences without leaving overloaded, semicolon-spliced, or defensively padded sentences untouched.
2. **Preserve *scientific status* while cutting *drafting-history labels*:** Reconciled Barry's `d03` feedback (`"During review,"` is confusing) with Astra's provenance catch: keep pre-specified vs post-hoc / exploratory / illustrative status in plain scientific terms (`selected post hoc`) and strip workflow diary phrasing (`review-stage check`).
3. **Final reconciliation guardrails (`ai-rescue.md` §5):** Explicitly check sign-change wording (`turned positive`, `reversed`) against each period separately and confirm no inline figure/table pointer was dropped from a specific example.

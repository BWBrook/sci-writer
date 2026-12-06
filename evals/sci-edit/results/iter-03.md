# `sci-edit` Iteration 3 — `sci-edit` v0.2 vs `sci-edit` v0.3 (Fresh Four-Repo Micro-Snippets)

Date: 30 November – 6 December 2026.  
Writer model (held constant across both arms): Google Gemini 4 Neon (Antigravity isolated subagents).  
Tier 1 cross-lab fidelity & assertion grader (blinded): OpenAI Codex (`gpt-6.2-sol`, high effort, via `codex-delegate`).  
Tier 2 human oracle (blinded, via standalone interactive HTML A/B scorer with 1-sentence study context): Barry W. Brook.

## Headline outcome

- **Tier 1 deterministic:** Both `v0.2` and `v0.3` produced **0 semicolons, 0 em-dashes, 0 sentences > 35 words, and 0 missing preserved tokens** across `m06–m10`.
- **Tier 1 blinded Codex `sol` audit:** `v0.2` scored **18/20 assertions (4/5 fidelity)** vs `v0.3` **17/20 assertions (2/5 fidelity)** — Codex flagged two genuine precision slips in `v0.3` (`"matched the baseline"` without `"virtually"` for `-0.02%` on `m07`; opening `m09` without clarifying that the *combined post-hoc product* accounts for the gap) plus strict rounding checks on `m10` (both arms).
- **Tier 2 blinded Barry verdicts:** **`sci-edit` v0.3 swept v0.2 cleanly 3–0–2** (won `m06`, `m08`, `m09`; `tie-good` on `m10`; `both-weak` on `m07`, where Barry noted *"if I had to pick, at least A [v0.3] is more concise"*).

---

## Detailed unblinded scorecard

| ID | Snippet | Blind A | Blind B | Codex Tier 1 (`v02` vs `v03`) | Barry pick | Barry per-option tags & notes |
|---|---|---|---|---|---|---|
| `m06` | `insurance-amplitude` | **`v03`** | `v02` | `v02` 4/4 (ok) vs `v03` 4/4 (ok) | **`v03` (A)** | **`v03`:** `worked=[Plain & direct, Cleaner flow]`. `v02`: `faults=[Long sents / ;]`, note: `"passive voice"`. |
| `m07` | `species-richness-horizon` | `v03` | `v02` | `v02` 4/4 (ok) vs `v03` 3/4 (**fail**: `"matched"` for `-0.02%`) | **`both-weak`** | `v03`: `faults=[Too dense, Wood for trees, Clipped / choppy]`, note: *"Both too 'wood for trees' but if I had to pick, at least A is more concise."* `v02`: `faults=[Too dense, Long sents / ;, Wood for trees]`. |
| `m08` | `eprp-triton` | `v02` | **`v03`** | `v02` 4/4 (ok) vs `v03` 4/4 (ok) | **`v03` (B)** | **`v03`:** `worked=[Plain & direct, Reads human]`. `v02`: `worked=[Plain & direct]`. |
| `m09` | `silurian-rock-area` | `v02` | **`v03`** | `v02` 3/4 (ok) vs `v03` 3/4 (**fail**: lead omitted `"post-hoc product"`) | **`v03` (B)** | **`v03`:** zero faults. `v02`: `faults=[AI tic / RLHF-sweet]`, note: *`"bear on older ancestors" is an AI tic.`* |
| `m10` | `eprp-brief` | `v03` | `v02` | `v02` 3/4 (fail: brief rounding) vs `v03` 3/4 (fail: brief rounding) | **`tie-good`** | `v03`: `worked=[Plain & direct]`, note: `"First person."` (199w). `v02`: `worked=[Good opening/close]`, note: `"Less wordy."` (161w). |

---

## Diagnosis for `sci-edit` v0.4

1. **v0.3's core moves landed (3–0–2 sweep).** Active voice (`m06`, `m08`, `m10`), forest-first openings (`m06`, `m09`), and replacing vague academic phrasing (`"bear on"`) all beat v0.2 cleanly.
2. **Eliminate "spreadsheet prose" / parallel metric stacking (`m07`, the sole `both-weak`).** Even after trimming 4-element arrays to endpoints, both arms kept 24 numerals in ~140 words by reciting raw loss, percentage reduction + CIs, AND RMSE across every baseline, then repeating `$t = 0.25$ ... $t = 2$` four sentences in a row. Keep **one primary metric** in prose and let tables/figures carry parallel breakdowns.
3. **Cut redundant umbrella openers (`m10`).** Keep `v03`'s first-person active voice while matching `v02`'s concision by deleting meta-sentences that merely announce categories before giving the examples (`"We found errors across shared fossil databases, analysis software, and published tables."`).
4. **Tighten two precision guardrails caught by Codex `sol`:** never turn a small non-zero difference (`-0.02%`) into unqualified `"matched"` (use `"virtually matched"` / `"negligible difference"`), and keep forest-first openings faithful to *which* variable or post-hoc combination actually produces the claimed sufficiency (`m09`).
5. **Scorer UX upgrade for Iteration 4:** Add word-level inline diffs against the original snippet (with an instant `Diff view` / `Clean prose` toggle) so Barry can spot what each blinded skill version changed immediately and evaluate more examples faster.

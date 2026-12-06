# `sci-edit` Evaluation — Iteration 4 (`v0.3` vs `v0.4`, diff-highlighted blind scorer)

Date: 6 December 2026
Writer model (held constant): Google Gemini 4 Neon (isolated `sci-edit-worker` subagents, split `m11–m14` and `m15–m18`)
Tier 1 cross-lab auditor: OpenAI Codex (`gpt-6.2-sol`, high effort, via `codex-delegate`, strictly blinded)
Tier 2 human oracle: Barry W. Brook (strictly blinded diff-highlighted HTML scorer, 7 of 8 rated; `m11` unrated)
Eval pack: `evals/sci-edit/micro-iter4/` (8 fresh real AI-accreted excerpts from 6 public `BWBrook` repositories: `SpeciesRichness`, `insurance_hypothesis`, `eprp`, `silurian_plants`, `dSDM`, `transit-forecast-audit`)

## Outcome summary

- **Blind human preference (Barry, `m12–m18`, 7 rated):** **`v0.3` 4 vs `v0.4` 3** — a dead heat at ceiling quality. Barry reported (blind) that both versions were substantially better than the originals and difficult to tie-break: *"We must be getting close here, because I'm finding it hard to tie-break, and they're both much better than the original!"*
- **Fault collapse across Iterations 2–4:** Zero `both-weak` verdicts (down from 1/5 in Iter 2 and 1/5 in Iter 3). Across all 14 rated option cards, Barry clicked zero `Wood for trees`, zero `Too dense`, zero `AI tic / RLHF-sweet`, zero `Clipped / choppy`, and zero `Lost nuance` faults; the only fault tag clicked in the entire run was `Long sents / ;` on `m16` (`v0.3`).
- **Tier 1 cross-lab fidelity & assertions (blinded Codex `gpt-6.2-sol`, all 8 pairs):** **`v0.4` swept `32/32` assertions, `8/8` factual fidelity, and `6–2` preference** over `v0.3` (`30/32` assertions, `7/8` factual fidelity, `2–6` preference).
- **Deterministic Tier 1 metrics (`check_tier1.py`, totals across 8 snippets):**
  - `v0.3`: words `1010 → 983` (`-27w`), numerals `75 → 54` (`-21`), `>35w` sentences `1`, semicolons `3`, em-dashes `0`, trailing participle tails `6`, max consecutive `<15w` run `4` (`m17`), watch words `0`, missing tokens `0`, spelling drift `0`. Note: `v03/m11` originally emitted an unformatted `- Author check:` footer (stripped before blind presentation and added to `check_tier1.py`'s footer parser).
  - `v0.4`: words `1010 → 957` (`-53w`), numerals `75 → 51` (`-24`), `>35w` sentences `1`, semicolons `2`, em-dashes `0`, trailing participle tails `6`, max consecutive `<15w` run `1`, watch words `0`, missing tokens `0`, spelling drift `0`.

## Pair-by-pair unblinded scorecard

Balanced blinding (`seed = 20261206`: 4 `v0.4 = A`, 4 `v0.4 = B`):

| ID | Source & genre | A / B | Barry (blind) | Unblinded | Codex (blind) | Tier 1 (`v0.3` vs `v0.4`) | Notes |
|---|---|---|---|---|---|---|---|
| `m11` | `SpeciesRichness` (Results) | `v04` / `v03` | unrated | — | **A (`v04`)** | `v03`: 4/4 OK (103w) · `v04`: 4/4 OK (100w) | Both cut spreadsheet paired-diff decimals cleanly; Codex noted both relocated `(Table S1)` from endpoint to interval claims (unverified from snippet alone) and `v03` appended an `- Author check:` line. |
| `m12` | `insurance_hypothesis` (Results) | `v04` / `v03` | **B** | **`v03`** | **B (`v03`)** | `v03`: 4/4 OK (98w) · `v04`: 4/4 OK (99w) | Barry: *"Slightly better perhaps, but hard to pick; both are good."* Codex agreed: `v03` named *"shared-environment buffering"* in sentence 1 and stated the large-ratio breakdown slightly more directly. |
| `m13` | `insurance_hypothesis` (Discussion) | `v03` / `v04` | **B** | **`v04`** | **B (`v04`)** | `v03`: 4/4 OK (117w) · `v04`: 4/4 OK (115w) | Barry: `Reads human` on `v04`, `Good opening/close` on `v03`. Codex agreed: `v04` made the final contrast concrete (*"that offsetting"*). |
| `m14` | `eprp` (Results) | `v03` / `v04` | **A** | **`v03`** | **B (`v04`)** | `v03`: 4/4 OK (98w) · `v04`: 4/4 OK (92w) | Barry: `Plain & direct, Crisper sents` (*"Again, both are good."*). Codex slightly preferred `v04` for concision (`-6w`). |
| `m15` | `silurian_plants` (Results) | `v03` / `v04` | **A** | **`v03`** | **B (`v04`)** | `v03`: 3/4 **FAIL** (157w) · `v04`: 4/4 **OK** (149w) | **Classic Centonze fluency-vs-fidelity split.** Barry preferred `v03`'s smoothness (`Plain & direct, Reads human`), calling `v04` *"slightly more technical... but I'm niggling, this one is totally fine too."* Codex caught why `v03` sounded smoother: it collapsed `lower-tail p = 0.0076–0.047` to `all p < 0.05`, losing how strongly the evidence varies across 5 vs 7 finds, whereas `v04` kept the exact range cleanly at 8 fewer words. |
| `m16` | `dSDM` (Discussion / Limitations) | `v04` / `v03` | **A** | **`v04`** | **A (`v04`)** | `v03`: 3/4 OK (165w) · `v04`: 4/4 OK (154w) | Both agreed. Barry gave `v04` `Crisper sents` and flagged `v03` `Long sents / ;`; Codex failed `v03` on concision because it added three generic category-announcing paragraph openers (`165w` vs `v04` `154w`). |
| `m17` | `transit-forecast-audit` (Brief Results) | `v03` / `v04` | **B** | **`v04`** | **B (`v04`)** | `v03`: 4/4 OK (143w) · `v04`: 4/4 OK (139w) | Both agreed. Barry gave `v04` `Plain & direct, Good opening/close, Reads human`; `v04` also eliminated `v03`'s 4-sentence short run (`ShRun 4 → 1`) and explained the uncertain score change without forcing lay readers to decode `-0.12` / `-1.84 to +2.20`. |
| `m18` | `transit-forecast-audit` (Brief Limits) | `v04` / `v03` | **B** | **`v03`** | **B (`v03`)** | `v03`: 4/4 OK (102w) · `v04`: 4/4 OK (109w) | Both agreed. Both dropped the bold bullets, claim IDs, and administrative rerun bullet cleanly; `v03` was 7 words tighter and had slightly smoother flow. |

## Diagnosis and stopping decision

1. **Prose hill-climbing has hit diminishing returns on short snippets.** Barry and Codex agreed on 5 of 7 rated pairs (`m12`, `m13`, `m16`, `m17`, `m18`), with `v0.4` winning the harder structural rescues (`m13` repetition cleanup, `m16` 10-bullet collapse, `m17` lay brief) and `v0.3` edging out two already-clean passages (`m12`, `m18`) by a few words.
2. **Keep `v0.4` as the frozen candidate for external review.** On human readability `v0.3` and `v0.4` are effectively tied at ceiling, while `v0.4` strictly dominates on factual fidelity (`8/8` vs `7/8`), assertion coverage (`32/32` vs `30/32`), concision (`-53w` vs `-27w`), and avoiding generic paragraph-announcing openers (`m16`) and choppy short-sentence runs (`m17`).
3. **Two concrete items to carry into the external review and v1.0:**
   - **Never silently relocate table/figure pointers** (`m11` Codex note): when trimming secondary numbers to a table pointer already cited elsewhere in the paragraph, confirm or flag in an author note whether that table actually holds the trimmed values.
   - **Trailing participial clauses (`", making …"`, `", passing …"`)**: both arms still produced 6 across 8 snippets (`check_tier1.py` now tracks `participle_tails`, borrowed from `gulucaptain/best-paper-writing-skill`).
4. **Next step:** Pause micro-snippet hill-climbing on `sci-edit` v0.4 and commission the planned seven-model independent external review (`evals/sci-edit/external-review-prompt.md`) from Fable, Opus, Astra, Sol, Terra, Carbon and Argon before freezing `sci-edit` v1.0 and moving on to `sci-draft`.

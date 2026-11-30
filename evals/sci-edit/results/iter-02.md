# `sci-edit` Iteration 2 — `sci-edit` v0.1 vs `sci-edit` v0.2 (Micro-Snippet Head-to-Head)

Date: 29–30 November 2026.  
Writer model (held constant across both arms): Google Gemini 4 Neon (Antigravity isolated subagents).  
Tier 1 cross-lab fidelity & assertion grader (blinded): OpenAI Codex (`gpt-6.2-sol`, high effort, via `codex-delegate`).  
Tier 2 human oracle (blinded, via standalone interactive HTML A/B scorer): Barry W. Brook.

## Headline outcome

- **Tier 1 deterministic:** `v0.2` cut mean sentence length from `22.3–31.0` to `17.3–20.6` words/sentence, reduced `>35`-word sentences from `5 → 0`, and reduced semicolons from `3 → 0` across `m01–m05` (total length `709w → 666w`), with zero broken math/tokens and zero spelling drift.
- **Tier 1 blinded Codex `sol` audit:** `v0.2` scored **19/20 assertions and 5/5 factual fidelity**, versus **18/20 assertions and 4/5 fidelity** for `v0.1` (`v0.1` understated the 7.08-year upper stability limit on `m02` as `"a few years or less"`).
- **Tier 2 blinded Barry verdicts:** **`v0.2` led 2–1–2** (won `m01` and `m05`; `tie-good` on `m02` with zero faults on `v0.2` vs an AI tic and fidelity failure on `v0.1`; lost `m03`; `both-weak` on `m04`).
- **Dominant remaining defect:** **`Wood for trees`** was flagged on **7 of 10 cards** (`m01-v01`, `m02-v01`, `m03-v02`, `m04-v01`, `m04-v02`, `m05-v01`, `m05-v02`). Meanwhile `Long sents / ;` dropped to **0 flags on `v0.2`** (vs 2 on `v0.1`).

---

## Detailed unblinded scorecard

| ID | Snippet | Blind A | Blind B | Codex Tier 1 (`v01` vs `v02`) | Barry pick | Barry per-option tags & notes |
|---|---|---|---|---|---|---|
| `m01` | `dsdm-new-regions` | `v01` | **`v02`** | `v01` 4/4 (ok) vs `v02` 4/4 (ok) | **`v02` (B)** | **`v02`:** `worked=[Cleaner flow, Number balance, Plain & direct]`. `v01`: `worked=[Good opening/close]`, `faults=[Clipped/choppy, Wood for trees]`, note: *"Still okay; liked its use of occasional parentheticals (prefer these to em-dashes)."* |
| `m02` | `haze-fragile` | `v01` | `v02` | `v01` 3/4 (**fail**: `"a few years or less"` vs 7.08 yr) vs **`v02` 4/4 (ok)** | **`tie-good`** | **`v02`:** `worked=[Cleaner flow]`, zero faults. `v01`: `worked=[Plain & direct]`, `faults=[AI tic / RLHF-sweet, Wood for trees]`, note: *`"shows why the margin is so narrow:" is an AI tic`*. |
| `m03` | `haze-invasions` | `v02` | **`v01`** | `v01` 3/4 (ok) vs `v02` 3/4 (ok) *(both left standalone `f` unglossed)* | **`v01` (B)** | **`v01`:** `worked=[Good opening/close, Reads human]`, `faults=[Long sents / ;]`. `v02`: `faults=[Wood for trees, Too dense]`. |
| `m04` | `dwarf-nova-checks` | `v02` | `v01` | `v01` 4/4 (ok) vs `v02` 4/4 (ok) | **`both-weak`** | `v02`: `faults=[Too dense, Wood for trees]`. `v01`: `worked=[Reads human]`, `faults=[Long sents / ;, Wood for trees]`. |
| `m05` | `dwarf-nova-brief` | `v01` | **`v02`** | `v01` 4/4 (ok) vs `v02` 4/4 (ok) | **`v02` (B)** | **`v02`:** `worked=[Cleaner flow]`, `faults=[Wood for trees]`, note: *"Active voice is better."* `v01`: `faults=[AI tic / RLHF-sweet, Wood for trees, Too dense]`. |

---

## Diagnosis for `sci-edit` v0.3

1. **Syntactic fixes landed cleanly.** `v0.2` eliminated long sentences (`>35w: 5 → 0`), semicolons (`3 → 0`), and the `Long sents / ;` fault tag (`2 → 0`), while reaching `5/5` Codex factual fidelity.
2. **Primary bottleneck is now "Wood for trees" (7/10 cards).** Even with clean syntax, the rescuer still walks sentence-by-sentence through internal lab codes (`X4`, `baseline B2`, `fitted-end clock`, `decisive-faint clock`, `432 and 431 forecasts`) and parameter grids instead of fronting the physical mechanism or human takeaway (`m03` showed why `v0.1` won despite a semicolon: it opened with *"displacement outpaced the climate response"*, whereas `v0.2` buried the mechanism in sentence 3).
3. **Specific voice preferences confirmed by Barry:**
   - Occasional parentheticals are preferred over em-dashes (`m01`).
   - Explanatory colon setups such as `"X shows why the margin is so narrow:"` register as an AI tic (`m02`).
   - Active voice reads better in plain-language briefs (`"we re-timed"` > `"re-timing showed"`, `m05`).
4. **Interactive HTML A/B scorer validated:** Separating `+` / `−` tags and optional notes inside each Option A and Option B card on 100–150 word single-paragraph snippets made blind scoring fast and high-signal.

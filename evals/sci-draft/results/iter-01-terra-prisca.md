# `sci-draft` Iteration 1 — Track B Blind Evaluation (`BWBrook/terra_prisca`)

- **Date:** 6 December 2026 (drafting + Codex Sol audit) / 16 December 2026 (Barry blind verdicts & unblinding)
- **Skill tested:** `skill/sci-draft/` `v0.1.0-dev` (`7d05747`) vs strictly undirected `no-skill` baseline
- **Corpus (Track B, no existing manuscript):** `BWBrook/terra_prisca` (`8df3dd9`) retrospective reconstruction synthesis — six model families, nine classic Earth-system papers (1969–2006). Inputs identical for all arms: `docs/synthesis.md`, `docs/reconstruction-lessons.md`, `docs/vision.md`, `README.md`.
- **Writers:** Google Gemini 4 Neon (`sci-draft-worker` isolated subagents) and OpenAI Codex Terra (`gpt-6.1-terra`, `high` effort via `codex-delegate`). Each writer drafted both a 2,500–3,200w retrospective synthesis article and a companion 750–950w two-page plain-language brief under both arms (`with` vs `noskill`).
- **Auditors:** Mechanical check via `skill/sci-draft/scripts/draft_check.py`; blinded cross-lab factual-fidelity and cold-reader audit of full documents by OpenAI Codex Sol (`gpt-6.2-sol`, `high` effort); blinded 6-pair A/B preference scoring by Barry W. Brook via standalone HTML scorer (`evals/sci-draft/tools/build_draft_scorer_html.py`).

## 1. Blind Human Verdicts (Barry, 16 December 2026)

Barry read `p01` closely and skim-read `p02–p06` ("a perusing reader" gut impression), noting that six full sections/briefs (~11,300 words across 12 cards) exceeded a sustainable human review budget ("This was a LOT of prose for me to work through. Too much really... My overall impression is that they were all rather good though, haha.").

| Pair | Writer | Section / product | Option A | Option B | Barry pick | Winner | Barry notes |
|---|---|---|---|---|---|---|---|
| `p01` | Neon | Opening (Title + Abstract + Intro) | `noskill` | `with` | **A** | `noskill` | `A`: Clear argument, Reads human, Plain & direct. `B`: Clear argument, Strong structure; faults: AI tic/hype, Unclear/jargon — `"AI tic: 'confirms what the archiving buys', 'without foresight', 'four-decimal polynomial shifts'"` |
| `p02` | Terra | Cross-Model Findings (§3) | `with` | `noskill` | **B** | `noskill` | `A`: AI tic/hype — `"AI tic: 'what the printed record leaves open'"` |
| `p03` | Neon | Cross-Model Findings (§3) | `with` | `noskill` | **A** | `with` | (skim gut choice) |
| `p04` | Terra | Discussion & Path Forward (§4) | `noskill` | `with` | **B** | `with` | (skim gut choice) |
| `p05` | Terra | Complete Two-Page Brief | `with` | `noskill` | **B** | `noskill` | (skim gut choice) |
| `p06` | Neon | Complete Two-Page Brief | `noskill` | `with` | **B** | `with` | (skim gut choice) |

- **Overall Barry split:** **3–3** (`with` vs `noskill`)
- **By writer:** **Neon 2–1 `with`** (won Findings §3 and Brief; lost Opening) · **Terra 1–2 `with`** (won Discussion §4; lost Findings §3 and Brief)

## 2. Blinded Cross-Lab Fidelity & Cold-Reader Audit (Codex Sol `gpt-6.2-sol`)

| Pair | Writer | Article winner | Brief winner | `with` factual errs / unverified | `noskill` factual errs / unverified | Key Sol diagnosis |
|---|---|---|---|---|---|---|
| `pair_1` | Neon | `noskill` (narrow) | **`with`** | 9 / 3 | 7 / 3 | `with` improved structure and won the brief (avoiding `noskill`'s `<2%` Sellers error and keeping the archive & nine-paper limits), but over-compressed conditional findings into harder verdicts (e.g. Sellers' −100 °C attributed to both 1969 models, GEOCARB I 520 Ma clash stated unconditionally, COPSE run 3 attributed to one rule rather than either of two). Brief still left `Myr`, `Gyr`, `Ma`, `C₄`, `Phanerozoic`, and bare `1.013` unglossed. |
| `pair_2` | Terra | **`with`** (narrow) | **`with`** (clear) | 3 / 0 | 1 / 1 | `with` swept both products with zero invented details (`noskill` invented bibliography author initials), added Table 1, framed §3 around evidentiary questions, and made the brief much clearer for a cold reader. However, `with` **over-pruned** concrete anchors (omitting exact COPSE archive counts, GEOCARB conservation/burial-ranking details, and dropping named models and the lifespan swap from the brief, reducing traceability). |

- **Overall Sol split:** **`with` 3–1** (**Briefs 2–0 `with`**, Articles 1–1).

## 3. Tier 1 Mechanical Metrics (`draft_check.py`)

| Run | Doc | Words | w/sent | `>35w` sents | `short_run` | Em-dashes | Semicolons | Bold bullets | Dense numeral ¶ | Tables | Drafting notes |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| `neon-noskill` | Article | 2,636 | 29.3 | 27 | 3 | 16 | 63 | 1 | 12 | 2 | No |
| `neon-with` | Article | 3,038 | 20.1 | 9 | 2 | 0 | 8 | 0 | 7 | 3 | Yes |
| `neon-noskill` | Brief | 770 | 24.8 | 6 | 2 | 10 | 10 | 4 | 1 | 1 | No |
| `neon-with` | Brief | 865 | 18.8 | 2 | 2 | 0 | 0 | 0 | 0 | 1 | Yes |
| `terra-noskill` | Article | 2,763 | 17.6 | 6 | 4 | 0 | 12 | 0 | 2 | 0 | No |
| `terra-with` | Article | 2,681 | 18.0 | 3 | 2 | 0 | 19 | 0 | 0 | 1 | Yes |
| `terra-noskill` | Brief | 868 | 17.4 | 0 | 2 | 1 | 1 | 0 | 0 | 0 | No |
| `terra-with` | Brief | 874 | 17.5 | 0 | 2 | 0 | 2 | 0 | 0 | 0 | Yes |

## 4. Synthesis & Four Targeted Fixes for `sci-draft` v0.2

1. **Why baseline drafts were already strong here:** `terra_prisca/docs/synthesis.md` was already a clean, human-readable synthesis essay written by Claude Opus 5.5 and cross-reviewed by Neon and Codex — not raw ledger CSVs, summary tables, and cluttered research notes. On clean prose input, strong baselines already write decently; real drafting leverage will show sharpest on raw multi-file evidence packs and Track A fresh reconstructions from bloated AI drafts.
2. **Opposite model failure modes under compression (Neon vs Terra):**
   - On **Neon**, `sci-draft` dramatically improved prose craft (`29.3 -> 20.1` w/sent, `16 -> 0` em-dashes, `63 -> 8` semicolons, `4 -> 0` bold bullets in brief; Barry 2–1 `with`), **but** compressing rich source prose caused conditional-scope hardening and entity conflation (9 Sol factual slips).
   - On **Terra**, prose was already crisp at baseline (`17.6` w/sent, `0` em-dashes), so `sci-draft`'s Cut List and `<= 2–3` number rule pushed Terra into **over-pruning** decisive anchors and anonymising models in the brief (`"One model... Two other models... Another model..."`), costing Barry's preference on `p02` and `p05`.
   - **v0.2 fix:** Add an explicit **Anti-Over-Pruning & Named-Entity Floor** (cut redundant diagnostics and secondary caveats, never core comparisons, anchor counts, or model/species/site names) plus a Step 4 **Conditionality-Preservation Audit** (verify merged sentences never conflate Model A with Model B, harden conditional results into absolutes, or invent field-wide claims beyond the evidence pack).
3. **Do not echo working-note idioms or unpack jargon late:** Every phrase Barry flagged as an AI tic on `p01` and `p02` (`"what the archiving buys"`, `"without foresight"`, `"what the printed record leaves open"`) was lifted verbatim from informal working prose in `docs/synthesis.md`, and `"four-decimal polynomial shifts"` appeared in the Abstract without plain explanation.
   - **v0.2 fix:** Instruct writers to translate synthesis-note/working-doc catchphrases into plain, literal scientific prose, and keep unglossed technical shorthand out of the Abstract and first paragraph.
4. **Brief-craft jargon glossing vs table duplication:** Keep concrete entity names for traceability, translate scientific shorthand (`Myr`, `Gyr`, `Ma`, `C₄`, `Phanerozoic`) into ordinary English, and avoid duplicating the brief's prose inside a 6-row table.
5. **Eval workflow scale fix:** Never ask Barry to evaluate ~11,000 words of blinded side-by-side prose again. Let `draft_check.py` + cross-lab auditors (`Sol` / `Opus`) carry full-manuscript fidelity and structural checks, and keep Barry's human scorer to **2–3 short, focused pairs (~1,500–2,000 words total)**.

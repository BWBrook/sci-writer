# `sci-draft` Iteration 2 — Track A Raw-Evidence Blind Evaluation (`BWBrook/silurian_plants` Study F3)

- **Date:** 16 December 2026
- **Skill tested:** `skill/sci-draft/` `v0.2.0-dev` (`7ccb316`) vs strictly undirected `no-skill` baseline
- **Corpus (Track A, raw settled evidence — existing manuscript prose excluded):** `BWBrook/silurian_plants@b0c7467280` Study F3 (*fossil absences and molecular-clock maxima for early land and vascular plants*). Inputs identical for all arms: `README-f3.md`, `for-agents.md`, `estimands.md`, `claims.csv`, `figures.md`, `refs.yaml` (plus `value-bindings.csv` optional). Existing `main.md`, `brief.md`, and `reconstruction/` were excluded so both arms drafted wholly fresh from dense agent-facing evidence.
- **Writers:** Google Gemini 4 Neon (`sci-draft-worker` isolated subagents) and OpenAI Codex Terra (`gpt-6.1-terra`, `high` effort via `codex-delegate`). Each writer drafted a 3,000–3,800w *Proc. R. Soc. B*-style article and a 750–950w two-page plain-language brief under both arms (`with` vs `noskill`).
- **Auditors:** Mechanical + bibliography/dialect check via `skill/sci-draft/scripts/draft_check.py`; blinded cross-lab full-manuscript `estimands.md` & fidelity audit by OpenAI Codex Sol (`gpt-6.2-sol`, `high` effort); lean blinded 2-pair human preference check (~2,900 words total) by Barry W. Brook via standalone HTML scorer.

## 1. Blind Human Verdicts (Barry, 16 December 2026)

| Pair | Writer | Section / product | Option A | Option B | Barry pick | Winner | Barry notes |
|---|---|---|---|---|---|---|---|
| `p01` | Terra | Article Opening (Title + Abstract + Intro) | `noskill` | `with` | **B** | **`with`** | `A`: Concrete & vivid, Reads human, Strong structure; faults: AI tic/hype, Caveat bloat — `"The last sentence of the abstract is a classic AI-tic way of caveating."` `B`: Concrete & vivid, Good selection, Reads human; faults: AI tic/hype, Caveat bloat — `"Last sentence of abstract is, like A, a poor place to caveat. Both are quite good, slight edge to B, but I did flip-flop between them a few times."` |
| `p02` | Neon | Complete Two-Page Plain-Language Brief | `with` | `noskill` | **A** | **`with`** | `A`: Reads human, Concrete & vivid — `"Both are *very* good. But rather than fence sit, I'd give A the edge in terms of clear prose, good audience pitch, and the right sort of language for a brief.."` `B`: Good selection, Strong structure. |

- **Overall Barry split:** **`with` 2–0** (won both Terra Article Opening and Neon Two-Page Brief).
- **Critical new craft catch (`p01`):** Barry flagged the closing sentence of *both* Abstracts (`"They do not establish that those conditions occurred, date the ancestors, or rank molecular clocks"` / `"These results describe conditions for compatibility, not measured historical rates or a ranking of molecular clocks"`) as a classic AI-tic disclaimer — directly tracing back to `article-craft.md`'s instruction to close the Abstract with a "material scope bound".

## 2. Blinded Cross-Lab `estimands.md` & Fidelity Audit (Codex Sol `gpt-6.2-sol`)

| Pair | Writer | Article winner | Brief winner | `with` factual errs / unverified | `noskill` factual errs / unverified | Key Sol diagnosis |
|---|---|---|---|---|---|---|
| `pair_1` | Terra | `noskill` | `noskill` | 3 / 0 | 3 / 0 | Raw error counts tied (3/0 vs 3/0; zero invented citations or superseded pilot numbers in either arm). `with` had a tighter draft and stronger brief opening naming Borenshult, **but** lost both on estimand precision: the Abstract shortened Murzuq's `"sustained local encounter (delivery × producer intensity)"` to `"local spore delivery"`, a Figure 2 pointer was attached to Table 1 collection-density endpoints, and the brief dropped `431.2 Ma` and Irish *Cooksonia*. |
| `pair_2` | Neon | `noskill` | `noskill` | 14 / 4 | 14 / 3 | Raw error counts nearly tied (14/4 vs 14/3; far noisier than Terra's 3/0 on strict `estimands.md` rules). `with` had a stronger narrative opening and fewer private labels, **but** lost both on estimand fidelity: narrative-hook pressure induced an unsupported `"20-million-year gap"` and spores-then-bodies succession, treated upper age-bracket edges (`426.7 Ma`, `432.9 Ma`) as dated starts, dropped mandatory conditions beside `8–12×` and `15–23 Myr` in the Abstract/Brief, misattributed `Clark & Donoghue (2025)` (flowering plants) as an animal-clock audit, and still duplicated prose in the brief table. |

- **Overall Sol split:** **`noskill` 4–0** on strict `estimands.md` fidelity (raw error counts tied within each writer: Terra 3 vs 3, Neon 14 vs 14).
- **Notable cross-model baseline observation:** Under strict statistical estimand constraints (`estimands.md`), Codex Terra (`gpt-6.1-terra`) had roughly one-fifth as many factual/estimand slips as Gemini 4 Neon (`3/0` vs `14/3–4`) across both arms.

## 3. Tier 1 Mechanical Metrics (`draft_check.py` + `refs.yaml` + Dialect Scan)

| Run | Doc | Words | w/sent | `>35w` sents | Em-dashes | Semicolons | Dense num ¶ | Tables | Bad bib keys | Dialect hits | Brief warns | Notes |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| `neon-noskill` | Article | 4,052 | 29.6 | 43 | 27 | 126 | 21 | 3 | 0 | `['B2']` | — | No |
| `neon-with` | Article | 3,662 | 23.9 | 18 | 5 | 93 | 15 | 3 | 0 | `[]` | — | Yes |
| `neon-noskill` | Brief | 804 | 29.8 | 8 | 8 | 7 | 4 | 1 | 0 | `[]` | `['Ma']` | No |
| `neon-with` | Brief | 874 | 25.0 | 5 | 0 | 5 | 4 | 1 | 0 | `[]` | `[]` | Yes |
| `terra-noskill` | Article | 3,403 | 18.2 | 4 | 0 | 27 | 7 | 0 | 0 | `[]` | — | No |
| `terra-with` | Article | 3,123 | 18.3 | 3 | 0 | 16 | 2 | 1 | 0 | `[]` | — | Yes |
| `terra-noskill` | Brief | 874 | 16.8 | 1 | 0 | 3 | 0 | 0 | 0 | `[]` | `[]` | No |
| `terra-with` | Brief | 950 | 16.7 | 1 | 0 | 1 | 0 | 0 | 0 | `[]` | `[]` | Yes |

- Every arm had **zero invented citation keys** against `refs.yaml` and **zero leaked claim bindings**.
- `sci-draft` v0.2 fixed Terra's Iteration 1 under-length and over-pruning in the article (`3,123w`, Table 1 added, dense numeral paragraphs cut 7 -> 2) and cut Neon's article bloat (`4,052w -> 3,662w`), long sentences (`43 -> 18`), em-dashes (`27 -> 5`, brief `8 -> 0`), and `B2` / `Ma` leaks (`0`).

## 4. Synthesis: The Core Trade-off Uncovered and Four Fixes for `sci-draft` v0.3

Triangulating Barry (**2–0 `with`**) against Codex Sol (**0–4 `with`** on strict `estimands.md` fidelity) reveals the exact mechanism behind the trade-off: **`sci-draft` v0.2 won human readability and brief pitch, but its narrative-hook and concision guidance subtly pushed both models to soften mathematical estimands in prominent positions (Abstract, opening hook, Brief).**

Four surgical fixes for `v0.3.0-dev`:

1. **Estimand-Subject Lock (`SKILL.md` + `blueprint-and-audit.md`):** Keep the exact mathematical or empirical noun unchanged when tightening or translating into plain prose (a later caveat never rescues a swapped noun such as turning *combined encounter* into *delivery*, an *age-bracket edge* into a *dated start*, or a *retrospective requirement* into a *measured historical drop*). Keep mandatory model conditions inline with headline numbers (even in the Abstract and Brief), and never dramatise an age range or split into a narrative hook the evidence does not establish.
2. **Ban defensive disclaimer endings on Abstracts (`article-craft.md`):** Fold essential scope conditions positively inside the finding sentence itself and close the Abstract on a positive, concrete scientific implication — never on a defensive `"These results describe X, not Y or Z"` disclaimer sentence (Barry's exact `p01` catch).
3. **Panel-level display and citation-subject audit (`blueprint-and-audit.md`):** In Step 4, verify that every figure/panel pointer (`Fig. 2`, `Fig. 2b`) points to values actually shown in *that* panel, verify each cited paper's actual subject in the bibliography before describing it (`Clark & Donoghue 2025` catch), and verify no core study threshold or focal specimen was dropped from the brief (`431.2 Ma` / Irish *Cooksonia* catch).
4. **Strict brief table non-duplication (`brief-craft.md`):** Either let a compact summary table hold the per-item breakdown while prose stays thematic, or omit the table and use crisp prose — never narrate the same three or six items in prose and then repeat them row-by-row in a table.

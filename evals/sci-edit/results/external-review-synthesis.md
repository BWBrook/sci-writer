# `sci-edit` v0.4 — Eight-Model Cross-Lab External Review Synthesis & Adjudication

Date: 6 December 2026
Adjudicator: Google Gemini 4 Neon (Antigravity)
Reviewed commit: `e7dd8a8` (`skill/sci-edit/` `0.4.0-dev`)
Review panel (8 independent read-only threads across 3 labs):
- **Anthropic:** Claude Fable 5.2 (`claude-fable-5-2`), Claude Opus 5.5 (`claude-opus-5-5`, including a live two-section Codex `gpt-6.2-sol` stress test), Claude Sonnet 5.5 (`claude-sonnet-5-5`)
- **OpenAI:** Codex Astra (`gpt-6.2-astra`), Codex Sol (`gpt-6.2-sol`), Codex Terra (`gpt-6.1-terra`)
- **Google:** Gemini 4 Carbon (`high`), Gemini 4 Hydrogen

Full review copies were supplied by Barry in `/Users/bwbrook/shared/sci-writer/` (outside git).

## 1. Cross-lab convergence matrix

| Finding | Consensus | Reviewers | Action for `v0.5.0-rc` |
|---|---|---|---|
| **Worked Examples A & B violate Gotchas** (Example B fabricates 4 ecological facts; Example A drops CIs, launders `Table S2`, renames term) | **7/8** (all 3 labs) | Fable, Opus, Sonnet, Astra, Sol, Terra, Carbon | **Adopt (blocker).** Replace both examples with verified, 100% faithful pairs (no invented facts, no pointer laundering). |
| **Protect `living-paper` `[value]{.Cxx}` bindings & Quarto `@fig-`/`@tbl-`; forbid unverified pointer moves** | **8/8** | All 8 | **Adopt.** Add `{.Cxx}` spans and `@fig-`/`@tbl-`/`@sec-`/`@eq-` to Gotcha 3; forbid attaching displays to trimmed values without verification. |
| **Delete broken non-portable scanner paths** (`skill/sci-writer/...`, `~/.claude/...`) | **7/8** | Fable, Opus, Sonnet, Astra, Sol, Carbon, Hydrogen | **Adopt.** Delete both paths; ship a tiny self-contained, zero-dependency `scripts/diff_invariants.py` inside `skill/sci-edit/`. |
| **Cut ~35–40% accretion, 4× duplication, snippet literals, and risky substitutions** (`essentially no difference`, `did not consider → ignored`, `add a citation`, single-word taboos) | **8/8** | All 8 | **Adopt.** State shared rules once in `SKILL.md`; remove eval literals and harmful substitutions; replace single-word taboo lists with cluster/device-class descriptions protecting technical senses (`quiet`, `robust`, `landscape`, `-shaped`). |
| **Simplify modes and route by deliverable (report vs edit) + intensity, not authorship** | **7/8** | Opus, Sonnet, Astra, Sol, Terra, Carbon, Hydrogen | **Adopt.** Collapse 4 modes to 2 deliverables (`review` and `edit`, with `rescue` and `line-edit` intensities) plus a scope modifier; reconcile Gotcha 3 on verified contradictions and rounding. |
| **Make editing section-aware + add whole-document pass, escalation-to-redraft, and structured Change record** | **8/8** | All 8 | **Adopt.** Exempt Methods from numeral trimming & forest-first; preserve Introduction funnel and ranked Limitations; add pre/post whole-document pass, redraft escalation, and a standardised `### Change record` above light single-paragraph edits. |
| **Fix `abstract-review.md` `CRITICAL` inflation and *Nature*-only lock-in** | **8/8** | All 8 | **Adopt.** Make *Nature*'s seven moves one profile; support structured clinical/ecology abstracts & CONSORT/PRISMA denominators; reserve `CRITICAL` for missing main result or factual clash; link Pass 4 in Step 5; shift active voice at Move 3. |
| **Fix `review-passes.md` scaling, AI-draft coverage, and false positives** | **7/8** | Fable, Opus, Sonnet, Astra, Sol, Terra, Carbon, Hydrogen | **Adopt.** Add AI-draft structural checks & brief rubric; drop automatic `MAJOR` at ~12w subject–verb gap; verify same population in Pass 5; scope Telephone Game to identifiable reviews/textbooks; cap full `MAJOR` blocks on long drafts; remove hard cap of 3 on `Content notes`; align `**[CRITICAL]**` skeleton syntax. |
| **Refine active voice (`We` for author actions, phenomenon/model for findings)** | **4/8** | Opus, Sonnet, Terra, Hydrogen | **Adopt.** Prevents monotonous `"We found… We found…"` and keeps other teams' work from turning into `"we"`. |
| **Ship a source-vs-edited invariant diff script & fix `check_tier1.py` blind spots** | **6/8** | Fable, Opus, Sonnet, Astra, Sol, Terra | **Adopt.** Add `skill/sci-edit/scripts/diff_invariants.py` (added/removed numerals, citations, pointers, `{.Cxx}` spans, exclusivity words, UK↔US drift); fix `check_tier1.py` (`UK ↔ US`, `Fig. S2` splitter, `@fig-` cleaning, technical-sense exemptions). |

## 2. Deliberate rejections and deferrals

Not every suggestion improves the skill. Four proposals were intentionally rejected or deferred:

1. **Rejected: removing `point-first`, `avoid figure-led openings`, `one-primary-metric`, and `connected prose over bullet dumps` defaults (Terra #5).**
   *Why:* Terra rightly caught that treating these as rigid universal mandates breaks Methods and ranked lists. Deleting them entirely, however, would discard the core rules confirmed across Barry's blind reads (`decisions.md`, 12 Nov & 29 Nov) that produced the skill's main readability gains. Resolution: retain them explicitly as **defaults for Results, Discussion, and briefs**, with explicit Methods/ranked-list exemptions and `"in general, not strictly"` judgement when dual metrics or a scannable list serve readers better.
2. **Rejected: mandating redline + multi-column disposition tables on every short edit (Sonnet #2).**
   *Why:* Heavy administrative output on a 120-word paragraph pasted into chat slows interactive work and introduces clutter. Resolution: scale output to the edit — omit `### Change record` for light single-paragraph trims with zero substantive drops, require it whenever numbers, caveats, pointers, terms, or bindings change, and integrate natively with `scrivmark` / Track A coverage tables when present.
3. **Rejected: adding a trailing participial-clause (`", making …"`) ban or target (Carbon #2; counter-evidence from Opus §3).**
   *Why:* Opus checked our `iter-04` data and showed two of six `participle_tails` hits in `check_tier1.py` were false positives; the four real occurrences across 51 sentences (~8%) already match the exact 8% median of award-winning papers in `gulucaptain/best-paper-writing-skill`. Adding a rule against a non-problem would re-introduce accretion.
4. **Deferred (out-of-repo): editing `research-advisor/workflows/A-manuscript-rescue.md` and `living-paper/references/products.md` (Opus #5).**
   *Why:* Both live outside `BWBrook/sci-writer`. Instead, `sci-edit` now states its integration accurately (an optional craft skill that complements Track A/B and `scrivmark` without claiming automatic invocation), and the two cross-repo cleanups are logged as explicit follow-ups for Barry.

## 3. Methodological corrections acknowledged

- **Iteration 4 was not strictly held out (Sonnet §3):** `micro-iter4` and `v0.4` were authored in the same session and committed together (`c53ad01`), and four `v0.4` rules directly reflected defects visible in `m12`, `m16`, and `m18`. We therefore treat `iter-04` as developmental feedback rather than held-out proof of generalisation.
- **Opus's live two-section Codex stress test (`methods-analyses.md` and `limitations.md`):** Exposed four real whole-section regressions caused by `v0.4` — deleting `"Four diagnostics..."` framing, renaming defined term `"primary 73-species panel"`, paraphrasing 23-occurrence technical term `"quiet interval"` via the watchlist, and dropping `"before X4 was scored on it"` while merging caveats without logging the cuts. Re-running those exact two sections plus a held-out review/structured-abstract check under `v0.5.0-rc` is our immediate regression gate before calling `v1.0.0` ready.
- **Cross-model & whole-document evaluation:** Freezing `v1.0.0` should be paired with a true held-out test across multiple model families (Codex + Claude + Gemini) using undirected prompts on a full article (with Methods, displays, and structured abstract) and a complete two-page brief.

## 4. `v0.5.0-rc` post-refactor verification (6 December 2026)

1. **Bundled `skill/sci-edit/scripts/diff_invariants.py` + `evals/sci-edit/tools/check_tier1.py` (8/8 unit tests passed):**
   - Caught Opus's tampered `m11` probe (`+21.4%`, `+13.45`, `-18.9%`, `-14.45`) and `v0.3`'s `m15` fidelity slip (`+0.05`, `-0.0076`, `-0.047`).
   - Caught bidirectional `UK <-> US` spelling drift, dropped `[428.8]{.C27}` claim bindings and `[@key]` citations, and added exclusivity words (`only`, `never`).
   - Verified zero false watch-word hits on `hump-shaped`, `landscape genetics`, `robust standard errors`, and `quiet intervals`, fixed `Fig. S2` sentence splitting, aligned `**[CRITICAL]**` / `**CRITICAL**` review parsers, and confirmed zero high-risk flags on faithful `m13` `v0.4`.
2. **Cross-lab full-section Codex (`gpt-6.2-sol`) stress test re-run on Opus's exact two inputs (`methods-analyses.md` and `limitations.md`):**
   - **All five `v0.4` regressions fixed on first run** with zero eval-snippet leakage into `skill/sci-edit/`:
     - All numbers, all 18 `{.Cxx}` claim spans, citations, spelling variety, and Table 2 preserved (`0` added, `0` removed).
     - Methods preserved `"Four diagnostics..."` framing (with clean 4-item list), preserved canonical term `"primary 73-species panel"`, and cut `"We"` openers from 18 (`v0.4`) to 8.
     - Limitations preserved `"Three limitations matter most"` + `First/Second/Third` ranking, preserved `"before X4 was scored on it"`, preserved `"quiet interval"`, and kept closing minor caveats distinct.
     - Both sections emitted accurate, concise `### Change record` footers (including a proposal to move DOI/repair plumbing to a supplement table `[verify destination]` and flagging an unverified Table 2 wording ambiguity without silently editing the table).
3. **`review`-mode regression + held-out structured abstract check (isolated Gemini 4 Neon subagent):**
   - `06-student-camera-trap.md`: `1 CRITICAL` (`19/24 = 79.2%` vs `75%`), `6 MAJOR`, `3 MINOR`, `2` untagged Content notes; treated `48` vs `46` stations cautiously without assuming a typo; left acceptable Methods passive unflagged; zero `ignored`/`overlooked` substitutions. (Residual note: 1,261 words on a 200-word fault-dense excerpt when all 6 distinct planted `MAJOR` errors are printed in full.)
   - `07-abstract-no-result.md`: **`1 CRITICAL` only** (missing main result — eliminated `v0.4`'s 4-`CRITICAL` inflation), `6 MAJOR` (flagging hyperparameter clutter `18 covariates`/`10,000 trees` and one-off `BRTs` while preserving defining `312 survey plots`/`four decades`), Pass 3 marked skipped.
   - `08-clean-control.md`: **`0 CRITICAL`, `0 MAJOR`, `0 MINOR`** (restraint intact; 319w).
   - Held-out CONSORT-style structured trial abstract (`Background / Methods / Results / Conclusions`, 158w): **`0 CRITICAL`, `0 MAJOR`**, `2` optional `MINOR` tweaks; correctly accepted omitted Move 1 field intro, CONSORT denominators (`32 catchments`, `16`/`16`, `all 32 analysed`), and inconclusive CI spanning zero.
4. **Skill size & hygiene:** `480` lines / `3,710` words across all four Markdown files (down from `492` lines / ~`3,900` words in `v0.4` despite adding whole-document triage, section exemptions, light `line-edit`, structured abstracts, and `### Change record`), `0` em-dashes, `0` broken local paths.


# `sci-draft` `v0.3.0-dev` — Nine-Model Cross-Lab External Review Synthesis & Adjudication

- **Date:** 16 December 2026
- **Target reviewed:** `skill/sci-draft/` `v0.3.0-dev` (`d00f7c2`, 4,367 words across four Markdown files + `scripts/draft_check.py`)
- **Reviewers (9 independent, uncoordinated threads across 3 labs):**
  - **Anthropic Claude:** Opus 5.5 (`claude-opus-5-5`, with live probes), Fable 5.2 (`claude-fable-5-2`, with measured probes), Sonnet 5.5 (`claude-sonnet-5-5`, with 7 script/draft probes).
  - **OpenAI Codex:** Astra (`gpt-6.3-astra`, with reproduction script), Sol (`gpt-6.2-sol`, with local probes), Terra (`gpt-6` series, with in-memory probes).
  - **Google Gemini:** Carbon (Gemini 4 Carbon, with probes), Hydrogen (Gemini 4 Hydrogen, with probes), fresh Neon (Gemini 4 Neon, independent thread with probes).
- **Adjudicator:** Google Gemini 4 Neon (editorial authority granted by Barry W. Brook).

## 1. Unanimous & High-Consensus Findings

Every one of the nine reviewers affirmed the core architecture (selection, omission, and argument ordering before prose generation; one unified voice; fresh standalone brief), and **9 of 9 converged independently on the same central diagnosis**:

> *"v0.2 and v0.3 did to the skill what the founding note says happened to the manuscripts: each slip the audit found became a new rule."* — Claude Opus 5.5

Measured across the eval record (`iter-01-terra-prisca.md`, `iter-02-silurian-f3.md`, `v03-sol-check.md`), skill size grew `3,728w -> 4,086w -> 4,367w` while single-pass error counts in Sol's F3 audit did not fall (`Terra 3 -> 5`, `Neon 14 -> 14`; and Opus, Fable, Sonnet, Astra, and Sol all independently discovered that Sol scored the byte-identical Neon baseline at `14` errors in Iteration 2 and `10` in the `v0.3` replay, showing narrow Sol counts sit inside auditor noise). Meanwhile, `v0.2–v0.3` triplicated rules across files, created internal rule conflicts, left `research-advisor` and `living-paper` seams misaligned, and shipped nine reproducible bugs in `scripts/draft_check.py`.

## 2. Adjudication: Adopted, Adapted, and Declined

### Adopted decisively into `v1.0.0-rc`

1. **~38% consolidation & single-source deduplication (9/9 consensus):**
   - Pruned the skill from **4,367 words** to **~2,650 words** across the four Markdown files.
   - Made `SKILL.md` a lean router + five non-negotiable guardrails (each stated once, positively, with zero F3/`terra_prisca` patch lists or `"Unlike ML-conference skills..."` prose).
   - Deleted the 28-line Step 4 four-hazard audit treatise in `blueprint-and-audit.md` §3.2 (replacing it with a lean writer check and leaving exhaustive truth-checking to `research-advisor` Stage A4).
   - Removed all cross-file repetitions of guardrails from `article-craft.md` and `brief-craft.md`.
2. **Claim Index exact-quantity column + Headline Crosswalk (Opus, Fable, Sol, Astra, Neon):**
   - Added interpretation contracts (e.g. `estimands.md`) explicitly to Step 1 intake.
   - Added `Measured quantity (verbatim from ledger/contract)` to the Claim Index and a compact **Headline Crosswalk** in the handover (mapping each Claim Index row beside its exact wording in Title, Abstract, owning paragraph, and Brief) paired with Astra's one-line check (*"Does the comparison still hold at the precision the reader sees?"*).
3. **Generalised closing-disclaimer rule & fixed over-corrected "positive" mandates (Opus, Fable, Sonnet, Astra, Sol, Terra, Carbon):**
   - Extended the ban on negative disclaimer endings (`"These results do not establish X, Y, or Z"`) from Abstracts alone to **Abstract, Discussion, and Brief** (Opus, Sonnet, and Astra all caught Terra's v0.3 brief moving the disclaimer onto its final line!).
   - Adopted Astra's rule (*try deleting the last sentence if it only repeats a qualification*) and dropped the compulsory `"positive practical implication"` / `"never 'X is not Y'"` bans that misfire on null/bound studies and invite stock recommendations.
4. **Proportional planning, host-aware handover, and `research-advisor` / `living-paper` seam alignment (9/9 consensus):**
   - Split into **Full mode** (whole articles: Decision Blueprint + compact 4-field Argument Plan for Results/Discussion only, skipping Methods and importing any caller-locked spine) and **Light mode** (standalone briefs, single sections, Stage A2 multi-arc drafting: message, Claim Index, key omissions/terms).
   - Dropped `"An empty cut list means selection has not happened"` and `"refuse unscheduled numbers unless you update the skeleton first"`; restricted Cut List rows to *item name -> destination* (preventing Neon's 756-word handover bloat).
   - Made handover **host-aware**: write to the caller's coverage file (e.g. `output/FINAL-coverage.md`) or a sidecar `<draft>-notes.md` so notes never leak into `makedoc`/Quarto builds or trigger `sci-edit/scripts/diff_invariants.py` false positives; append `### Drafting notes` inline *only* for chat-only output.
   - Clarified fresh-context `sci-edit` in `review` mode so the lead writer keeps voice ownership; promoted literal nouns and Barry's confirmed AI-tic patterns (stacked `"not X, but Y"` pivots, announce-then-explain colons, hollow metaphors, `"we"` discipline in syntheses) once into `SKILL.md` for Claude/cross-lab portability.
   - Repaired the worked seagrass example (consistent terms + explicit control denominator) and added one brief finished prose specimen.
5. **Domain generality & resolved craft conflicts (Opus, Fable, Sonnet, Sol, Terra, Carbon, Hydrogen, Neon):**
   - Resolved `concrete-before-abstract` vs `point-first`: open pattern/comparison paragraphs with the point stated concretely (naming the case in that sentence); scene-setting or mechanism paragraphs may open on the concrete object.
   - Resolved inline-conditionality vs qualify-once-per-regime: exact computed subject applies everywhere; regime conditions are established once at subsection/Abstract entry rather than repeated in every sentence.
   - Added a 3-row article-type map covering **Empirical IMRaD** (including Methods-last venues), **Methods/Modelling/Software** (equations introduced in words, formulation/simulation exempt from numeral trimming), and **Synthesis/Perspective**, noting that reporting standards (CONSORT, PRISMA, ARRIVE) override number budgets.
   - Aligned `brief-craft.md` with `living-paper`: two rendered A4 pages *including* displays, byline, date, repo link, contributors, and sources (~650–850 prose words planning estimate with one display); deleted quotable template headings (`"Where the evidence stops"` had leaked into 4/6 with-skill briefs); put **limits before implications**; explicitly permitted dropping secondary sub-questions and adding logged plain textbook glosses; kept non-duplication for tables while allowing one decisive comparison in both prose and a self-contained display.
6. **All 9 verified `scripts/draft_check.py` bugs repaired (9/9 consensus):**
   - Stripped `#`–`######` headings into blank lines before block splitting (fixing dropped tight paragraphs).
   - Aligned `total_words` and `section_words` (keeping short prose paragraphs and blockquote leads) and added `table_words` + `total_with_tables` (checked under `--brief`).
   - Collapsed uncertainty spans (`95% CI a–b`, `± sd`, `SD = x`, `IQR a–b`) into one anchor numeral count; protected `n = 2000` from year-stripping.
   - Added stdlib CSL-YAML (`refs.yaml`) parsing alongside `.bib`, fixed trailing punctuation on `@Smith2020.`, caught `[-@Key]`, ignored `@sup-`/`@app-`, and reported `citations_checked` + `bib_supplied`.
   - Scrubbed markup, fenced code, citations, and display pointers before counting semicolons and dashes (`—`, `---`, ` – `).
   - Fixed `split_sentences()` for `*italic*`, `` `code` ``, digits, closing quotes, initials, and `s.d.`/`ca.`/`sp.`/`spp.`/`U.S.`, and lowered choppy-fragment threshold from `< 15w` to `< 10w`.
   - Supported `#`-level sections and broadened `is_methods_section` (excluding `results|discussion|comparison|implications` false matches).
   - Replaced geology-skewed `BRIEF_SHORTHAND_RE` with a domain-general undefined-acronym check plus digit-attached specialist units (zero false positive on `"Ma et al."`).
   - Matched `#{2,3}` in `FOOTER_RE`, broadened `RAW_CLAIM_ID_RE` (`(C01; C03)`, `(C04–C06)`, `[C07]`), reported body vs handover `[TODO]`s separately, and documented installed-skill script path invocation.

### Declined or deferred (with reasons)

- **Multi-lab held-out ablation (Blueprint+Skeleton vs craft-only) + further human blind rounds before `v1.0` (Opus #5, Sonnet #5, Astra, Sol, Terra):** Barry explicitly noted we have hill-climbed human readability far enough and wants to use `sci-draft` on live projects (`mini` + `research-advisor`) where downstream Stage A4/A5 critics handle exhaustive truth-checking. Making the paragraph plan proportional/optional already eliminates ceremony overhead. Instead, we run **one targeted Claude Sonnet 5.5 non-palaeo verification** (testing the previously untested lab outside Earth-system/palaeobiology with zero additional reading burden on Barry) before stamping `v1.0.0`.
- **Hard numerical `WARN` ceilings on Abstract numerals or semicolons in `draft_check.py` (Sonnet #2, Carbon §3):** Kept `draft_check.py` reporting clear counts strictly as places to inspect rather than hard thresholds that encourage mechanical gaming.
- **Requiring a fresh-context subagent cold read inside every standalone run (Sonnet #4):** Kept cold-read as an author self-check with an explicit recommendation to use a fresh-context reader/subagent when available (since single-shot agents cannot always spawn subagents).

## 3. Pre-Freeze Cross-Lab Non-Palaeo Verification (Claude Sonnet 5.5 on `dwarf_nova`)

To test the pruned `v1.0.0-rc` skill on the one previously untested lab (**Anthropic Claude Sonnet 5.5**, `claude-sonnet-5-5`) and outside both Earth-system and palaeobiology domains (**astrophysics**: `dwarf-nova-memory` SS Cygni outburst forecasting, `local/harvest/dwarf_nova_main.md`), we ran a paired fresh drafting test (Article Title + Abstract + standalone Two-Page Brief + sidecar handover, `with` vs `no-skill`):

- **Claude `with` vs `no-skill`:**
  - **Abstract:** `209w`, `19.0 w/s`, `0 >35w`, `0` dashes, `0` semicolons, `0` dense-numeral paragraphs (vs `1` in `no-skill`), closing cleanly on the post-2018 observational test with zero defensive disclaimer.
  - **Brief:** `778w prose + 20w table = 798w` (cleanly inside the two-page A4 budget with `living-paper` metadata line included), `0` bold bullets, `0` em-dashes, `0` semicolons, `0 >35w` sentences, study-specific headings (`A star that flares about every seven weeks`, `Limits on the answer`, `What would settle it` — zero template cloning), limits placed before implications, and zero leaked internal dialect (`X4`, `M0/M2/M3`, `decisive-faint clock`). By contrast, `claude-noskill` ran `948w prose + 26w table = 974w` (over budget), used 2 bold-lead-in bullet clusters and 1 `>35w` sentence, and leaked internal `"decisive-faint clock"` and `"None"` parser dialect.
  - **Sidecar handover:** Produced a tight 5-row **Headline Crosswalk**, concise `item -> destination` **Cut List**, **Canonical Term Map**, and explicit **Verification / gloss list** (logging added textbook glosses, derived `7×` ratio, and unverified PDF fit).
  - **Script polish caught by run:** Lowercased inline-code placeholders (`code`/`eqn`/`math`), stripped `[TODO]` markers before undefined-acronym scanning, and restricted undefined-acronym checks to `>= 3`-letter acronyms plus explicit 2-letter statistical shorthand (`OR`/`HR`/`RR`/`LR`) so variable-star designations (`SS Cygni`) produce zero false positives.

## 4. Companion Seam Polish (`BWBrook/research-advisor`)

- Per Astra, Sol, and Terra's seam catches, add one explicit line in `research-advisor/workflows/A-manuscript-rescue.md` Stage A5 noting that the three scientists also verify the finished `brief.md`'s headline prose and table headings against the settled evidence alongside ledger auditing (and update Stage A3a's summary of `sci-draft` to reflect the leaner proportional workflow).

Stamped **`sci-draft` `v1.0.0`** (`3,146` words across four Markdown files, zero em-dashes, zero domain-specific leaks, 12/12 adversarial `draft_check.py` tests passing), installed globally in `~/.claude/skills/sci-draft/`, and synced across Claude, Codex, and Gemini (including `mini`).

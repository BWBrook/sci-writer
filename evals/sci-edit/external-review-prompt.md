# Common External Review Prompt for `sci-edit` (v0.4)

Designed for independent threads across **Fable, Opus, Astra, Sol, Terra, Carbon, and Argon**.
Copy everything below the horizontal rule verbatim into each fresh thread.

---

Please conduct an independent, read-only editorial and technical review of our draft Agent Skill **`sci-edit` (v0.4)** in `/Users/bwbrook/work/sci-writer` (`BWBrook/sci-writer`, branch `main`). Do not edit any files in the repository.

### Context and scope

Barry W. Brook is building two portable, cross-lab Agent Skills (used across Claude, Codex and Gemini) to improve the human readability of scientific journal articles and two-page plain-language briefs without losing scientific fidelity:

1. **`sci-edit`** (the skill you are reviewing): reviews existing drafts (both AI-authored drafts and human student drafts) and rescues AI-accreted scientific prose before human last-author review or `scrivmark` revision.
2. **`sci-draft`** (not yet built): will write clean first drafts *de novo* from settled evidence.
3. Macro multi-agent orchestration (Track A multi-writer rescues, Track B/C project completion) lives separately in `BWBrook/research-advisor` (at `/Users/bwbrook/git/research-advisor` if present on your machine). `sci-edit` is deliberately a **craft skill** meant to complement that harness, not replace or fight it.

`sci-edit` was drafted and hill-climbed from v0.1 to v0.4 by Google Gemini 4 Neon across four blind snippet iterations (Barry as blind human oracle, OpenAI Codex `gpt-6.2-sol` as blind Tier 1 fidelity auditor). Single-paragraph rescue quality has now plateaued at high quality (`iter-04.md`), so we are pausing iteration to get seven independent, uncoordinated critiques before freezing v1.0.

### Files to read

**Required (the skill itself):**
- `/Users/bwbrook/work/sci-writer/skill/sci-edit/SKILL.md`
- `/Users/bwbrook/work/sci-writer/skill/sci-edit/references/ai-rescue.md`
- `/Users/bwbrook/work/sci-writer/skill/sci-edit/references/review-passes.md`
- `/Users/bwbrook/work/sci-writer/skill/sci-edit/references/abstract-review.md`

**Recommended (design intent, evidence base, and eval record — skim as needed):**
- `/Users/bwbrook/work/sci-writer/docs/founding-note.md`
- `/Users/bwbrook/work/sci-writer/docs/decisions.md`
- `/Users/bwbrook/work/sci-writer/evals/sci-edit/results/iter-01.md` through `iter-04.md`
- `/Users/bwbrook/work/sci-writer/evals/sci-edit/tools/check_tier1.py`
- `/Users/bwbrook/work/sci-writer/docs/sources/others-skills.md` (how `sci-edit` compares with `labarba/sciwrite`, `gulucaptain/best-paper-writing-skill`, and five earlier skills)
- Optional, if available on this machine: `/Users/bwbrook/git/research-advisor/AGENTS.md` (to check fit with Track A/B workflows).

### Your mandate

You have **full editorial freedom**. Neon will read all seven reviews together and decide what to adopt, adapt, or leave aside on the merits. Do not hedge or flatter: polite agreement wastes everyone's time. The most useful review spots real failure modes, internal contradictions, blind spots, bloat we should delete, or ways the skill will misfire in practice.

Consider whichever angles matter most to you — for example:
- **Architecture and mode boundaries:** Is the four-mode design (`review`, `abstract-review`, `targeted`, `rescue`) clean, or do modes overlap, conflict, or omit an important real-world use case (e.g., editing a human student's draft vs an AI-accreted draft, or editing a whole section vs a full manuscript)?
- **Full-manuscript scaling vs micro-eval overfitting:** `v0.2`–`v0.4` were hill-climbed primarily on single-paragraph snippets (`m01–m18`). What will break, drift, or fail when an agent applies `sci-edit` to a 6,000-word article or a full two-page brief (e.g., cross-section repetition, narrative arc, figure/table pointer relocation, inconsistent terminology, context bloat, over-cutting Methods)?
- **Rule conflicts, backfires, and "kill your darlings":** Where do rules fight each other (e.g., active voice vs objectivity, cutting numbers vs fidelity, forest-first openers vs exact qualification, watchlist rules causing awkward circumlocutions)? What in `SKILL.md` or `references/` is dead weight, redundant, or over-specified and should be **cut** to sharpen agent compliance?
- **Cross-model portability:** Will Claude, Codex, and Gemini models interpret these instructions consistently? Are there parts tuned implicitly to one model family's habits that will misbehave on another?
- **Review mode vs Rescue mode maturity:** `review-passes.md` and `abstract-review.md` have only had one evaluation pass (`iter-01`, three snippets), while `ai-rescue.md` had four. What gaps remain in the review/abstract side?
- **Evaluation blind spots:** What critical failure modes did `iter-01`–`iter-04` and `check_tier1.py` never test?
- **Optional concrete stress-test:** If a specific rule looks fragile, feel free to illustrate with a short concrete failure case (real or realistic) showing how a literal-minded agent following the skill would go wrong.

### Output format

Keep your review concise, direct, and high-signal (~600–1,200 words). Start by naming your **model/system** so cross-lab patterns can be tracked, then use whatever structure best serves your critique — ideally covering:
1. **Overall verdict** (3–5 sentences: what works best, what worries you most, and whether `v0.4` is close to v1.0 or needs structural work).
2. **Highest-leverage changes (ranked, up to 5)** — explicitly include things to **delete or simplify**, not only things to add; cite file and section.
3. **Scaling risks, cross-model traps, and evaluation blind spots** (what breaks on full papers, student drafts, or non-ecology fields).
4. **Targeted line/rule notes** (optional, brief).

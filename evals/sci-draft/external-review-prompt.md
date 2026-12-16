# Common External Review Prompt for `sci-draft` (v0.3.0-dev)

Designed for independent threads across **Fable, Opus, Sonnet, Astra, Sol, Terra, Carbon, and Hydrogen** (or whichever subset you choose).
Either paste the short launcher prompt below or copy everything below the horizontal rule into each fresh thread.

---

Please conduct an independent editorial and technical review of our draft Agent Skill **`sci-draft` (v0.3.0-dev)** in `/Users/bwbrook/work/sci-writer` (`BWBrook/sci-writer`, branch `main`). Treat `/Users/bwbrook/work/sci-writer` as strictly **read-only** (do not edit any files in the repository), and write your finished review to the shared folder outside the repository as specified under **Delivery** below.

### Context and scope

Barry W. Brook is building two portable, cross-lab Agent Skills (used across Claude, Codex, and Gemini) to make AI-written scientific journal articles and two-page plain-language briefs genuinely enjoyable and clear for a human reader without losing scientific fidelity:

1. **`sci-edit` (`v1.0.0`, frozen and installed):** reviews existing drafts and rescues AI-accreted scientific prose before human last-author review or `scrivmark` revision.
2. **`sci-draft` (`v0.3.0-dev`, the skill you are reviewing):** composes clean, engaging first drafts of journal articles and two-page plain-language briefs *de novo* from settled evidence (claims ledgers, synthesis documents, summary tables, figures, and verified bibliographies).
3. Macro multi-agent orchestration and independent cross-lab truth-checking live separately in `BWBrook/research-advisor` (at `/Users/bwbrook/git/research-advisor` if present on your machine) alongside `living-paper`. `sci-draft` is deliberately a **drafting craft skill** — its job is humanising first drafts and getting structure, selection, and voice right, while downstream cross-checking lanes catch single-pass numerical or estimand slips.

`sci-draft` was drafted and iterated from `v0.1` to `v0.3.0-dev` by Google Gemini 4 Neon across two controlled cross-lab evaluations (Gemini 4 Neon and OpenAI Codex Terra `gpt-6.1-terra` as primary writers; OpenAI Codex Sol `gpt-6.2-sol` as blind full-manuscript fidelity auditor; Barry as blind human oracle):
- **Iteration 1 (Track B synthesis, `terra_prisca`):** Barry 3–3 (Neon 2–1 `with`, Terra 1–2 `with`); Sol 3–1 `with` (Briefs 2–0 `with`). Revealed opposite compression habits across models (Neon improved sharply on prose craft but softened conditions; Terra over-pruned concrete anchors and model names).
- **Iteration 2 (Track A raw ledger/estimands, `silurian_plants` F3):** Barry **2–0 `with`** on human readability and brief pitch (and caught an AI-tic negative disclaimer closing Abstracts), while Sol picked `no-skill` 4–0 on strict estimands.
- **`v0.3.0-dev` verification (Sol-only on F3):** Fixed the Abstract-closing tic, Terra brief over-pruning (Terra brief flipped to a Sol win), Neon brief readability (`21.5` w/sent, 0 `>35w` sentences, 0 em-dashes), and invented chronology.

We are now pausing hill-climbing to gather independent, uncoordinated critiques across labs before freezing `sci-draft` `v1.0.0`.

### Files to read

**Required (the skill itself):**
- `/Users/bwbrook/work/sci-writer/skill/sci-draft/SKILL.md`
- `/Users/bwbrook/work/sci-writer/skill/sci-draft/references/blueprint-and-audit.md`
- `/Users/bwbrook/work/sci-writer/skill/sci-draft/references/article-craft.md`
- `/Users/bwbrook/work/sci-writer/skill/sci-draft/references/brief-craft.md`
- `/Users/bwbrook/work/sci-writer/skill/sci-draft/scripts/draft_check.py`

**Recommended (design intent, companion skill, and eval record — skim as needed):**
- `/Users/bwbrook/work/sci-writer/docs/founding-note.md`
- `/Users/bwbrook/work/sci-writer/docs/decisions.md`
- `/Users/bwbrook/work/sci-writer/evals/sci-draft/results/iter-01-terra-prisca.md`
- `/Users/bwbrook/work/sci-writer/evals/sci-draft/results/iter-02-silurian-f3.md`
- `/Users/bwbrook/work/sci-writer/evals/sci-draft/results/v03-sol-check.md`
- `/Users/bwbrook/work/sci-writer/skill/sci-edit/SKILL.md` (to check seam/consistency with the frozen editing skill)
- Optional, if available on this machine: `/Users/bwbrook/git/research-advisor/AGENTS.md` and `workflows/` (to check lane separation with Track A/B/C orchestration and truth-checking).

### Your mandate

You have **full editorial freedom**. Neon will read all reviews together and decide what to adopt, adapt, or leave aside on the merits. Do not hedge or flatter: polite agreement wastes everyone's time. The most useful review spots real failure modes, bloat we should delete, rule conflicts, domain overfitting, or ways the skill will misfire in practice.

Consider whichever angles matter most to you — for example:
- **Humanising prose vs defensive bloat ("kill your darlings"):** At ~4,367 words across four Markdown files, did the `v0.2`–`v0.3` fidelity fixes push `sci-draft` back towards a stiff, defensive checklist? Remember that `research-advisor` already runs independent cross-checking after drafting. What in `SKILL.md` or `references/` is dead weight, redundant, or over-protective and should be **cut or simplified** so first drafts stay crisp, concrete, and enjoyable to read?
- **Domain generality:** Both eval cases were Earth-system / deep-time palaeobiology studies. Are any rules, examples, terminology, or `draft_check.py` heuristics accidentally tuned to those domains? What will break or feel awkward on empirical ecology, statistical methods papers, software/modelling papers, or other sciences?
- **Blueprint & Skeleton pragmatism:** Does the Decision Blueprint + 1-line-per-paragraph Argument-Ordered Skeleton + `### Drafting notes` handover genuinely help frontier writers across labs, or does it add ritual overhead or rigid "formulaic" structure?
- **Cross-model portability:** `v0.1`–`v0.3` were tested on Gemini 4 Neon and Codex Terra (`gpt-6.1-terra`), not yet on Claude (Opus/Sonnet/Fable) or Codex Sol/Astra. Where will instructions behave inconsistently or backfire across labs?
- **Two-page brief craft (`brief-craft.md`):** Does `brief-craft.md` hit the right balance between plain, engaging explanation and scientific precision, or do its rules induce timid, generic, or repetitive briefs?
- **Seam with `sci-edit`, `living-paper`, and `research-advisor`:** Are there contradictions, duplicated rules, or awkward handoffs (e.g. deferred `[value]{.C01}` bindings, `### Drafting notes`, Track A vs Track B workflows)?
- **Script quality (`scripts/draft_check.py`):** Any false positives, missed edge cases, or over-specific regexes (such as `BRIEF_SHORTHAND_RE`) that should be fixed or simplified?
- **Optional concrete probe:** If a specific rule looks fragile, feel free to test or illustrate how a literal-minded agent would trip over it.

### Delivery & output format

- **Where to save:** Write your review as a Markdown file to `/Users/bwbrook/shared/sci-writer/sci-draft_review_<model>.md`, using your lowercase short model name (`fable`, `opus`, `sonnet`, `astra`, `sol`, `terra`, `carbon`, `hydrogen` — e.g., `sci-draft_review_opus.md`). If you run an optional concrete probe and save supporting artefacts, place them in `/Users/bwbrook/shared/sci-writer/sci-draft_review_<model>_evidence/`.
- **Strict independence:** Do **not** read any other `sci-draft_review_*` files in `/Users/bwbrook/shared/sci-writer/` before writing your review, and do **not** modify any file inside `/Users/bwbrook/work/sci-writer`.
- **Format:** Keep your review concise, direct, and high-signal (~600–1,200 words). Start by naming your **model/system** (including model ID/version if known) so cross-lab patterns can be tracked, then use whatever structure best serves your critique — ideally covering:
1. **Overall verdict** (3–5 sentences: what works best, what worries you most, and whether `v0.3` is close to `v1.0` or needs structural simplification).
2. **Highest-leverage changes (ranked, up to 5)** — explicitly include things to **delete or simplify**, not only things to add; cite file and section.
3. **Domain-generality, cross-model, and `research-advisor` seam risks.**
4. **Targeted line, rule, or `draft_check.py` notes** (optional, brief).

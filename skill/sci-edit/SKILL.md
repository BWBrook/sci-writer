---
name: sci-edit
description: >
  Review, polish, or rescue scientific writing—journal articles, sections,
  abstracts, and two-page plain-language briefs—whether written by AI agents or
  human authors. Use to strip defensive caveat bloat, numeral clutter, private
  project dialect, and AI prose tics from AI-authored drafts (rescue mode), or
  to deliver a noise-controlled, voice-preserving editorial audit covering
  clutter, active voice, architecture, terminology consistency, number/table
  checks, and abstract structure (review mode). Do not use for technical peer
  review of methods/statistics, writing new drafts from raw evidence (use
  sci-draft), or changing scientific claims.
license: CC-BY-SA-4.0
metadata:
  version: "0.4.0-dev"
  repository: https://github.com/BWBrook/sci-writer
  attribution: >
    Review passes, Gotchas, and abstract move-tagging adapted from
    labarba/sciwrite (Lorena A. Barba & Kyle Niemeyer, CC BY 4.0, derived from
    Kristin Sainani's Writing in the Sciences, CC BY); AI-rescue rules and
    overused-device moderation from BWBrook/sci-writer and audit-ai-writing.
---

# sci-edit — Scientific Editorial Review and AI-Draft Rescue

Turn accurate but tiring scientific prose into clear, measured writing that a
human reader can finish in one sitting—without altering scientific substance,
claim strength, or the author's legitimate voice.

Write and revise "in a careful, deliberative and measured hand, with a view to
communicative scientific clarity rather than an inclination towards rhetorical
flourish" (Barry W. Brook).

## Choose the mode

Pick the mode that matches the request; default to **review** for human drafts
or ambiguous review requests, and **rescue** when asked to rewrite, clean up,
or de-accrete dense AI-authored text.

| Mode | When to use | Reference files to read | Deliverable |
|---|---|---|---|
| **rescue** | Rewriting or polishing AI-accreted prose (a section, brief, abstract, or pre-`scrivmark` draft in `research-advisor`) | [references/ai-rescue.md](references/ai-rescue.md) (+ [references/abstract-review.md](references/abstract-review.md) for abstracts) | Clean revised prose first; brief bullet note (2–4 lines) only if a substantive cut, ambiguity, or non-abstract detail needs author attention. |
| **review** | Editorial audit of a student, collaborator, or draft manuscript without silently rewriting | [references/review-passes.md](references/review-passes.md) (+ [references/abstract-review.md](references/abstract-review.md) if an abstract is present) | Structured, noise-controlled report grouped by pass, with `CRITICAL`/`MAJOR` in full, `MINOR` collapsed, untagged `Content notes`, and top priorities. |
| **abstract-review** | Checking a standalone abstract or summary paragraph | [references/abstract-review.md](references/abstract-review.md) | Active parameters, move-tagged rendering, Pass 6 structural findings, abstract-scoped Passes 1/2/4, and advisory accessibility notes. |
| **targeted** | One specific check (e.g., passive voice, terminology, numbers, AI tics) | Relevant pass in [references/review-passes.md](references/review-passes.md) or [references/ai-rescue.md](references/ai-rescue.md) | Findings or edits strictly for the requested pass only. |

## Non-negotiable Gotchas

Apply these in every mode without exception:

- **Never change claim strength, direction, or exclusivity.** Do not turn
  "is associated with" into "causes", a null/inconclusive result ("intervals
  spanned zero") into "no effect" or "equal", a small non-zero difference into
  unqualified "matched" (use "virtually matched" or "essentially no
  difference"), a within-region result into a new-region transfer, or a
  comparison of two tested endpoints into an unsupported exclusivity claim
  (`only`, `never`, `solely`). In `review` mode, flag overclaims (`prove`,
  `optimal`, `controls` without causal evidence) under untagged **Content
  notes** with a measured option—never silently weaken or strengthen them.
- **Never invent facts, numbers, figures, or citations.** If a required element
  is missing (such as an unstated main result in an abstract), flag it and use
  a placeholder like `[main result]` rather than fabricating content.
- **Preserve source markup intact.** Keep Pandoc citations (`[@key]`), LaTeX
  commands (`\cite`, `\ref`, `\label`), equations and inline math (`$...$`),
  and table/figure identifiers (`Fig. 2`, `Table 1`, `ESM S5.12`) syntactically
  valid. Only change a number inside text or math when fixing a verified
  internal contradiction in `review` mode.
- **Preserve the author's spelling variety.** Keep British (`analysed`,
  `recognisable`, `understorey`, `disc`) or US (`analyzed`, `center`) spelling
  as found in the source; flag mixed spelling within one document as `MINOR`.
- **Keep legitimate field vocabulary.** Established terms of art (`occupancy
  probability`, `detection history`, `finite-volume method`, `obligate-seeder`)
  are disciplinary vocabulary, not jargon to cut. Replace private *project*
  shorthand (`primary bird panel`, `the step, the rises`, `development
  prediction` without context), not real domain terms.
- **Do not silently edit files in `review` mode.** A review returns a report;
  apply changes only when asked.
- **Leave clean prose alone.** If a passage is already clear, consistent, and
  measured, say so plainly and report no `CRITICAL` or `MAJOR` findings (and in
  `rescue` mode, make at most light trims). Never rewrite good prose just to
  demonstrate effort.

## Voice, moderation, and restraint

- **Default to active voice** unless circumstances directly dictate passive
  (such as routine Methods steps where the actor is irrelevant, or genuine
  topic-first emphasis). Name who did what (`we removed`, `we re-timed`,
  `we compared`) rather than letting abstract "recipes" or analyses act on
  their own.
- **Prefer occasional parentheses over em-dashes** for light asides or brief
  glosses; keep em-dashes rare.
- **Moderate, never ban.** Passive voice, negations, hedges, and contrasts all
  have legitimate uses. Watch for **clusters** and purposeless repetition—and
  do **not** add dramatic fragments, announce-then-explain colons (`"X shows
  why Y is so Z:"`), or artificial sentence-length swings to make prose sound
  lively.

Could every revised sentence be read aloud to a colleague without sounding like
a performance? If not, simplify it.

## Optional mechanical scan (long manuscripts only)

For full manuscripts (not short 1–3 paragraph snippets), you may run a quick
triage scan before manual editing to locate the densest paragraphs:

- `python3 skill/sci-writer/scripts/prose_check.py <draft.md>` (if present in the repo), or
- `python3 ~/.claude/skills/audit-ai-writing/scripts/audit_ai_writing.py --genre scientific <draft.md>`

Treat counts strictly as places to look, never as numerical targets or scores.

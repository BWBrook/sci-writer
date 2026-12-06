---
name: sci-edit
description: >
  Review, line-edit, or rescue scientific writing (journal articles, sections,
  abstracts, and two-page plain-language briefs), whether AI- or human-authored.
  Use `review` for a voice-preserving editorial audit; use `edit` (`rescue` or
  `line-edit`) to tighten prose without altering scientific substance or claim
  strength. Complements `scrivmark`, `living-paper`, and `research-advisor`. Do
  not use for technical peer review of methods/statistics or drafting new papers
  from raw evidence.
license: CC-BY-SA-4.0
metadata:
  version: "1.0.0"
  repository: https://github.com/BWBrook/sci-writer
  attribution: >
    Review passes, Gotchas, and Nature abstract profile adapted from
    labarba/sciwrite (Lorena A. Barba & Kyle Niemeyer, CC BY 4.0, from Kristin
    Sainani's Writing in the Sciences, CC BY); AI-rescue rules and device
    moderation from BWBrook/sci-writer and audit-ai-writing.
---

# sci-edit: Scientific Editorial Review and Prose Rescue

Turn accurate but tiring scientific prose into clear, measured writing a person
can read in one sitting, without altering scientific substance, claim strength,
or the author's legitimate voice.

Write and revise "in a careful, deliberative and measured hand, with a view to
communicative scientific clarity rather than an inclination towards rhetorical
flourish" (Barry W. Brook).

## Choose the deliverable and scope

Route by **what the user asked to receive**, not by authorship. Default to
**`review`** on ambiguous requests.

| Mode | When to use | Load | Deliverable |
|---|---|---|---|
| **review** | Editorial audit without editing files (default for ambiguous requests, student feedback, or reader's-editor passes) | [review-passes.md](references/review-passes.md) (+ [abstract-review.md](references/abstract-review.md) if an abstract is present) | Noise-controlled report: `CRITICAL` in full, representative `MAJOR` blocks, collapsed `MINOR` one-liners, untagged `Content notes`, and top priorities. |
| **edit (`rescue`)** | Rewriting or de-accreting dense AI-authored sections, articles, abstracts, or two-page briefs | [ai-rescue.md](references/ai-rescue.md) (+ [abstract-review.md](references/abstract-review.md) `edit` rules for abstracts) | Clean prose first, plus a `### Change record` whenever numbers, caveats, pointers, terms, or bindings change. |
| **edit (`line-edit`)** | Tightening a human/student draft or lightly polishing readable prose | [ai-rescue.md](references/ai-rescue.md) (§3) and relevant passes in [review-passes.md](references/review-passes.md) | Locally tightened prose preserving paragraph flow and author voice, plus a brief `### Change record` for non-trivial changes. |

- **Targeted scope:** When asked for one check (passive voice, terminology,
  numbers, or an abstract alone), run only that pass or reference.
- **Files and `scrivmark`:** Never edit files on disk in `review`. In `edit`,
  return prose in chat unless asked to edit in place. Where `scrivmark` is
  active, deliver `review` as anchored comments and `edit` as tracked changes.
- **Lanes and escalation:** Where a lead writer already owns the voice (as in
  `research-advisor` Track A), a reader's editor runs `review` only. If a whole
  section fails structurally (analysis order, equal weight on every sub-result,
  missing argument), say so and recommend a fresh redraft from the evidence.

## Non-negotiable Gotchas

Apply in every mode:

1. **Never change claim strength, direction, scope, or exclusivity.** Keep
   association distinct from causation, inconclusive intervals spanning zero
   distinct from "no effect" or equivalence, and small non-zero estimates
   accompanied by their uncertainty (never collapse them to exact equality or
   unqualified "essentially no difference"). Never add unsupported exclusivity
   (`only`, `never`, `solely`) or round across zero or a statistical threshold
   (e.g., `0.047` -> `0.05`). Flag source overclaims (`prove`, `optimal`,
   `controls` without causal design) with measured options in **Content notes**
   (`review`) or **Change record** (`edit`) rather than silently rewriting them.
2. **Never invent facts, numbers, displays, or citations.** Use bracketed
   placeholders (`[state main finding]`, `[citation needed]`) when substance is
   missing. Never attach an existing `Table X` or `Fig. Y` pointer to trimmed
   numbers unless the source or visible display confirms they live there.
3. **Preserve markup, bindings, and numerical integrity.** Keep Pandoc
   citations (`[@key]`), Quarto cross-refs (`@fig-`, `@tbl-`, `@sec-`, `@eq-`),
   `living-paper` claim bindings (`[value]{.C01}`), LaTeX commands, math
   (`$...$`), and display IDs valid. For verified internal numerical clashes:
   flag and propose the fix with arithmetic shown in `review`; in `edit`, apply
   only when authorised or verifiable from visible data, else keep and flag.
4. **Preserve spelling variety and real technical terms.** Keep British or US
   spelling as found (flag mixed spelling as `MINOR`). Protect established
   domain terms (`occupancy probability`, `robust standard errors`, `landscape
   genetics`, `hump-shaped`) and canonical study terms defined across the
   paper; replace only opaque, undefined internal shorthand.
5. **Respect already-clear sentences without leaving clutter behind.** When a
   passage is already clear and measured, say so plainly (zero `CRITICAL`/
   `MAJOR` in `review`, minimal or no edits in `edit`). Restraint protects
   substance and clean sentences; still break overloaded, semicolon-spliced, or
   defensively padded sentences when asked to edit.

## Voice, moderation, and restraint

- **Active voice by role:** Use direct first-person active voice (`We removed`,
  `We tested`) for author actions and decisions; make the phenomenon or model
  the subject of findings (`Warming raised...`, `Full EcoStack lowered...`).
  Keep routine actor-irrelevant passives in Methods, and never turn another
  team's work into `we`.
- **Define before use:** Introduce unfamiliar terms and study quantities before
  using them.
- **Punctuation and clusters:** Prefer occasional parentheses over em-dashes;
  keep em-dashes and semicolons rare. Moderate clusters of rhetorical padding
  (generic importance inflation, stacked `not X, but Y` pivots,
  announce-then-explain colons, aphoristic closers, hollow metaphor) without
  banning individual words. Never add folksy warmth or staged sentence swings.

Could every revised sentence be read aloud to a colleague without sounding like
a performance? If not, simplify it.

## Optional post-edit invariant check

With shell access, run the bundled zero-dependency diff helper after `edit` to
verify that no numbers, citations, cross-refs, `{.Cxx}` bindings, or spelling
drifted silently, and use its output to verify the `### Change record`:

```bash
python3 scripts/diff_invariants.py <before.md> <after.md>
```

# Rescuing and Line-Editing Scientific Prose (`edit` mode)

Read this file when asked to rewrite, de-accrete, or lightly line-edit existing
scientific text. All Gotchas and voice rules in [SKILL.md](../SKILL.md) apply
and are not repeated here.

## 1. Triage, whole-document map, and invariants

1. **Triage (sections and full drafts):** Mark each passage *leave*,
   *line-edit*, *rescue*, or *redraft*. `edit` is a local craft pass; if a
   whole section runs in chronological lab order with equal weight on every
   sub-result and no coherent argument, say so plainly and recommend a fresh
   redraft from the evidence pack.
2. **Whole-document map (multi-section drafts):** Before editing, sketch a
   3–5 line map of the central question, main answer, key population/scope
   bounds, and canonical study terms (reusing a supplied coverage map or ledger
   if present). Keep canonical study terms fixed across sections.
3. **Passage invariants:** Before rewriting, note every finding, direction,
   null/opposite contrast, regime or post-hoc bound, citation, cross-ref,
   `{.Cxx}` binding, math token, and display pointer that must survive.

## 2. Rescue rules (section-aware)

- **Results and Discussion (point first, condition second, number last):**
  - Open with the scientific finding or mechanism rather than eligibility pass
    counts or `"Figure X shows..."` (put `(Fig. X)` in parentheses). Keep
    sentence 1 faithful to which variable, subset, or combined product
    establishes the claim.
  - **Do not read tables aloud.** Where prose stacks parallel metrics or
    intermediate grid cells, keep the primary metric (with uncertainty or
    interval status) and key endpoints inline. Defer secondary breakdowns only
    to a **verified** display; if unverified, keep primary uncertainty inline or
    flag trimmed values in `### Change record`.
  - State a shared regime, range, or time horizon once instead of repeating its
    endpoints in every sentence. State findings positively where honest.
- **Methods (exempt from numeral trimming and forest-first):**
  - Keep chronological order, eligibility rules, definitions needed to follow
    the comparison, exact replication parameters, and routine passives. Cut
    only dead weight and redundancy.
  - Separate **scientific status** (pre-specified vs post hoc, exploratory,
    chosen to illustrate a case) from **internal drafting history** (`during
    review`, `review-stage check`, fixed output paths): preserve the scientific
    status in plain terms (`selected post hoc`) and strip the workflow diary.
- **Introduction:** Keep funnel order (known -> gap -> approach), not a
  mini-abstract opener on every paragraph.
- **Limitations:** Preserve explicit priority rankings (e.g., a ranked top
  three) when they weight what matters most. Keep caveats in the main text that
  change how readers take a headline result; propose demoting minor caveats or
  audit plumbing to a supplement table in `### Change record`. Convert
  ungrouped 5–10 bullet dumps into thematic prose paragraphs in general (not
  strictly; keep a concise list when structured comparison reads better).
- **Sentence craft and concision:**
  - Tighten rather than bloat, adding words only for a missing definition or
    concrete anchor. Cut empty category-announcing sentences (`"We found errors
    across X, Y, and Z."`) while keeping section-organising framing sentences.
  - Break overloaded 35+ word multi-clause sentences into separate sentences
    rather than splicing with semicolons. Keep short sentences where
    conclusions land without chaining choppy fragments. Keep clean anchor
    numbers instead of awkward verbal paraphrases.
  - Trim rhetorical clusters (generic importance inflation, hollow metaphor,
    padded additive openers, stacked `not X, but Y` pivots,
    announce-then-explain colons, bold-lead-in lists, aphoristic closers) while
    leaving technical senses intact.

## 3. Light `line-edit` (human and student drafts)

Preserve paragraph boundaries, section flow, and author voice. Tighten dead
weight, smothered verbs, actor-hiding passives, buried predicates, and
repetition locally without imposing first-person voice, collapsing intentional
lists, or stripping numbers unless asked.

## 4. Two-page plain-language briefs

Respect the two-page budget. Write calm, concrete, connected prose for a
curious non-specialist, never warm, breezy, or cute. Drop bold-lead-in blocks,
numbered lists, and bare parenthetical claim IDs (`(C01)`) leaking into prose,
while keeping active `[value]{.C01}` bindings unless asked for unbound text.
Replace raw statistical score units with concrete anchors (checking any derived
ratio arithmetically), keep real uncertainty and scope limits visible, and move
administrative rerun plumbing out of the brief (logging it in Change record).

## 5. Final reconciliation and `### Change record`

Re-read cold against the source; on multi-section drafts, align populations,
limits, and canonical terms across Abstract, Results, Discussion, captions, and
brief, cutting duplicate caveat boilerplate. Verify sign-change wording
(`turned positive`, `reversed`) against each period separately, and confirm no
inline figure or table pointer was dropped from a specific example. Run
`scripts/diff_invariants.py` when shell access is available.

Return clean revised prose first. Omit the footer on light single-paragraph
edits with no substantive moves; otherwise append `### Change record`:
- **Numbers trimmed, rounded, or derived** and verified destination (or
  `[verify destination]`).
- **Qualifiers/caveats moved or proposed for supplement demotion.**
- **Term map** for expanded shorthand.
- **Flags:** unresolved contradictions, source overclaims, missing facts, or
  sections recommended for redrafting.

## Worked examples

### Example A: Spreadsheet Results -> primary metric with CIs and honest Change record

*Before:*
> Across the four tested temperature treatments (16, 20, 24 and 28 °C), the
> filtering pipeline removed 112, 134, 189 and 241 corrupted logger records
> (Table S2). Mean metabolic rate rose from 0.41 (95% CI 0.37–0.45) to 0.52
> (0.48–0.56), 0.89 (0.81–0.97) and 1.48 (1.35–1.61) mg O₂ g⁻¹ h⁻¹, while
> log-transformed rates rose by 0.24, 0.77 and 1.28 units and survival fell
> from 98% at 16 °C to 96% at 20 °C, 84% at 24 °C and 51% at 28 °C. Figure 2
> shows the survival and metabolic curves.

*After:*
> Higher temperatures more than tripled mean metabolic rate and nearly halved
> survival across the 16–28 °C range (Fig. 2). After we removed corrupted
> logger records across the four treatments (Table S2), mean metabolic rate
> rose from 0.41 mg O₂ g⁻¹ h⁻¹ (95% CI 0.37–0.45) at 16 °C to 1.48 (1.35–1.61)
> at 28 °C, while survival dropped from 98% to 51% (mostly between 20 °C and
> 28 °C).
>
> ### Change record
> - **Numbers trimmed:** 20 and 24 °C values, per-treatment removed logger
>   counts (112, 134, 189, 241; in Table S2), and log-scale increments (0.24,
>   0.77, 1.28) `[verify that intermediate CIs and log-scale contrasts appear in
>   a table or supplement before submission]`.
> - **Derived ratios:** "more than tripled" (1.48 / 0.41 = 3.61); "nearly
>   halved" (51% / 98% = 0.52).

### Example B: Hollow AI closer -> restraint without fabrication

*Before:*
> These findings underscore the importance of robust multi-species monitoring
> frameworks across a dynamic landscape, although it should be noted that
> model performance was sensitive to a data-cleaning bug fixed before scoring
> and remains subject to several caveats.

*After:*
> [State the specific implication for monitoring design and the main caveat
> that affects how readers should interpret the headline result.]
>
> ### Change record
> - **Removed:** Generic concluding filler and pre-scoring bug-fix plumbing.
> - **Missing substance:** Source named neither a concrete implication nor the
>   caveats; left placeholder rather than fabricating facts.

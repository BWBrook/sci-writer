# Composing the Journal Article (`article-craft`)

Read this file when drafting a journal article (empirical study, methods paper,
or comparative synthesis/perspective) from settled evidence. All guardrails and
voice rules in [SKILL.md](../SKILL.md) apply and are not repeated here.

## Core narrative principles

- **One authorial voice with a clear scientific view.** State plainly what you
  expected, what held, what broke, and what the pattern implies. Passion for
  the science shows in sharp selection, concrete examples, and clear judgement,
  never in hype adjectives (`groundbreaking`, `pivotal`, `crucial`) or folksy
  openings.
- **Translate working-note idioms into plain scientific prose.** Internal
  synthesis documents and research memos often use colloquial catchphrases,
  essayistic shorthand, or prompt-style subheadings (`"what X buys"`,
  `"what stays open"`). Rewrite them in literal, plain scientific
  English rather than lifting them verbatim into titles, subheadings, or claims.
- **Concrete before abstract.** Ground the reader early in what the physical
  system, organism, archive, or equations actually look like before introducing
  formal indices or categorisations.
- **Structure by argument, never by inventory.** In multi-model, multi-site, or
  multi-species studies, organise Results and Discussion around the cross-cutting
  findings and mechanisms, using named cases as vivid proof rather than
  marching mechanically Case 1 -> Case 2 -> ... -> Case N. Put the complete
  case-by-case inventory in a structured summary table.
- **Paragraph craft:** One job per paragraph; open with the paragraph's point;
  carry familiar information first and new information last inside sentences
  so transitions flow without heavy connector spam (`Moreover`, `Furthermore`,
  `Additionally`). Mix natural relational sentences (using `because`, `while`,
  `by`, `which`) with short sentences where conclusions land; avoid chains of
  three or more choppy fragments or 35+ word semicolon-spliced tangles.
- **Connected prose by default.** Prefer well-built paragraphs over bold-lead-in
  bullet lists in running text (use a compact table or short plain list only
  when parallel comparison genuinely reads better).

## Section-by-section guidance

### Title
Write a specific, plain title carrying the core finding, contrast, or handle
(avoid vague `"A study of..."` or `"Towards a framework for..."` openers).

### Introduction
Keep a crisp funnel (typically 3–5 paragraphs; at most 2 sentences of generic
field background):
1. **Concrete scene and stakes:** Open with a sharp physical, empirical, or
   conceptual puzzle that shows why the question matters.
2. **Credited prior work -> specific gap:** Credit specific prior work fairly,
   then state concretely what fails, remains untested, or stays unresolved and
   why.
3. **Approach and preview of the main answer:** State directly what this study
   does (active first person: `We measured...`, `We tested...`) and give a
   concise preview of the main answer so the reader knows where the argument is
   headed (never leave a mystery-novel twist for page 10).

### Materials and Methods (or Study Design / Corpus & Protocol)
Methods are **exempt** from numeral trimming and Results-style headline
inversion:
- Keep chronological, reproducible order with exact eligibility rules,
  definitions, software/data provenance, controls, and replication parameters.
- Use routine passive voice where the actor is irrelevant (`Samples were dried
  at 60 °C`) and direct active voice for analytical choices (`We compared each
  fitted response against...`).
- Preserve scientific status (`pre-specified`, `post hoc`, `exploratory`,
  `illustrative`) in plain scientific terms; strip internal drafting or
  bug-fix diary prose (`during review`, `after fixing output path`).
- For comparative synthesis or replication papers, explain the selection
  corpus, scoring criteria, negative controls, and interpretive-choice rule
  clearly before moving to patterns.

### Results (or Findings / Cross-Model Patterns)
- **Order by scientific importance**, with a brief prerequisite paragraph only
  when the reader needs a coverage or eligibility anchor first.
- **Point first, condition second, number last.** Open each paragraph with the
  finding or pattern, never with `"Figure 2 shows..."`, `"Table 1 lists..."`,
  or administrative pass counts. Put display pointers in parentheses at the end
  of the clause they support.
- **Primary metric + uncertainty inline; parallel grids in tables.** Report an
  effect size with its uncertainty (or concrete anchor counts) and let tables
  carry multi-column breakdowns. Keep decisive quantitative anchors and named
  cases in the prose so selection never thins the argument into vague
  generalities. Establish a shared time horizon or regime once rather than
  repeating it in every sentence.
- **State findings positively where honest,** keeping null or inconclusive
  intervals distinct from equality and preserving opposite-sign contrasts.
- **Avoid interpretation creep** unless writing for a combined `Results and
  Discussion` or synthesis/perspective format where integrated interpretation
  is standard.

### Discussion
- **Open immediately with the main answer** to the question raised in the
  Introduction (never open by restating methods or repeating every result).
- **Explain mechanisms and contrast with prior work:** Interpret *why* the
  patterns arise, what breaks prior assumptions, and where the closest prior
  work agrees or differs.
- **Limitations (one focused subsection, never a sheet anchor):**
  - Keep caveats in the main text that genuinely change how a reader should
    take a headline finding; route secondary methodological caveats and
    exhaustive sensitivity tables to the supplement (and log them in the Cut
    List).
  - Preserve clear priority weighting (e.g., naming the two or three limits that
    matter most) rather than flattening ten unequal caveats into an unranked
    dump.
- **Close on a concrete stance or path forward:** End on what the findings
  change for practice, theory, or future measurement, without stock hype or
  balanced aphorisms.

### Abstract (write LAST, from the settled draft)
- Match the target venue's format (unstructured general-science, compact
  specialist, or structured `Background / Methods / Results / Conclusions`) and
  word ceiling (default ~200–250 words).
- Cover four core elements cleanly: (1) context and specific gap, (2) essential
  design/corpus, (3) main finding with uncertainty, decisive anchors, and any
  load-bearing condition folded positively into the finding sentence itself,
  and (4) a concrete, positive scientific implication or practical takeaway.
- **Never end an Abstract with a defensive disclaimer list** (`"These results
  do not establish X, measure Y, or rank Z"`). Placing negative disclaimers in
  the final sentence reads as an AI tic and weakens the close; keep conditions
  inline where the finding is stated, and end on what the work changes or
  enables.
- Include only numbers that carry the finding or required design denominators
  (such as corpus size or trial allocation). Define any acronym used in the
  abstract itself, avoid one-off convenience acronyms, and keep unglossed
  technical shorthand out of the Abstract and first paragraph (state the
  mechanism in plain words and leave specialised parameter labels for the body).

### Display plans and `living-paper` bindings
- Every figure or table caption opens with the takeaway sentence first, then
  gives the essential setting and units.
- If a figure or table has not been rendered yet, specify a concise `[Planned
  Fig. X / Table Y]` block in `### Drafting notes` stating the claim it carries
  and the exact source data it draws from; never invent result curves or
  unverified values.
- Keep inline `living-paper` bindings (`[value]{.C01}`) out of the initial
  prose draft unless asked to emit a bound manuscript directly; attach or check
  them cleanly after the narrative settles.

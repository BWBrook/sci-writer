# Composing the Journal Article (`article-craft`)

Read this file when drafting a journal article from settled evidence. Guardrails
and voice rules in [SKILL.md](../SKILL.md) apply and are not repeated here.

## Narrative principles

- **One authorial voice with a clear scientific view.** State plainly what you
  expected, what held, what broke, and what the evidence implies. Engagement
  shows through sharp selection and clear judgement, never hype adjectives
  (`groundbreaking`, `pivotal`, `crucial`) or folksy openings.
- **Open concretely and lead with the point.** For pattern or comparison
  paragraphs, open with the finding stated concretely and name the focal case
  in that sentence. For scene-setting or mechanism paragraphs, open on the
  concrete object or process before abstracting.
- **Argue by mechanism or pattern, never by inventory.** In multi-case studies,
  organise Results around cross-cutting findings, using named cases as proof
  and routing the full case-by-case inventory to a structured summary table.
- **Paragraph rhythm:** one job per paragraph; carry familiar information first
  and new information last inside sentences so flow replaces connector spam
  (`Moreover`, `Furthermore`, `Additionally`). Mix natural relational sentences
  with crisp shorter sentences where conclusions land; avoid choppy chains of
  short fragments or 35+ word semicolon tangles.

## Adapt structure to the article type

| Article type | Typical section flow | Special craft note |
|---|---|---|
| **Empirical study** | Introduction -> Methods -> Results -> Discussion (or Methods-last for *Nature*/*PNAS*) | Keep Methods chronological or logical and fully reproducible; keep Results free of interpretation creep. |
| **Methods / modelling / software** | Problem & gap -> Model / Algorithm formulation -> Simulation / Benchmark evaluation -> Application & scaling limits | Introduce equations and notation in words before symbols; formulation and benchmark setup share the Methods numeral exemption. |
| **Synthesis / perspective** | Framing & stakes -> Corpus & protocol -> Cross-cutting findings -> Implications & path forward | Integrated interpretation inside findings is normal; distinguish clearly between prior teams' results and the authors' own synthesis. |

## Section-by-section guidance

### Title
Write a specific, plain title carrying the core finding, contrast, or handle
(avoid vague `"A study of..."` or `"Towards a framework for..."` openers).

### Introduction
Keep a crisp 3–5 paragraph funnel (at most two sentences of generic background):
1. **Concrete scene, puzzle, or failed benchmark** showing why the question
   matters.
2. **Credited prior work -> specific gap** stating concretely what fails,
   remains untested, or stays unresolved.
3. **Approach and preview of the main answer** in active first person so the
   reader knows where the argument is headed before Methods begin.

### Methods (or Formulation / Corpus & Protocol)
Exempt from numeral trimming and Results-style headline inversion:
- Follow logical, reproducible order with exact eligibility rules, definitions,
  data/software provenance, controls, and replication parameters.
- Include all items required by applicable reporting standards (CONSORT,
  PRISMA, ARRIVE) regardless of number budgets.

### Results (or Findings / Benchmarks)
- **Order by scientific importance**, with a brief prerequisite paragraph only
  when coverage or eligibility must come first.
- **Never open a paragraph with `"Figure 2 shows..."`, `"Table 1 lists..."`, or
  administrative pass counts.** Place display pointers in parentheses at the
  end of the clause they support.
- **Establish a shared regime, horizon, or assumption once** when opening a
  subsection rather than repeating it in every sentence. Keep primary metrics
  with uncertainty inline and parallel breakdowns in tables.

### Discussion
- **Open immediately with the main answer** to the Introduction's question
  (never open by restating Methods or repeating every Result).
- **Interpret mechanisms and contrast with prior work** where the design
  supports it; in observational studies, stop honestly at the measured
  association when mechanisms remain untested.
- **Limitations (one focused, priority-weighted subsection):** highlight the
  two or three limits that genuinely govern how a reader should take the main
  finding; route secondary methodological caveats to the supplement.
- **Close concretely without a disclaimer list:** end on what the findings
  change, or what specific evidence would resolve what remains open. If a final
  sentence merely repeats a qualification already stated, delete it.

### Abstract (compose LAST: write body first, then prepend)
- Match the target venue's format (unstructured or structured) and word ceiling
  (default ~200–250 words).
- Cover four elements cleanly: (1) context and specific gap, (2) essential
  design or corpus, (3) main finding with uncertainty, 1–3 decisive anchors,
  and any load-bearing condition folded positively in words, and (4) the
  finding's concrete consequence or the open bound it sets.
- **Do not close on a negative disclaimer list** (`"These results do not
  establish X, date Y, or rank Z"`), and do not invent a generic recommendation
  when the honest answer is a bound or null result.
- Define any acronym used in the Abstract, avoid one-off convenience acronyms,
  and keep unglossed technical shorthand out of the Abstract and first
  paragraph.

### Displays
- Open finding-table and figure captions with the takeaway sentence first, then
  give the essential setting and units (descriptive captions are fine for
  sample-characteristics or corpus-inventory tables).
- Log any unrendered display as `[Planned Fig. X / Table Y]` in the handover
  with its exact source data.

# Abstract and Summary-Paragraph Audit (Pass 6)

Read this file whenever reviewing or editing an abstract or summary paragraph.
Adapted from `labarba/sciwrite` (Kyle Niemeyer & Lorena A. Barba, CC BY 4.0)
and *Nature*'s summary-paragraph guide, generalised across unstructured and
structured formats.

In `edit` mode (`rescue` / `line-edit`), apply **only** the final section and
do not emit a move-tagged report.

## Step 1: Format and active parameters

Infer the format from the text without stopping to ask (unstructured
general-science, compact specialist, or structured with headings such as
`Background / Methods / Results / Conclusions` or numbered venue points). State
active defaults at the top and mark venue-dependent items as conditional:
- **Word target:** ~200–250 words (ceiling 250–300; obey any stated venue cap).
- **Citations:** Venue-dependent (required in *Nature*, forbidden in most
  journals; flag conditionally when venue is unknown).

## Step 2: Core functional elements (and *Nature* profile)

Every completed empirical abstract needs four functions (which may share a
sentence and follow venue headings):
1. **Context and specific gap** (what problem or question is tested).
2. **Approach or design** (briefly, where needed to interpret the result).
3. **Main result** (explicit finding, with uncertainty where relevant).
4. **Qualification and take-home** (key scope limit and field implication).

For **unstructured general-science abstracts** (*Nature*, *Science*), you may
tag sentences against *Nature*'s seven moves when move-by-move diagnosis helps:

| # | Move | Budget | Role |
|---|---|---|---|
| 1 | Field intro | 1–2 sents | Broad context (optional in compact specialist or structured abstracts) |
| 2 | Background | 1–3 sents | Specific context for neighbouring disciplines |
| 3 | Problem / gap | 1 sent | What is unknown or tested |
| 4 | Main result | 1–2 sents | Explicit finding (`Here we show`, `We found`, `Adding X raised...`) |
| 5 | Result vs prior / qualification | 1–3 sents | What changes and key scope limits |
| 6 | General context | 1–2 sents | Take-home implication for the field |
| 7 | Broader perspective | 1–2 sents | Optional wider significance |

Tag throat-clearing or audit-log sentences as `[unassigned]`. Moves may share a
sentence.

## Step 3: Calibrated severity

- **`CRITICAL`:** Missing main result (describes what was studied without
  stating what was found, or writes `"The results are discussed..."`), or a
  direct internal numerical/factual contradiction.
- **`MAJOR`:** Missing explicit problem/gap, missing key qualification or
  take-home, severe word-ceiling overrun, or confusing order.
- **`MINOR` / advisory:** Absent separate Move 1 in a short specialist or
  structured abstract, or minor ordering tweaks.
- Never invent a missing result; use `[state main finding]` in suggested fixes.

## Step 4: Numbers and acronyms

Keep numbers that **carry the finding** (effect size with uncertainty, key
contrast) **or are required by study design or reporting standards** (e.g.,
CONSORT/PRISMA numbers randomised and analysed, or defining sample/time span).
Flag hyperparameter/method clutter (covariate counts, grid cells, MCMC
iterations, tree counts) and one-off non-standard acronyms as `MAJOR`.

## Step 5: Abstract-scoped Passes 1, 2, and 4

- **Pass 1:** Flag throat-clearing openers (`In this paper we present...`,
  `This study investigates...`) and empty closers (`Implications are
  discussed...`).
- **Pass 2:** Passive is acceptable in background; shift to direct active voice
  from the **problem/gap** move onwards.
- **Pass 3:** Skipped here (Pass 6 governs abstract structure).
- **Pass 4:** Define acronyms at first use inside the abstract, cut one-off
  acronyms, and match canonical terms to the manuscript body when supplied.
- **Accessibility advisories (untagged):** List specialist nouns in opening
  sentences an outside reader might stumble on.

## Applying this in `edit` mode

- Keep the exact main finding, primary effect size/uncertainty, required study
  denominators, and material qualifications (e.g., intervals spanning zero,
  scope bounds).
- Cut audit-log plumbing (repaired parsing bugs, redundant tuning counts) so
  the abstract ends cleanly on what the finding means or requires next.
- Stay under the venue word ceiling without inventing broader claims, and log
  trimmed counts in `### Change record`.

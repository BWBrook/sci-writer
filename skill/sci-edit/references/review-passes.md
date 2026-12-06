# Editorial Review Passes (`review` mode)

Read this file in `review` mode (and targeted checks). Adapted from
`labarba/sciwrite` (Lorena A. Barba, CC BY 4.0, from Kristin Sainani's *Writing
in the Sciences*), extended with AI-draft structural checks from
`BWBrook/sci-writer`. Never alter scientific content or edit files silently;
follow all Gotchas in [SKILL.md](../SKILL.md).

## The Five Body Passes (plus Pass 6 for abstracts)

Run Passes 1–5 sequentially; if an abstract is present, read
[abstract-review.md](abstract-review.md) and run Pass 6 last. On targeted
requests, run **only** the requested pass(es).

### Pass 1: Clutter and dead weight
- **Dead-weight phrases:** `In order to` -> `To`; `Due to the fact that` ->
  `Because`; `A majority of` -> `Most`; `In the event that` -> `If`; `On the
  basis of` -> `Based on`; `At the present time` -> `Now`; `It is
  worth/important noting that` -> delete; `As it is well known` -> delete (or
  flag `[citation needed]` if backing is needed).
- **Redundancies and empty openers:** `completely eliminate` -> `eliminate`;
  `future plans` -> `plans`; `There are several studies that have shown` ->
  `Several studies show`; `It is X that controls Y` -> `X controls Y`.
- **Wordy negatives (only when meaning stays identical):** `did not have` ->
  `lacked`; `not possible` -> `impossible`. Never use a substitute that imputes
  intent, fault, or a stronger claim (do not turn `did not consider` into
  `ignored` or `overlooked`).

### Pass 2: Voice and verbs
- **Actor-hiding passives:** Flag passives that obscure who acted (`It was
  found that`, `An analysis was performed`). Convert to active voice (`We
  analysed...` for author actions, or phenomenon/model as subject of findings).
- **Acceptable passives (do NOT flag):** Routine Methods steps where the actor
  is irrelevant (`Cameras were mounted 40 cm above the ground`), background
  knowledge, or deliberate topic-first emphasis.
- **Smothered verbs:** `performed an analysis of` -> `analysed`; `made a
  comparison of` -> `compared`; `achieved a reduction in` -> `reduced`. Leave
  established technical nouns alone (`recrystallisation`, `occupancy`).

### Pass 3: Architecture, AI-draft structure, and section roles
- **Buried predicates:** Flag when a long intervening phrase (~16–18+ words or
  tangled nesting) genuinely obscures subject-verb linkage (`MAJOR`; skip clear
  taxonomic or mathematical subjects).
- **Overloaded sentences and misplaced modifiers:** Flag sentences chaining
  three or more clauses so the main point gets lost, or opening modifiers
  mismatched to the subject (`MAJOR` when misleading). Flag bare `This`/`These`
  without a noun (`MINOR`).
- **Comprehension order:** Flag unfamiliar terms used before definition
  (`MAJOR`) and study quantities cited before introduction (`MAJOR`).
- **AI-draft structural defects (when clustered or intrusive):** Defensive
  caveat accretion in every sentence, equal weight across sub-results, or
  analysis order displacing argument order (recommend a fresh redraft when a
  whole section fails structurally); spreadsheet numeral avalanches in Results;
  and rhetorical clusters (stacked `not X, but Y` pivots, announce-then-explain
  colons, aphoristic closers, generic importance inflation or hollow metaphor
  used as padding, bold-lead-in lists in prose, semicolon-spliced long
  sentences). Never flag single technical terms (`robust`, `landscape`,
  `hump-shaped`, or a study's defined term).
- **Section roles (adapt to venue; never fault an excerpt for missing
  whole-paper sections):**
  - *Introduction:* Known -> explicit gap (`MAJOR` if absent in a full Intro)
    -> what this study does (`MAJOR` if absent).
  - *Methods:* Chronological, reproducible, past tense; flag creeping Results
    or interpretation.
  - *Results:* Lead with the finding, not `"Figure 3 shows..."` (use `(Fig. 3)`
    in parentheses); avoid reading tables aloud. Flag Discussion-level
    literature comparisons (`MINOR`, or `MAJOR` if stated as a finding), except
    in combined `Results and Discussion`, Methods-at-end venues, or
    present-tense theory/simulation papers.
  - *Discussion:* Open with the main answer (`MAJOR` if opening with methods),
    compare prior work, include limitations (`MAJOR` if absent in a full
    Discussion), and close on the take-home.
  - *Two-page brief:* Check two-page budget, main-finding opening, absence of
    unexplained jargon or raw `(C01)` prose clutter, concrete anchors, and
    honest scope/limits.
  - Flag overclaims (`prove`, `optimal`, `controls` without causal design)
    under **Content notes**, never as silent claim-weakening edits.

### Pass 4: Terminology consistency ("Banana Rule") and acronyms
- **One name per thing:** Check groups, treatments, and variables across
  Abstract, body, tables, and captions. Flag synonym drift (`MAJOR`, or
  `CRITICAL` when categories blur).
- **Private shorthand vs domain terms:** Flag opaque undefined internal labels
  (`MAJOR`); leave field vocabulary and defined canonical study terms alone.
- **Acronyms:** Flag undefined acronyms (`MAJOR`) and one-off convenience
  acronyms. Verify first-use definitions in both Abstract and body.

### Pass 5: Numbers and citations
- **Internal consistency:** Check `N`, counts, percentages (`19/24 = 79%`, not
  `75%`), and values across Abstract, text, and tables. Verify first that two
  counts cover the **same population, subset, unit, and rounding** (`48
  deployed`, `46 analysed` is valid). Flag verified clashes as `CRITICAL` and
  propose the verified fix with arithmetic shown. Note figure checks as skipped
  unless graphics/data are supplied.
- **Secondary citations ("Telephone Game"):** Flag specific statistics cited
  only to a work identifiable as a review or textbook from the text or
  bibliography (`MAJOR`); never guess source type from bare `[@key]` tokens.

## Noise control and report format

Ten high-value findings beat forty nits:
- **Group repeats** once with count, 2–3 examples, and remaining locations.
- **Severity:** `CRITICAL` actively misleads (verified numerical clash on same
  population, category-blurring term drift, missing main result in abstract);
  `MAJOR` materially impairs clarity (buried predicate, undefined term/acronym/
  quantity, actor-hiding passive, missing core section move, dense AI clutter);
  `MINOR` tightens without changing comprehension.
- **Scale on long drafts:** Show all `CRITICAL` items in full. For `MAJOR`,
  show full blocks on short pieces and cap full blocks at 3–5 representative
  examples per pass on full manuscripts (listing remaining locations compactly).
- **Collapse `MINOR` items** into one-liners under `### Minor edits`.
- **Keep substance off the severity scale:** List substantive queries and
  overclaims under untagged `### Content notes` ordered by consequence. Never
  silently drop a genuine overclaim; if truncating low-priority queries on a
  long paper, state how many remain.
- **Clean prose restraint:** Omit clean pass headings (list them in Summary).
  On already-clean text, state so plainly, report zero `CRITICAL`/`MAJOR`, and
  at most 2–3 optional `MINOR` tweaks.

```markdown
## Writing Quality Review: [Document or Section]

### Summary
[2–3 sentences: clarity, main issues, clean passes, skipped checks.]

### Pass N: [Name] ([K issues])
**[CRITICAL]** [Short label] ([Section, location])
- Original: "..."
- Revision: "..."
- Why: [One sentence.]

**[MAJOR]** [Short label] ([Section, location])
- Original: "..."
- Revision: "..."
- Why: [One sentence.]

### Minor edits
- [Location]: "original" -> "revision"

### Content notes
- [Untagged substantive or overclaim queries with measured options.]

### Top Priority Revisions
1. ...
```

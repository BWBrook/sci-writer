# Editorial review passes (`review` and `targeted` modes)

Read this file in `review` and `targeted` modes. Adapted from `labarba/sciwrite`
(Lorena A. Barba, CC BY 4.0, from Kristin Sainani's *Writing in the Sciences*),
extended with AI-prose cluster checks from `BWBrook/sci-writer`.

Do not alter scientific content or rewrite silently. Return a concise,
actionable editorial report.

## The Five Body Passes (plus Pass 6 for abstracts)

Run Passes 1–5 sequentially; if an abstract is present, read
[abstract-review.md](abstract-review.md) and run Pass 6 last. In `targeted`
mode, report **only** the requested pass(es).

### Pass 1: Clutter and dead weight
Flag and propose concise fixes for:
- **Dead-weight phrases:** `In order to` → `To`; `Due to the fact that` →
  `Because`; `A majority of` → `Most`; `A number of` → `Several`/`Many`; `In
  the event that` → `If`; `On the basis of` → `Based on`; `At the present
  time` → `Now`/`Currently`; `It is worth/important/interesting noting that` →
  delete; `As it is well known` → delete and add a citation.
- **Redundancies:** `successful solutions` → `solutions`; `completely
  eliminate` → `eliminate`; `future plans` → `plans`.
- **Empty openers:** `There are several studies that have shown` → `Several
  studies show`; `It is X that controls Y` → `X controls Y`.
- **Avoidable negatives:** `did not consider` → `overlooked`/`ignored`; `not
  important` → `minor`/`unimportant`. Keep `not` when negation is the point or
  a positive word would overstate a null result.

### Pass 2: Voice and verbs
- **Actor-hiding passives:** Flag passives that obscure who did what (`It was
  found that`, `An analysis was performed`, `It was concluded that`). Convert
  to direct active voice (`We analysed...`, or start directly with the finding).
- **Acceptable passives (do NOT flag as errors):** Methods steps where the
  actor is irrelevant (`Cameras were mounted 40 cm above the ground`, `Blood
  samples were collected after fasting`), established background knowledge, or
  deliberate topic-first emphasis.
- **Smothered verbs (nominalisations):** `performed an analysis of` →
  `analysed`; `provides a review of` → `reviews`; `made a comparison of` →
  `compared`; `achieved a reduction in` → `reduced`. Leave established
  technical nouns alone (`recrystallisation`, `polymerisation`, `occupancy`).

### Pass 3: Sentence, paragraph, and section architecture
- **Buried predicates:** Subject separated from its main verb by more than ~12
  words. Restructure so subject and verb sit close together (`MAJOR`).
- **Overloaded sentences:** Three or more ideas chained with `and`, `but`,
  `whereas`, `which`, or long semicolons so the main point gets lost (`MAJOR`).
- **Dangling/misplaced modifiers:** Opening participial phrase mismatched to
  the following subject (`Using a model, the flow was solved` → `Using a model,
  we solved the flow`; `MAJOR` when misleading).
- **Vague `this`/`these`:** Bare `This shows...` without its noun (`MINOR`).
- **Paragraph craft:** Check for one clear job per paragraph, a topic sentence
  in Intro/Discussion, logical links between sentences, and accurate
  transitions (`However` must mark a real contrast).
- **AI-prose clusters (flag only when clustered or intrusive):** stacked
  `not X, but Y` / `rather than` antitheses, announce-then-explain colons
  (`"X shows why Y is so narrow:"`), aphoristic closers, generic importance
  inflation (`crucial`, `pivotal`, `genuinely`, `underscore`, `robust`,
  `landscape`), bold-header lists in prose, semicolon-spliced long sentences,
  or numeral avalanches that hide the pattern in Results.
- **Section roles:**
  - *Introduction:* Funnel from known → explicit gap (`MAJOR` if missing) →
    what this paper does (`MAJOR` if missing).
  - *Methods:* Chronological and reproducible; past tense; flag Results or
    interpretation that crept in.
  - *Results:* Lead with the finding, not the figure (`Figure 3 shows...` →
    state the finding and put `(Fig. 3)` in parentheses). Flag interpretation
    or literature comparisons that belong in Discussion (`MINOR`, or `MAJOR` if
    stated as a finding). Do not repeat every table value in prose.
  - *Discussion:* Open with the main answer (`MAJOR` if it opens by restating
    methods), compare with prior work, include limitations (`MAJOR` if absent
    in a full Discussion), and end with the take-home point. Flag overclaims
    (`prove`, `optimal`, `all`, `controls` without causal design) under
    **Content notes**, never as silent claim-weakening edits.

### Pass 4: Terminology consistency ("Banana Rule") and acronyms
- **One name per thing:** Check key group names, treatments, and variables
  across Abstract, Methods, Results, Discussion, tables, and captions. Flag
  synonym substitutions (`closed-canopy sites` renamed `denser forest plots`)
  as `MAJOR` or `CRITICAL` when they imply a different category.
- **Acronym austerity:** Flag undefined acronyms (`MAJOR`) and convenience-only
  non-standard acronyms. Permit acronyms standard to the target readership, and
  check that acronyms are defined at first use in both the Abstract and body.

### Pass 5: Numbers and citations
- **Internal numerical consistency:** Check sample sizes (`N`), counts,
  percentages (`19/24 = 79%`, not `75%`), and values across Abstract, text, and
  tables. Any mismatch is `CRITICAL`. Check figure-vs-table agreement only when
  figure graphics or data are provided; otherwise note it was skipped.
- **Secondary-source ("Telephone Game") audit:** Flag specific statistics
  presented as fact but cited only to a review or textbook; recommend verifying
  the primary source (`MAJOR`).

## Noise control and report format

Ten high-value findings beat forty pedantic nits. Follow these rules:

- **Group repeated issues:** Report recurring patterns once with the count, 2–3
  clear examples with revisions, and remaining locations.
- **Severity tags:**
  - `CRITICAL`: actively misleads (wrong number/percentage, sample-size clash,
    category-confusing term drift, missing main result in an abstract).
  - `MAJOR`: materially impairs clarity (buried predicate, undefined acronym,
    actor-hiding passive, missing section move, dense clutter/overloaded
    sentence).
  - `MINOR`: worth tightening, does not impede understanding.
- **Show `CRITICAL` and `MAJOR` in full:** location, exact original quote,
  concrete revision (preserving citations, math, and spelling variety), and one
  sentence on why.
- **Collapse all `MINOR` findings** into a compact `### Minor edits` list
  (`location: original → revision`, no rationale).
- **Keep substance off the severity scale:** Place substantive or overclaim
  questions under untagged `### Content notes` (at most three).
- **Omit clean passes:** Skip pass headings with nothing to report and state in
  the Summary which passes were clean.
- **Clean control restraint:** If a passage is already clear and accurate, say
  so explicitly in the Summary, report zero `CRITICAL`/`MAJOR` findings, and
  keep optional `MINOR` tweaks to at most 2–3.

### Report skeleton

```markdown
## Writing Quality Review: [Document or Section]

### Summary
[2–3 sentences: overall clarity, main issues or clean passes.]

### Pass N: [Name] — [K issues]
**[CRITICAL|MAJOR] [Short label]** ([Section, location])
- Original: "..."
- Revision: "..."
- Why: [One sentence.]

### Minor edits
- [Location]: "original" → "revision"

### Content notes
- [Optional, untagged, ≤ 3 substantive/overclaim notes with options.]

### Top Priority Revisions
1. ...
```

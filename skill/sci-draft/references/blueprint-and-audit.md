# Blueprint, Argument Plan, and Handover

Read this file on every `sci-draft` run. Keep pre-prose notes in scratch or in
the handover sidecar; never prepend raw planning tables to a manuscript.

## 1. Decision Blueprint (`<= 1` page)

Read the primary evidence pack first (outputs, figures, claims ledger,
interpretation contract such as `estimands.md` if present, and verified
bibliography). If the caller supplies a locked macro-spine, import it directly.

Assemble five compact items (**Light mode** for standalone briefs, single
sections, or Stage A2 needs only items 2, 3, and key omissions/terms):

1. **Audience, venue, and format:** target readership, article type
   (empirical, methods/software, synthesis/perspective, or two-page brief),
   word and display ceilings, and any mandatory reporting standard (CONSORT,
   PRISMA, ARRIVE).
2. **Question, main message, tension, and picture:**
   - *Question:* one sentence the opening raises and the close answers.
   - *Main message:* `<= 30` words, stated directly and specifically (a clear
     refutation or bound is fine when a null or negative result is the finding).
   - *Tension:* the puzzle, contradiction, or benchmark failure that makes a
     colleague care.
   - *Concrete picture:* the verified physical, empirical, or computational
     object introduced early so the reader sees what the study is about.
3. **Claim Index ("one primary home"):** list the headline claims (typically
   1–5; let the evidence set the count):

   | ID | Measured quantity (verbatim from ledger / contract) | Headline claim | Evidence / display | Decisive bound | Primary section |
   |---|---|---|---|---|---|
   | H1 | ... | ... | Fig. 1 / C04 | ... | Results §3.1 |

   One primary body section owns each claim's evidence (Discussion interprets
   it, and the Abstract or Brief echoes headline claims in fresh words without
   repeating boilerplate caveats).
4. **Selection and Number Budget:**
   - *Headline numbers:* 1–3 core anchors for the Abstract and Brief.
   - *Prose numbers:* keep an estimate, its comparator, and its uncertainty
     together (an estimate with its CI counts as one anchor); route parallel
     metric grids, intermediate cells, and secondary sensitivity sweeps to
     tables or the supplement. Mandatory reporting standards override budgets.
   - *Symmetric floor:* name every entity that appears in a headline claim and
     retain any sensitivity that reverses a conclusion.
   - *Cut List:* record consequential omissions as **`item -> destination`**
     only (Table, Supplement, Agent Guide, or dropped); do not restate cut
     numbers in the handover. An empty list is fine for a focused study with
     nothing worth cutting.
5. **Canonical Term Sheet:** fix one name per entity or metric, note terms to
   define at first use, and list internal repo dialect or working-note idioms
   to exclude.

## 2. Argument Plan (Full mode: Results and Discussion only)

Skip Methods and Light-mode runs. Sketch one compact beat per Results and
Discussion paragraph:

`[Sec.P] | Point | Evidence/Display | Decisive bound (if any)`

Check three things before drafting: (a) reading the `Point` column alone tells
a coherent argument rather than a repo log or alphabetical case catalogue;
(b) every planned display supports a scheduled claim; (c) update the plan
freely if a necessary fact emerges while composing.

### Worked example (synthetic illustration)

```text
Blueprint snippet:
- Main message: Intertidal eelgrass meadows recover from isolated marine
  heatwaves using rhizome starch reserves, whereas back-to-back events in one
  summer halve shoot density.
- Cut list: Per-estuary logger summaries (14 estuaries) -> Table S2; tank
  calibration checks -> Supplement S1.

Argument beats:
- [3.1] Isolated 4 °C spikes leave shoot density intact within four weeks as
  rhizome starch buffers heat stress. | Fig. 1 | Tested up to 7-day duration.
- [3.2] A second 4 °C spike before starch recovers cuts shoot density by 48%
  (95% CI 39–57%) relative to unheated controls. | Fig. 2, Table 1 | Temperate
  Zostera meadows across 14 sampled estuaries.

Prose from [3.2]:
When a second 4 °C heatwave struck before rhizome starch recovered, eelgrass
shoot density fell by 48% (95% CI 39–57%) relative to unheated controls across
the 14 temperate estuaries (Fig. 2, Table 1).
```

## 3. Lean Writer Self-Check and Host-Aware Handover

Leave exhaustive numerical and estimand auditing to downstream cross-checking
lanes (such as `research-advisor` Stage A4/A5). Before handing over, run four
focused writer checks:

1. **Headline Crosswalk check:** place each Claim Index row's exact ledger or
   contract wording beside its exact wording in the Title, Abstract, owning
   paragraph, and Brief. Verify that the computed quantity, decisive condition,
   and threshold direction still hold at the printed precision.
2. **Display and citation check:** confirm every figure/panel pointer matches
   that panel's content, every citation key resolves in the bibliography with
   the right paper topic (flagging any prior-work claims that need an excerpt
   check), and no core study anchor was dropped from the Brief.
3. **Mechanical check and cold read:** run `draft_check.py` when shell access
   is available. Then hand the draft to a fresh-context reader/subagent (or
   re-read cold) to verify a newcomer can state on one pass: (a) the question,
   (b) the main finding, (c) how the evidence supports it, and (d) the decisive
   limit.
4. **Host-aware handover placement:** write the handover (**Headline Crosswalk**,
   **Cut List**, **Canonical Term Map**, **Evidence & Display Map** marking any
   `[Planned Fig. X]`, and **`[TODO]` / gloss verification list**) into the
   caller's coverage file (such as `output/FINAL-coverage.md`) or a sidecar
   `<draft>-notes.md` so buildable files stay clean for `makedoc`/Quarto and
   `sci-edit`. Append `### Drafting notes` inline *only* when replying in chat
   without file output.

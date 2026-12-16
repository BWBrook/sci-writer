# Blueprint, Paragraph Skeleton, and Self-Audit

Read this file in every `sci-draft` run. Complete Sections 1 and 2 before
writing manuscript prose; run Section 3 before handing the draft back.

## 1. Decision Blueprint (pre-prose, `<= 1` page)

Assemble these five compact items from the evidence pack (keep them in working
notes; surface the Cut List, Term Map, and `[TODO]` flags in the final
`### Drafting notes` handover):

1. **Audience, venue, and article type:** State the target readership, word
   ceiling, display budget, and whether this is an empirical study, methods
   paper, synthesis/retrospective, or two-page brief.
2. **Core question, main message, tension, and picture:**
   - *Question:* one sentence the opening raises and the close answers.
   - *Main message:* `<= 30` words, stated positively (never `"X is not Y"`).
   - *Tension:* what puzzle, contradiction, or gap makes a colleague care.
   - *Concrete picture:* the tangible physical, biological, archival, or
     computational object introduced early so the reader can see what the work
     is about.
3. **Claim Index ("one claim, one place"):**
   List the 3–5 headline claims in a compact table:

   | ID | Headline claim (strongest supported wording) | Evidence / display | Decisive bound | Owning section |
   |---|---|---|---|---|
   | H1 | ... | Table 1 / Fig. 1 / ledger ID | ... | Results §3.1 |

   If a claim appears under two body sections, merge it into one owner (the
   Abstract, Discussion opening, and Brief may echo headline claims in fresh
   words, never copy-pasting the same caveat boilerplate four times).
4. **Cut List and 3-tier Number Budget:**
   - *Headline numbers:* 1–3 core quantities carried in Abstract and headline
     claims.
   - *Supporting prose numbers:* `<= 2–3` anchor numbers (counting an estimate
     with its CI as one) per Results/Discussion paragraph.
   - *Table/Supplement-only numbers:* parallel metrics, intermediate grid cells,
     secondary sensitivity runs, per-case diagnostics.
   - *Explicit Cut List (with an anti-over-pruning floor):* list each secondary
     diagnostic, parallel metric, or subordinate caveat intentionally omitted
     from main text and name its destination (Table, Supplement, Agent Guide,
     or Ledger). A blank cut list means selection has not happened. Conversely,
     do **not** over-prune: keep primary substantive comparisons, decisive
     quantitative anchors (counts, ratios, key thresholds), and concrete names
     of models, species, sites, or datasets in the prose. Never anonymise named
     entities into vague stand-ins (`"one model"`, `"two other studies"`).
5. **Canonical Term Sheet:**
   - *Owned by audience:* standard disciplinary terms needing no gloss.
   - *Define on first use:* unfamiliar terms and study-specific quantities
     (recording the exact plain definition and what is counted against what).
   - *Keep out of prose:* private repo/script labels, internal filenames,
     drafting-history jargon (`review-stage`, `run_v3`), and informal
     working-note idioms or rhetorical shorthand that read awkwardly in a
     published paper.

## 2. Argument-Ordered Paragraph Skeleton

Write one compact line per paragraph across the body (skip intermediate
300-word section abstracts; they add prose that bloats on expansion):

`[Sec.P] (~words) | Reader question | Point | Evidence/Display | Permitted prose numbers | Bound (if required)`

**Skeleton checks before writing a sentence of prose:**
- **Argument order, not repo order:** Read the `Point` column alone from top to
  bottom. Does it read as a compelling argument rather than a chronological
  script log or an alphabetical model-by-model catalogue?
- **Refuse excess numbers here:** If a Results skeleton line schedules more
  than ~3 numbers (other than a compact defining denominator), move the extras
  to a table or figure plan now. Once numbers enter prose, agents rarely cut
  them.
- **No orphan displays:** Every planned figure or table supports a scheduled
  claim; every headline claim has verified evidence.
- **Concrete before abstract:** Check that the Introduction and each major
  Result move from concrete cases or mechanisms to general patterns, not the
  reverse.

### Worked skeleton example (synthetic illustration)

```text
Blueprint snippet:
- Main message: Intertidal seagrass meadows tolerate brief marine heatwaves
  through root carbohydrate reserves, whereas repeated events in the same
  summer trigger shoot collapse.
- Cut list: Per-estuary temperature logger summaries across 14 sites ->
  Table S2; tank-calibration diagnostics -> Supplement S1; preliminary
  pipeline reruns -> dropped.

Skeleton lines:
- [3.1.1] (~120w) | Do isolated heatwaves kill intertidal shoots? |
  Shoots survive a single 4 °C spike by drawing down rhizome starch,
  recovering canopy density within four weeks. | Fig. 1, Table 1 |
  4 °C spike; 4-week recovery | Bound: tested up to 7-day duration.
- [3.1.2] (~130w) | Why do back-to-back heatwaves trigger collapse? |
  A second spike before starch replenishment halves shoot density across
  all sampled bays. | Fig. 2 | 48% shoot loss (95% CI 39–57%) | Bound:
  measured in temperate Zostera meadows only.
```

## 3. Self-Audit, Provenance Gate, and Handover

After drafting (and writing the Abstract last), run four checks:

1. **Expansion audit against the Skeleton:** Re-read each paragraph against its
   skeleton line. Cut any unscheduled numbers, repeated caveats, or extra
   parenthetical detours that crept in while drafting.
2. **Provenance, fidelity, and conditionality check:** Verify every number,
   sign, unit, citation key, and figure/table pointer directly against the
   evidence pack (and run `python3 scripts/draft_check.py <draft.md>` if shell
   access is available). Confirm that:
   - No figure or table pointer is attached to values that the display does not
     actually contain: verify each panel pointer (`Fig. 2b`) directly against
     that panel's exact legend or data (if a planned display does not exist
     yet, mark it clearly as `[Planned Fig. X: ...]` in the Evidence Map and
     Drafting notes).
   - No citation key is invented and no cited paper's topic is misattributed:
     check each reference's actual title or subject in the bibliography before
     describing what it studied; mark unverified references `[citation needed]`.
   - **Compression did not swap the mathematical subject or distort scope:**
     check every tightened sentence (especially in the Abstract, headings, and
     Brief) for four common hazards:
     1. *Subject swap:* turning the actual computed quantity into a looser
        noun (e.g., a joint product reduced to one factor, a conditional
        requirement stated as an observed rate, or a range boundary stated as a
        point measurement). Keep load-bearing conditions inline with headline
        numbers in plain words.
     2. *Entity conflation:* attributing a specific number or outcome from
        Study/Model A to Studies A and B together.
     3. *Conditionality hardening:* turning a conditional result (`under
        assumption X`, `with either of two rules`, `remains open`) into an
        unconditional verdict.
     4. *Unsupported extrapolation or dropped anchors:* adding unqualified
        field-wide generalities (`almost none`, `constantly used`) beyond the
        evidence, or pruning a core tested threshold or focal case from the
        brief purely to save words.
   - Sign-change wording (`turned positive`, `reversed`) holds for each cited
     period separately, and scientific status (`post hoc`, `exploratory`) is
     preserved without workflow diary phrasing.
3. **Cold-reader comprehension check:** Re-read the finished draft as a bright
   colleague who has never seen the repository. Can you state after one read:
   (a) the question, (b) the main finding, (c) how the authors got from
   evidence to conclusion, and (d) the decisive limit? Flag and fix any place
   where a term or quantity appeared before its definition or where the reader
   had to take a leap on trust.
4. **`### Drafting notes` handover:** Append a compact handover after the draft
   (never interleaved inside the manuscript prose) containing:
   - **Cut List** (what was omitted from main text and where it lives)
   - **Canonical Term Map** (terms fixed across the draft)
   - **Evidence & Display Map** (claim -> evidence/table/figure, marking any
     planned displays still to generate)
   - **Verification & `[TODO]` list** (missing citations, author confirmations,
     or unresolved evidence gaps).

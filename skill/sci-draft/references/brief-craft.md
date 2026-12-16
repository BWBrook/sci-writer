# Composing the Two-Page Plain-Language Brief (`brief-craft`)

Read this file when drafting a two-page plain-language brief (`living-paper`
broad-audience product: one double-sided A4 sheet for any interested reader).
All guardrails in [SKILL.md](../SKILL.md) apply and are not repeated here.

## What the brief is (and is not)

Barry W. Brook regards the two-page brief as no less important than the journal
article. Its reader is an intelligent outsider who stumbled onto the repository
(a scientist from another discipline, a journalist, a policymaker, a student).

- **Compose it fresh from the Decision Blueprint** (the core question, concrete
  picture, 3–5 headline claims, and decisive bounds) rather than shrinking the
  journal article's Abstract or copy-pasting dense Results paragraphs.
- **Never sound coached to be warm, breezy, or cute.** Write like a clear,
  engaged scientist explaining a genuinely interesting puzzle to a curious
  colleague over coffee: plain, concrete, literal, and direct. No folksy
  openings (`"Forests do not recover overnight"`), no dramatic fragments, no hype
  adjectives, and no hollow metaphors standing in for literal facts.

## Physical two-page budget

To print cleanly on one double-sided A4 sheet (two pages in `makedoc` / Quarto):
- **Target prose length:** **750–950 words** (assuming 1–2 visual displays or a
  compact summary table; up to ~1,050 words only if text-only). Staying inside
  this budget forces real selection; never meet it by cramming more clauses
  into dense 40-word sentences.
- **Displays (strictly no prose duplication):** Plan 1 high-impact visual or 1
  compact comparison table whose caption states the takeaway in plain English.
  If you include a summary table of tested cases, let the table carry the
  case-by-case breakdown while the prose stays strictly thematic (developing
  the overarching pattern and 1–2 vivid examples); never walk through the same
  items in prose and then repeat them row-by-row in a table. If prose already
  covers each case cleanly, omit the table.

## Recommended four-part arc

Use plain, informative headings (adapt wording to fit the study; avoid
bureaucratic templates):

1. **Title + 1-sentence plain deck (lead):** State the puzzle and the answer in
   ordinary language.
2. **The puzzle / Why this matters (~150–200 words):** Open with a concrete,
   picturable scene or object (what the organism, landscape, instrument, or
   model actually is). Define any unavoidable specialist term right
   where it first appears, in plain words.
3. **What we did and what we found (~350–450 words):**
   - Explain the approach in 2–4 plain sentences (what was measured, modelled,
     or compared, and against what).
   - Present the **2–4 headline findings** in connected, active-voice
     paragraphs (avoid bold-lead-in bullet dumps and numbered lists unless a
     short parallel comparison genuinely clarifies).
   - Use **concrete, verified anchors** (such as counts, plain proportions, or
     tangible scales) instead of raw statistical score units (`log-likelihood
     units`) or multi-decimal arrays. Check every rounded or derived ratio
     arithmetically against the source, and never round across zero or a
     threshold.
4. **What this means and where the evidence stops (~200–250 words):**
   - State plainly what the findings change for practice, policy, or future
     science.
   - Give the **2–3 limits that actually govern how a reader should take the
     findings** (honest uncertainty, scope bounds, what remains untested). Drop
     internal software/audit housekeeping (repaired script paths, unchanged
     reruns) from the brief prose and note it in `### Drafting notes` if needed.

## Brief-specific hygiene

- **Drop raw internal claim IDs** (`(C01)`, `(C12)`) from visible prose. If the
  repository builds the brief through `living-paper` / `makedoc` with active
  Pandoc claim bindings (`[value]{.C01}`), either defer bindings to the final
  integration step or preserve active spans cleanly as requested.
- **Keep concrete names, translate specialist shorthand.** Name the real
  organisms, sites, models, or studies so an outsider can trace what is being
  discussed (never anonymise them into `"one model"`, `"two other studies"`).
  At the same time, translate unit, statistical, and geological shorthand into
  ordinary English (`million years` instead of `Myr`, `billion years` instead
  of `Gyr`, plain glosses for abbreviations or era names at first use).
- **Define every term and introduce every quantity before using it.** Test each
  sentence against Barry's double standard: a general reader should never be
  confused, and a specialist should never be irked by sloppy imprecision.
- **Keep sentences uncrowded:** favour clear, direct sentences (avoid 35+ word
  tangles and semicolon splices) while maintaining smooth natural rhythm.
- **Never let the brief outrun or strip the article's evidence:** Every claim,
  computed subject, load-bearing condition, and number in the brief must trace
  back to the same Evidence Map and ledger as the article (zero drift between
  the two products). Keep every core tested benchmark or focal case visible so
  compression never leaves the reader unable to connect the findings to the
  question.

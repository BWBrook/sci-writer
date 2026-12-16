---
name: sci-draft
description: >
  Draft clear, rigorous scientific journal articles and two-page plain-language
  briefs from settled evidence (claims ledgers, synthesis documents, summary
  tables, figures, and verified bibliographies). Designed for frontier AI
  writers composing de novo so a human reader can finish the draft in one
  sitting without defensive caveat bloat, spreadsheet prose, or repository-order
  narration. Complements `sci-edit`, `living-paper`, and `research-advisor`
  (Tracks A, B, and C). Do not use to invent analyses, run new experiments, or
  lightly copy-edit an existing manuscript (use `sci-edit` for editing).
license: CC-BY-SA-4.0
metadata:
  version: "0.3.0-dev"
  repository: https://github.com/BWBrook/sci-writer
  attribution: >
    Built from BWBrook/sci-writer principles (Barry W. Brook), adapted from
    structured planning methods (Brown, Pressland & Rogers 1993; Brook & Buettel
    2023) and corpus-grounded claim-index and number-budget concepts from
    gulucaptain/best-paper-writing-skill (CC BY 4.0), stripped of promotional
    conference hype.
---

# sci-draft: Composing Scientific Articles and Two-Page Briefs from Settled Evidence

Write a first draft a busy senior scientist can read in one sitting, spending
their margin comments on the science rather than rescuing the prose.

Write "in a careful, deliberative and measured hand, with a view to
communicative scientific clarity rather than an inclination towards rhetorical
flourish" (Barry W. Brook).

## Why frontier-agent first drafts fail (and what this skill changes)

Human students struggle to get words on the page. Frontier AI agents have the
opposite failure mode: they produce fluent text effortlessly, but mirror the
repository's folder chronology, give every ledger entry equal weight, read
tables aloud in prose, repeat caveats in four sections, and write without
giving the reader a concrete object to picture.

This skill replaces student-style multi-stage prose expansion with **selection
and structure before prose**: decide what belongs in the argument, what goes
to tables or the supplement, and which paragraph owns each claim before writing
a sentence.

## Choose the product

| Product | Reader | Target scale | Load |
|---|---|---|---|
| **Journal article** (empirical, methods, or synthesis/perspective) | Semi-specialist in the broader field (e.g., *Proc. R. Soc. B*, *New Phytologist*, *Global Change Biology*, *Methods in Ecology and Evolution*) | Venue limit (default 3,000–5,500 words unless specified) | [blueprint-and-audit.md](references/blueprint-and-audit.md) + [article-craft.md](references/article-craft.md) |
| **Two-page plain-language brief** | Any curious non-specialist (scientist from another field, policymaker, student, journalist) | Strictly two A4 pages (~750–950 prose words + 1–2 display items) | [blueprint-and-audit.md](references/blueprint-and-audit.md) + [brief-craft.md](references/brief-craft.md) |
| **Both products from one evidence pack** | Both audiences from one shared ledger | Draft the article first, then compose the brief fresh from the blueprint (never shrink the abstract) | Load all three references |

## Four-step drafting workflow

Do not write manuscript prose until Step 2 is settled.

1. **Evidence intake and Decision Blueprint** ([blueprint-and-audit.md](references/blueprint-and-audit.md) §1):
   Read the evidence pack (figures, primary tables, claims ledger, synthesis
   notes, verified bibliography). When reconstructing an existing paper (Track
   A), treat the old draft strictly as a fact source, never as a sentence
   template. Produce a compact blueprint:
   - Audience, venue, and article type.
   - One core question, positive main message (`<= 30` words), central tension,
     and the concrete physical or empirical object the reader should picture.
   - **Claim Index ("one claim, one place"):** the 3–5 headline claims mapped
     to exact evidence, strongest supported wording, essential scope bound, and
     the single body section that owns each claim.
   - **Explicit Cut List & 3-tier Number Budget:** separate *headline*,
     *supporting* (prose), and *table/supplement-only* numbers, and list every
     substantive item intentionally kept out of main text with its destination.
     An empty cut list means selection has not happened. Cut redundant
     diagnostics and secondary caveats, never decisive quantitative anchors or
     concrete entity names.
   - **Canonical Term Sheet:** one fixed name per entity, metric, or zone;
     mark terms to define at first use and internal repo dialect to keep out.
2. **Argument-ordered Paragraph Skeleton** ([blueprint-and-audit.md](references/blueprint-and-audit.md) §2):
   Skip intermediate section abstracts. Write one line per paragraph: target
   words, the reader's question at that point, the point that answers it,
   evidence/display pointer, permitted prose numbers (typically `<= 2–3`), and
   any bound without which the point would mislead. Order Results by scientific
   importance, not by repo, script, or alphabetical model order. Check that the
   points read in sequence tell the whole argument.
3. **Compose fresh in one unified voice** ([article-craft.md](references/article-craft.md) or [brief-craft.md](references/brief-craft.md)):
   Write each paragraph directly from its skeleton line. Go back to the
   evidence pack only to verify scheduled facts; refuse unscheduled numbers and
   caveats unless you update the skeleton first. Write the **Abstract last**
   from the settled body. Defer inline `living-paper` claim bindings
   (`[value]{.C01}`) until after the prose settles (or attach them cleanly in
   Step 4) so sentences follow the argument rather than the binding spans.
4. **Self-audit, conditionality check, and handover** ([blueprint-and-audit.md](references/blueprint-and-audit.md) §3):
   Re-read against the blueprint, run the bundled mechanical checker when shell
   access is available, verify every number, condition, entity attribution,
   citation key, and display pointer against the evidence pack, and deliver the
   draft alongside a concise `### Drafting notes` handover (Cut List, Canonical
   Term Map, Evidence Map, and any `[TODO]` items). For post-draft prose
   polishing, follow `sci-edit`.

## Non-negotiable guardrails

1. **Zero fabrication.** Never invent results, numbers, baselines, table
   contents, or citation keys. Where an essential value or reference is absent
   from the supplied evidence, write `[TODO: verify ...]` or `[citation needed]`
   and list it in `### Drafting notes`.
2. **Calibrated, honest claims with the exact subject intact.** State the
   strongest claim the evidence genuinely supports, paired inline with its
   decisive condition. Tightening prose or simplifying for a brief must never
   change *what* was measured or bounded (a combined product is not one factor
   alone; an endpoint on a detection window is not an origin; a conditional
   requirement is not an observed historical trend). A disclaimer later never
   rescues a swapped noun. Keep association distinct from causation,
   inconclusive intervals spanning zero distinct from "no effect", and never
   round across zero or a statistical threshold (`0.047` -> `0.05`). Unlike
   ML-conference skills, **never hide material limitations or mixed results**
   to sell the paper.
3. **Define before use and picture the real thing.** Define every unfamiliar
   term at first use, introduce every quantity before citing it (what is
   counted, against what), and anchor the opening in a concrete, verified
   physical, biological, or computational object without inventing a tidy
   chronology or narrative sequence that the data do not establish.
4. **Active voice by role and restraint.** Use first-person active voice (`We
   measured`, `We tested`) for author actions and decisions; put the
   phenomenon, organism, or model as subject of findings (`Warming raised...`,
   `Canopy shading reduced...`). Keep routine passives in Methods
   where the actor is irrelevant. Preserve the requested spelling variety
   (default British in `BWBrook` repositories). Prefer occasional parentheses
   over em-dashes; keep em-dashes and semicolons rare; moderate rhetorical
   clusters without banning individual words or technical terms.
5. **Preserve scientific status and plain phrasing, strip workflow diary.**
   Keep `pre-specified`, `post hoc`, `exploratory`, and `illustrative`
   distinctions visible in plain scientific terms; leave internal repo/review
   plumbing (`during review`, fixed script paths, unchanged reruns) out of the
   manuscript prose. Translate informal working-note catchphrases into literal
   scientific English rather than echoing them verbatim.

## Optional mechanical self-check

With shell access, run the bundled zero-dependency checker on your draft before
handing it over (supply `--bib` if a `.bib` file is available, and `--brief`
for a two-page plain-language brief):

```bash
python3 scripts/draft_check.py <draft.md> [--bib refs.bib] [--brief]
```

Treat counts strictly as places to inspect, never as numerical targets.

---
name: sci-draft
description: >
  Draft clear, rigorous scientific journal articles and two-page plain-language
  briefs de novo from settled evidence (claims ledgers, interpretation
  contracts, synthesis notes, summary tables, figures, and verified
  bibliographies). Built for frontier AI writers so a senior scientist can read
  the draft in one sitting without defensive caveat bloat, spreadsheet prose,
  or repository-order narration. Complements `sci-edit`, `living-paper`, and
  settled-evidence workflows such as `research-advisor`. Do not use to invent
  analyses, run new experiments, or lightly copy-edit an existing manuscript
  (use `sci-edit` for editing).
license: CC-BY-SA-4.0
metadata:
  version: "1.0.0"
  repository: https://github.com/BWBrook/sci-writer
  attribution: >
    Built from BWBrook/sci-writer principles (Barry W. Brook), adapted from
    structured planning methods (Brown, Pressland & Rogers 1993; Brook & Buettel
    2023) and corpus-grounded claim-index and number-budget concepts from
    gulucaptain/best-paper-writing-skill (CC BY 4.0).
---

# sci-draft: Composing Scientific Articles and Two-Page Briefs from Settled Evidence

Write a first draft a busy senior scientist wants to read in one sitting,
spending their margin comments on the science rather than rescuing the prose.

Write "in a careful, deliberative and measured hand, with a view to
communicative scientific clarity rather than an inclination towards rhetorical
flourish" (Barry W. Brook).

The core intervention is **selection and structure before prose**: decide what
carries the argument, what belongs in tables or the supplement, and which
section owns each claim before writing sentences.

## Choose the product and mode

| Product / task | Mode | Target scale | Load |
|---|---|---|---|
| **Journal article** (empirical, methods/software, or synthesis/perspective) | **Full** | Venue limit (default 3,000–5,500 words) | [blueprint-and-audit.md](references/blueprint-and-audit.md) + [article-craft.md](references/article-craft.md) |
| **Two-page plain-language brief** | **Light** | Strictly <= 2 rendered A4 pages (incl. displays & metadata; ~650–850 prose words with 1 display) | [blueprint-and-audit.md](references/blueprint-and-audit.md) (§1 Light, §3) + [brief-craft.md](references/brief-craft.md) |
| **Both products from one pack** | **Full + Light** | Draft the article first, then compose the brief fresh from the same Claim Index | Load all three references |
| **Single section or multi-arc exploration** (e.g. `research-advisor` Stage A2) | **Light** | Caller target | [blueprint-and-audit.md](references/blueprint-and-audit.md) (§1 Light) + relevant craft file |

## Four-step workflow

Complete Step 1 (and Step 2 in Full mode) before writing manuscript prose:

1. **Evidence intake and Decision Blueprint** ([blueprint-and-audit.md](references/blueprint-and-audit.md) §1):
   Read primary outputs, figures, claims ledger, interpretation contract (such
   as `estimands.md`), and verified bibliography first. If earlier drafts exist,
   harvest verified facts or strong structural moves without copying or
   patchwork-stitching prose; if the caller supplies a locked macro-spine,
   import it directly.
2. **Proportional Argument Plan** ([blueprint-and-audit.md](references/blueprint-and-audit.md) §2):
   In Full mode, sketch one compact beat per Results and Discussion paragraph
   (skipping Methods) and verify that reading the beats tells the whole story.
   Skip paragraph plans in Light mode.
3. **Compose fresh in one voice** ([article-craft.md](references/article-craft.md) or [brief-craft.md](references/brief-craft.md)):
   Write body sections first in connected prose and compose the **Abstract
   last** from the settled body. Defer inline claim/value markup
   (`[value]{.C01}`) until final integration unless directly requested.
4. **Writer self-check and handover** ([blueprint-and-audit.md](references/blueprint-and-audit.md) §3):
   Cross-check headline wording against the Claim Index, run `draft_check.py`
   when shell access is available, run a cold read (ideally in a fresh
   context), and write the handover (Headline Crosswalk, Cut List, Term Map,
   `[TODO]`s) to the caller's coverage file (such as `FINAL-coverage.md`) or a
   sidecar `<draft>-notes.md` (append `### Drafting notes` inline only in
   chat-only replies). For post-draft editorial polish, prefer fresh-context
   `sci-edit` in `review` mode so the lead writer keeps voice ownership; leave
   exhaustive numerical and estimand auditing to downstream review lanes.

## Five non-negotiable guardrails

1. **Zero fabrication.** Every result, number, display content, and citation
   key comes from the supplied evidence; mark genuine gaps `[TODO: ...]` or
   `[citation needed]`. Plain textbook glosses for non-specialist readers are
   permitted when logged in the handover for verification.
2. **Exact subject and honest calibration.** Keep each claim's computed
   quantity, decisive condition, and threshold side intact when tightening or
   translating into plain prose: always ask *"Does the comparison still hold at
   the precision the reader sees?"* Keep association distinct from causation,
   inconclusive intervals distinct from equality, and material limitations
   visible; never round across zero, a statistical threshold, or a study
   boundary.
3. **Concrete, literal, defined before use.** Anchor openings in a verified
   physical, empirical, or computational object (never an invented chronology
   or hollow metaphor), define unfamiliar terms on first use, and introduce
   every quantity before citing it.
4. **Active voice by role and stylistic restraint.** Use first-person active
   voice (`We measured`, `We tested`) for the authors' own work (never turning
   another team's study into `"we"` in a synthesis), put the phenomenon or
   model as subject of findings (`Warming reduced...`), and keep routine
   passives in Methods. Follow the repo or venue spelling variety (British by
   default in `BWBrook` repos). Prefer occasional parentheses over em-dashes;
   avoid stacked `"not X, but Y"` pivots, announce-then-explain colons,
   bold-lead-in bullet dumps, and rhetorical filler, moderating clusters
   without banning technical terms.
5. **Scientific status, plain phrasing.** Preserve `pre-specified`, `post hoc`,
   `exploratory`, and `illustrative` distinctions in plain scientific words;
   strip internal workflow diary (`during review`, script paths, unchanged
   reruns) and translate colloquial working-note catchphrases into literal
   scientific English.

## Optional mechanical self-check

With shell access, run the zero-dependency checker from the installed skill
directory (supports both `.bib` and CSL-YAML `refs.yaml`):

```bash
python3 ~/.claude/skills/sci-draft/scripts/draft_check.py <draft.md> [--bib refs.yaml] [--brief]
```

Treat counts strictly as places to inspect, never as numerical targets.

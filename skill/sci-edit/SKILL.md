---
name: sci-edit
description: Review or edit existing scientific prose, abstracts and plain-language briefs for clarity and fidelity to the evidence.
license: CC-BY-SA-4.0
metadata:
  version: "1.1.0"
  repository: https://github.com/BWBrook/sci-writer
  attribution: >
    Review guidance and Nature abstract profile adapted from
    labarba/sciwrite (Lorena A. Barba & Kyle Niemeyer, CC BY 4.0, from Kristin
    Sainani's Writing in the Sciences, CC BY). Editing guidance and device
    moderation from BWBrook/sci-writer and audit-ai-writing.
---

# Scientific editing

Review by default when intent is ambiguous or a lead writer owns the voice.
Identify the most consequential passages and suggest fixes. Leave the source
intact. For requested edits, return clean prose unless asked to edit in place.
In an active Scrivmark review, use anchored comments for feedback and tracked
changes for authorised edits.

Preserve claim strength, scope, direction, uncertainty and the distinction
between observation and inference. An interval spanning zero cannot establish
equivalence on its own. Keep small effects and avoid rounding across a
threshold. Flag substantive corrections and any unverifiable display pointer.
Never invent missing evidence.

Retain dialect, established terms, citations, maths, cross-references and
claim bindings. Prefer the authors as subjects of their decisions and the
phenomenon as the subject of a finding. Keep the prose measured.

For a specific difficulty, see [editorial review](references/review-passes.md),
[restructuring dense prose](references/ai-rescue.md) or
[abstracts](references/abstract-review.md). For substantial edits, compare
drafts with `uv run scripts/diff_invariants.py BEFORE AFTER` and explain
material changes to numbers, qualifications, terms or bindings.

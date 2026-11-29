# `sci-edit` snippet evaluation pack

Compact, high-signal test suite for hill-climbing `skill/sci-edit/` without taxing human review on full 2,500-word manuscripts.

## Design

Eight self-contained passages (135–235 words each), split across the two jobs `sci-edit` must handle:

- **Rescue mode (snippets 01–05):** Real AI-accreted excerpts harvested from Barry W. Brook's public CC BY-SA 4.0 research repositories (`dSDM`, `terra_prisca`, `silurian_plants`, `dwarf-nova-memory`), covering dense Results, mathematical Results, defensive Discussion/Conditions, an audit-log Abstract, and a jargon-heavy two-page Brief.
- **Review mode (snippets 06–07):** Synthetic ecology passages modelled on `labarba/sciwrite`'s planted-error and decoy design (CC BY 4.0 methodology), testing editorial reporting without silent rewriting.
- **Clean control (snippet 08):** A clear, accurate, already well-written ecology passage testing restraint in both `review` and `rescue` modes (guards against over-editing and pedantic noise).

## Two-tier hill-climbing loop

1. **Tier 1 (automated + cross-lab gate, every iteration):**
   - `tools/check_tier1.py`: word count, numeral density, long sentences, watched AI-vocab/tics, markup/math/citation preservation, British/US spelling preservation, and review noise stats (`CRITICAL`/`MAJOR`/`MINOR` counts).
   - Cross-lab model check (Codex `sol` or `astra`, never the same session that edited): checks factual fidelity, claim-strength preservation (Centonze's five dimensions), planted-error recall, and decoy restraint against `ANSWER_KEY.md`.
2. **Tier 2 (Barry as selective blind oracle):**
   - Once a candidate skill clears Tier 1, present 3–4 blinded `A` vs `B` snippet pairs (e.g. unassisted baseline vs `sci-edit` vN, or vN vs vN+1) with the decoding key kept strictly in git-ignored `local/eval-runs/`.
   - Log verdicts and one-line reasons under `results/` and feed confirmed failures into the next iteration.

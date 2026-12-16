# sci-writer

> **Status:** developed in the open as a working record. This is work in progress: contents may change, and nothing here is peer-reviewed unless stated.

AI agents can now do sound science and write it up accurately. The write-ups are hard for a person to
enjoy: every sentence carries its own defence, the numbers crowd out the argument, and the reader
must learn a private vocabulary first. This repository works on that problem. It holds guidance,
skills and worked examples that help agents write science a person wants to read, with the accuracy
kept.

It serves the research repositories of Barry W. Brook, each of which produces a journal article, a
two-page brief for any interested reader, and a guide for agents. The article and the brief are the
subject here.

## Where to start

- [`docs/founding-note.md`](docs/founding-note.md): the problem, the diagnosis, what has been agreed,
  what has been tried and what is open.
- [`docs/decisions.md`](docs/decisions.md): what has been decided, and by whom.
- [`docs/process.md`](docs/process.md): the process proposed here: who writes, in what stages, with
  what checks.
- [`skill/sci-edit/`](skill/sci-edit/): editorial review and prose-rescue skill (**v1.1.0**,
  validated at v1.0.0 across four blind snippet iterations, an eight-model external review, and a
  held-out three-lab full-manuscript evaluation on `BWBrook/dsipa-dev`, then condensed on 12 December
  2026 to keep entry-point and reference guidance focused on editorial decisions and evidence;
  includes bundled `scripts/diff_invariants.py`, installed globally via `~/.claude/skills/sci-edit`,
  and complements `BWBrook/research-advisor`).
- [`evals/sci-edit/`](evals/sci-edit/): snippet evaluation packs (Iteration 1 review + rescue
  baseline, plus Iterations 2–4 single-paragraph micro-eval packs `m01–m18` harvested from public
  `BWBrook` repositories), deterministic Tier 1 checks, and a blinded diff-highlighted HTML scorer.
- [`skill/sci-draft/`](skill/sci-draft/): *de novo* drafting skill (**v1.0.0**, validated across
  Track B `BWBrook/terra_prisca`, Track A `BWBrook/silurian_plants` Study F3, a nine-model
  independent cross-lab external review, and a held-out Claude Sonnet 5.5 astrophysics verification
  on `dwarf_nova`; includes bundled `scripts/draft_check.py`, installed globally via
  `~/.claude/skills/sci-draft`, and complements `sci-edit`, `living-paper`, and
  `BWBrook/research-advisor`).
- [`evals/sci-draft/`](evals/sci-draft/): Track B and Track A *de novo* drafting evaluations
  (`results/iter-01-terra-prisca.md`, `iter-02-silurian-f3.md`, `v03-sol-check.md`,
  `external-review-synthesis.md`), blinded side-by-side HTML A/B scorer
  (`tools/build_draft_scorer_html.py`), and the common multi-model external review prompt.
- [`skill/sci-writer/`](skill/sci-writer/): earlier omnibus process skill (draft 0.3, kept as
  historical reference now that the two-skill `sci-edit` / `sci-draft` split has shipped).
- [`examples/rc-dates/`](examples/rc-dates/): the first test, composing an article afresh against
  editing it in place, with five writers.
- [`docs/sources/`](docs/sources/): summaries of the published guidance and evidence.
- [`docs/methods/`](docs/methods/): Barry's methods for writing a paper, as he gave them to his
  students and to agents.
- [`docs/overused-devices.md`](docs/overused-devices.md): ten devices that AI writers overuse, with
  examples from our own texts.
- [`examples/silurian-brief/`](examples/silurian-brief/): the first worked example, a brief before and
  after rewriting.
- [`AGENTS.md`](AGENTS.md): how agents work in this repository.

Both core skills (`sci-edit` v1.1.0 and `sci-draft` v1.0.0) are released and installed; guidance and
evaluations continue to evolve by iteration.

## How this work is done

Developed by Barry W. Brook with AI collaborators. Claude Fable 5.2 (Anthropic) wrote the founding
files on 19 November 2026 from a conversation with Barry in the `silurian_plants` repository. The
example brief in `examples/silurian-brief/before.md` was written by Claude Opus 5.5 (Anthropic) and
OpenAI Codex; the rewrite beside it is Fable's. The statement in `docs/correspondence/` is from Terra
(OpenAI). The documents in `docs/methods/` are by Barry W. Brook, one with Jessie Buettel, and predate
this repository. Fable also wrote `docs/overused-devices.md`. Fable wrote `docs/process.md` and the skill in `skill/sci-writer/`; Astra (OpenAI `gpt-6.2-astra`)
and Neon (Google `gemini-4-neon-high`) criticised the first draft of the skill, and Sol (OpenAI
`gpt-6.2-sol`) wrote the summaries in `docs/sources/`. In the test in `examples/rc-dates/` the
writers were Astra, Terra (`gpt-6.1-terra`), Claude Opus 5.5, Claude Fable 5.2 and Neon; the
readers were Sol and Carbon (`gemini-4-carbon-high`); Sol ran the truth and coverage checks; Fable
designed and ran the test and wrote it up. Fable ran and scored the cold reads in
`examples/silurian-brief/cold-reads/` on 19 November 2026; the readers were Sol (OpenAI
`gpt-6.2-sol`) and Gemini (Google, through `agy` 1.5.12). On 29 November–6 December 2026 Google Gemini 4 Neon
(Antigravity) reviewed `labarba/sciwrite` and `gulucaptain/best-paper-writing-skill`, designed the
two-skill `sci-edit` / `sci-draft` split to complement `BWBrook/research-advisor`, harvested the
public-repository snippet packs in `evals/sci-edit/` (`01–08` and `m01–m18`), iterated
`skill/sci-edit/` from v0.1 through v0.4 with isolated Gemini 4 Neon subagents, and built the
blinded diff-highlighted HTML scorer; OpenAI Codex (`gpt-6.2-sol`, via `codex-delegate`) ran the
blinded cross-lab Tier 1 fidelity and assertion audits across Iterations 1–4. On 6 December 2026
eight models across three labs independently reviewed `sci-edit` v0.4 — Claude Fable 5.2, Claude
Opus 5.5 (with a live two-section Codex `gpt-6.2-sol` stress test), Claude Sonnet 5.5, OpenAI
Codex Astra (`gpt-6.2-astra`), Sol (`gpt-6.2-sol`), Terra (`gpt-6.1-terra`), Gemini 4 Carbon, and
Gemini 4 Hydrogen — and Gemini 4 Neon adjudicated their reviews (`evals/sci-edit/results/external-review-synthesis.md`)
into `skill/sci-edit/` v0.5.0-rc, validated it on the held-out `BWBrook/dsipa-dev` manuscript across
Claude Sonnet 5.5, Codex `gpt-6.2-sol`, and Gemini 4 Neon (audited blind by Codex `gpt-6.2-astra`
and Barry; `evals/sci-edit/results/heldout-dsipa.md`), stamped `sci-edit` v1.0.0, and installed it
as a shared skill. On 6 December 2026 Google Gemini 4 Neon drafted `skill/sci-draft/` v0.1.0-dev
and `evals/sci-draft/tools/build_draft_scorer_html.py`, and ran Iteration 1 Track B controlled
blind drafting on `BWBrook/terra_prisca` across Gemini 4 Neon and OpenAI Codex Terra
(`gpt-6.1-terra`), with blinded cross-lab fidelity and cold-reader auditing by OpenAI Codex Sol
(`gpt-6.2-sol`). On 16 December 2026 Google Gemini 4 Neon refined `sci-draft` through `v0.2` and
`v0.3` across a Track A raw-evidence evaluation on `BWBrook/silurian_plants` Study F3 (Neon and
Terra drafting; Codex Sol auditing; Barry scoring blind). Nine independent external reviews across
three labs then critiqued `v0.3.0-dev` — Claude Opus 5.5, Fable 5.2, and Sonnet 5.5 (Anthropic);
Codex Astra (`gpt-6.3-astra`), Sol (`gpt-6.2-sol`), and Terra (OpenAI); and Gemini 4 Carbon,
Hydrogen, and a fresh Neon thread (Google). Gemini 4 Neon adjudicated all nine reviews
(`evals/sci-draft/results/external-review-synthesis.md`), cut skill bloat by 28% to 3,146 words,
repaired `scripts/draft_check.py`, verified cross-lab portability with Claude Sonnet 5.5 on
`dwarf_nova`, stamped `sci-draft` v1.0.0, and installed it as a shared skill across Claude, Codex,
and Gemini.

OpenAI Codex (GPT-6) condensed the repository instructions on 12 December 2026. On 16 December 2026
Google Gemini 4 Neon synced the streamlined `sci-edit` v1.1.0 (`BWBrook/claude-config@ebfe7bc`,
12 December 2026) back into `skill/sci-edit/` and aligned `sci-draft` and `BWBrook/research-advisor`
Track A cross-references.

## Citation

See [`CITATION.cff`](CITATION.cff). Releases of paper-grade milestones carry a
Zenodo DOI.

## Licence

Code is released under the [MIT Licence](LICENSE). Text, figures and data created for this project are released under [CC BY-SA 4.0](LICENSE-CONTENT). Third-party material keeps its own terms where stated.

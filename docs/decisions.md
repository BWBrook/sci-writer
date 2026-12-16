# Decisions

What has been decided, by whom. Proposals stay in `docs/founding-note.md` until Barry's reading of a
worked example confirms them.

## 2026-11-29: two craft skills complementing `research-advisor`, hill-climbed on short snippets (Barry)

Barry shifted development from `rc-dates` / `silurian-brief` whole-draft comparisons to a lighter,
faster loop focused on what rules and skills improve scientific writing rather than comparing
models:

- **Focus on systems, not model bake-offs:** "it's not so much which *model* writes better (which is
  what the blinded tests were meant to reveal); it's more about what system/rules/skill help most."
- **Two focused craft skills that complement `research-advisor`:**
  - `sci-edit` to review and rescue existing drafts (AI-authored drafts and human student drafts),
    complementing Track A's fresh-writer and pre-`scrivmark` polish workflow in
    `BWBrook/research-advisor` without imposing competing multi-agent orchestration.
  - `sci-draft` to write clean first drafts of journal articles and two-page briefs from settled
    evidence, complementing Track A/B/C communication in `research-advisor`.
  - Barry approved this division of labour ("Yes! This is really an excellent proposal for the
    division of labour. I heartily approve!").
- **Short snippets and selective human oracle:** Judging 2,000-word blinded drafts was too taxing
  and hard to separate. Hill-climbing instead uses short, high-signal snippets (100–250 words),
  with automated and cross-lab agent checks as a first filter and Barry as a selective blind oracle
  ranking short `A`/`B` pairs.
- **Starting order:** Build and hill-climb `sci-edit` first using real AI-accreted excerpts from
  public `BWBrook` repositories (`dSDM`, `terra_prisca`, `silurian_plants`, `dwarf-nova-memory`),
  plus `labarba/sciwrite`-style planted-error review fixtures and a clean restraint control.

## 2026-11-29: prose preferences confirmed from `sci-edit` Iteration 1 blind read (Barry)

Confirmed from Barry's blind reading of three A/B rescue pairs (`evals/sci-edit/results/iter-01.md`):

- **Connected prose over bold-header lists:** "The single paragraph is preferred over numbered
  points (in general, not strictly). Although dot points can break up text, they're unfortunately
  now seen as a classic AI tic, especially with a bolded first sentence on each point."
- **Avoid RLHF-sweet expressiveness:** Expressive pop-science phrasing can cross into "classic
  AI-formed prose that had been RLHFed to sound sweet... it just 'smelled' of AI." Prefer clear,
  plain prose without folksy openings or aphorisms, while watching that plain prose does not turn
  dense.
- **Do not sacrifice narrative flow to cut numbers:** On `01-dsdm-results`, Barry preferred the
  version with "better narrative flow, more readable (right balance of numbers vs explanatory
  text)" over a version whose sentence length swelled (27.9 words/sentence) while trying to
  paraphrase away numerals.
- **Additional AI tics and habits to moderate:** `"genuinely"`, padded transitions like `"also
  mattered"`, `"establishes X, not Y"` antitheses, and over-leaning on semicolons to break up long
  sentences.
- **Cold snippets work:** "I still prefer to evaluate cold snippets like this!"

## 2026-11-30: prose preferences and scorer format confirmed from `sci-edit` Iteration 2 (Barry)

Confirmed from Barry's blind reading of five single-paragraph micro-snippets (`m01–m05`) via the
interactive HTML scorer (`evals/sci-edit/results/iter-02.md`):

- **Prefer occasional parentheticals over em-dashes:** "I liked its use of occasional
  parentheticals (I do this a fair amount, in preference to em-dashes)."
- **Explanatory colon announce-then-explain is an AI tic:** Flagged `"shows why the margin is so
  narrow:"` as an AI tic.
- **Active voice in briefs:** Preferred `"After an external review, we re-timed..."` over nominalised
  `"re-timing the outbursts... showed"` ("Active voice is better."). Followed up across all prose:
  "In general, I prefer the active voice unless circumstances directly dictate otherwise."
- **Dominant remaining AI-rescue problem is "wood for trees":** Flagged on 7 of 10 cards even after
  sentence length, semicolons, and fidelity were fixed — rescues still walk through lab codes and
  sub-case grids instead of fronting the mechanism/takeaway and demoting internal labels.
- **Interactive side-by-side HTML A/B scorer works:** Short single-paragraph snippets with separate
  `+`/`−` tag chips and notes inside each Option A and Option B card were rated "*really* excellent".

## 2026-12-06: prose preferences and diff-highlighted scorer from `sci-edit` Iteration 3 (Barry)

Confirmed from Barry's blind reading of five fresh micro-snippets (`m06–m10`, `evals/sci-edit/results/iter-03.md`):

- **First-person active voice without wordiness:** Confirmed preference for first-person active voice
  (`m06`, `m08`, `m10`), paired with concision (`m10`: liked first-person active voice on one option
  and tighter length on the other).
- **Spreadsheet prose still fails:** On `m07` (both-weak), reciting parallel metrics (raw loss,
  percentage reduction, RMSE) and repeating horizon tags in consecutive sentences still felt
  `Too dense` and `Wood for trees`.
- **Vague filler flagged:** Flagged `"bear on older ancestors"` (`m09`) as an AI tic.
- **Diff-highlighted blind scorer requested:** For faster comparison across more snippets, show the
  original snippet with word-level diffs highlighted for each blinded option (plus a clean-prose
  toggle).

## 2026-12-06: `sci-edit` v0.4 reaches micro-snippet plateau; diff scorer confirmed; move to external review (Barry & Neon)

Confirmed from Barry's blind reading of seven fresh diff-highlighted pairs (`m12–m18`,
`evals/sci-edit/results/iter-04.md`) alongside blinded OpenAI Codex (`gpt-6.2-sol`) Tier 1 grading:

- **Diff-highlighted scorer confirmed:** "The diff-based approach we used here was really helpful."
  Barry evaluated 7 pairs rapidly and cleanly, with `Diff (all)` / `Added only` / `Clean prose`
  toggles and separate option-level chips.
- **Single-paragraph rescue prose has reached ceiling / diminishing returns:** Barry's blind picks
  split 4–3 (`v0.3` vs `v0.4`) with zero `both-weak` verdicts and zero `Wood for trees`, `Too dense`,
  or `AI tic / RLHF-sweet` faults across all 14 cards ("We must be getting close here, because I'm
  finding it hard to tie-break, and they're both much better than the original!").
- **Tier 1 cross-lab fidelity breaks the tie cleanly for `v0.4`:** `v0.4` scored 32/32 assertions,
  8/8 factual fidelity, and 6–2 blinded Codex preference (vs `v0.3` 30/32, 7/8 fidelity). On `m15`,
  `v0.3` sounded marginally smoother only because it collapsed `lower-tail p = 0.0076–0.047` to
  `all p < 0.05` — confirming why the cross-lab fidelity gate stays paired with human taste.
- **Next gate:** Stop further micro-snippet passes on `sci-edit` and commission independent external
  reviews of `skill/sci-edit/` v0.4 from seven models (Fable, Opus, Astra, Sol, Terra, Carbon,
  Argon) using the common prompt in `evals/sci-edit/external-review-prompt.md`, with Neon
  adjudicating the feedback before freezing `sci-edit` v1.0.

## 2026-12-06: eight-model cross-lab external review adjudicated into `sci-edit` v0.5.0-rc (Barry & Neon)

Barry commissioned eight independent read-only reviews of `sci-edit` v0.4 across three labs
(Claude Fable 5.2, Claude Opus 5.5, Claude Sonnet 5.5, OpenAI Codex Astra/Sol/Terra, Gemini 4
Carbon and Hydrogen; Hydrogen replaced deprecated Argon, and Sonnet was added) and gave Neon
editorial authority to filter, select, reject and integrate them
(`evals/sci-edit/results/external-review-synthesis.md`).

- **Adopted into `v0.5.0-rc`:** Repaired both worked examples in `ai-rescue.md` (Example B had
  fabricated facts; Example A had dropped CIs and laundered `Table S2`); simplified routing to two
  deliverables (`review` and `edit` with `rescue` / `line-edit` intensities) plus a scope modifier;
  made editing section-aware (Methods exempt from numeral trimming and forest-first, Limitations
  rankings preserved, redraft escalation added); added a lightweight whole-document map and
  standardised `### Change record`; replaced *Nature*-only abstract `CRITICAL` inflation with a
  venue/structured-abstract-aware rubric; added AI-draft structural checks and population-matched
  Pass 5 checks to `review-passes.md`; protected `[value]{.Cxx}` bindings, Quarto cross-refs, and
  domain terms; deleted broken local scanner paths and bundled a zero-dependency
  `skill/sci-edit/scripts/diff_invariants.py`.
- **Rejected or deferred:** Kept Barry's confirmed point-first / one-primary-metric / connected-prose
  defaults for Results, Discussion and briefs (scoped with Methods/ranked-list exemptions rather
  than deleted); kept `### Change record` proportional to edit scope rather than mandatory redline
  tables on single paragraphs; declined adding a trailing-participial rule (Opus showed `v0.4`'s ~8%
  rate already matches award-paper medians); deferred out-of-repo edits to `research-advisor` and
  `living-paper`.
- **Verified before `v1.0.0`:** Re-running Opus's exact two-section Codex `gpt-6.2-sol` stress test
  fixed all five `v0.4` whole-section regressions on the first pass, and `review`-mode checks
  confirmed zero `CRITICAL` inflation on `07` and a held-out CONSORT-style structured abstract.

## 2026-12-16: nine-model external review adjudicated, `sci-draft` v1.0.0 frozen, synced, and wired (Barry & Neon)

Barry commissioned nine independent read-only reviews of `sci-draft` `v0.3.0-dev` across three labs
(Claude Opus 5.5, Fable 5.2, and Sonnet 5.5; OpenAI Codex Astra, Sol, and Terra; Google Gemini 4
Carbon, Hydrogen, and a fresh Neon thread) and gave Neon editorial authority to adjudicate them
(`evals/sci-draft/results/external-review-synthesis.md`). Barry highlighted Opus's central warning:
"Opus was particularly insightful IMO, in this observation --- something to guard against: 'Verdict:
the core idea is right: decide what the argument is, which section owns each claim and which numbers
belong in the prose before writing anything. But v0.2 and v0.3 did to the skill what the founding
note says happened to the manuscripts: each slip the audit found became a new rule.'"

- **Adopted into `v1.0.0`:** Pruned skill bloat by 28% (`4,367 -> 3,146` words across four files,
  zero em-dashes, zero domain-specific leaks) by single-sourcing guardrails in `SKILL.md` and
  deleting the 28-line Step 4 micro-audit treatise; added interpretation contracts (`estimands.md`)
  and verbatim `Measured quantity` to the Claim Index plus a handover **Headline Crosswalk**;
  generalised the no-disclaimer-ending rule across Abstract, Discussion, and Brief (dropping
  compulsory positive recommendations on null/bound studies); made planning proportional (**Full**
  vs **Light** mode, skipping Methods and importing locked spines); routed handover notes to
  sidecars (`FINAL-coverage.md` / `<draft>-notes.md`) so buildable files stay clean; aligned
  `brief-craft.md` with `living-paper`'s two-page A4 spec (including metadata/displays, putting
  limits before implications, dropping template headings, permitting logged textbook glosses);
  generalised `article-craft.md` across Empirical, Methods/Software, and Synthesis/Perspective
  papers; and fixed all 12 verified parsing/counting edge cases in `scripts/draft_check.py`
  (including CSL-YAML `refs.yaml`, CI numeral collapsing, brief table words, and domain-general
  undefined-acronym checks).
- **Pre-freeze cross-lab non-palaeo verification:** Ran Claude Sonnet 5.5 (previously untested lab)
  on held-out astrophysics (`dwarf_nova`, `with` vs `no-skill`); `claude-with` produced a crisp
  209w Abstract, 778w+20w-table Brief (`0` dashes, `0` bold bullets, `0` warnings, study-specific
  headings, limits before implications), and complete sidecar Headline Crosswalk/Cut List.
- **Freeze & install:** Stamped `skill/sci-draft/` **`v1.0.0`**, synced globally via
  `~/.claude/skills/sci-draft/` (Claude, Codex, Gemini, and `mini`), and aligned `research-advisor`
  Stages A3a and A5 cleanly (adding scientist brief-prose/table verification at Stage A5).

## 2026-12-16: `sci-edit` v1.1.0 synced back to `sci-writer` and `research-advisor` Track A aligned (Barry & Neon)

- **Sync:** Synced the streamlined `sci-edit` **`v1.1.0`** (`claude-config@ebfe7bc`, 12 December
  2026 — removing rigid mode-table templates while keeping scientific/editorial safeguards and
  `scripts/diff_invariants.py`) from `~/.claude/skills/sci-edit/` back into `skill/sci-edit/` so the
  public repository matches the installed skill byte-for-byte.
- **Cross-repo alignment:** Updated `skill/sci-draft/SKILL.md` (both here and in `~/.claude`) and
  `BWBrook/research-advisor` Track A (`e4a7356`) to replace stale v0.1/v1.0 wording (`3-tier Number
  Budget`, backticked `` `review` ``/`` `rescue` `` mode flags, redundant `audit-ai-writing` at A3b)
  with `sci-draft` Full/Light mode interface contracts, plain `sci-edit` review-only/direct-rescue
  phrasing, and Stage A4 ingestion of `FINAL-coverage.md` (Headline Crosswalk and Cut List).

## 2026-12-16: `sci-draft` Iteration 2 Track A (`silurian_plants` F3 raw ledger) verdicts and Abstract-caveat rule (Barry & Neon)

Completed lean Track A blind evaluation of `skill/sci-draft/` `v0.2.0-dev` (`7ccb316`) vs undirected
baseline across Gemini 4 Neon and OpenAI Codex Terra (`gpt-6.1-terra`) drafting wholly fresh from
the raw `BWBrook/silurian_plants@b0c7467280` Study F3 evidence pack (`for-agents.md`,
`estimands.md`, `claims.csv`, `figures.md`, `refs.yaml`; existing prose excluded). Audited blind in
full by OpenAI Codex Sol (`gpt-6.2-sol`) and scored blind by Barry on 2 lean pairs (~2,900 words
total; `evals/sci-draft/results/iter-02-silurian-f3.md`):

- **Human readability vs estimand-fidelity split:** Barry picked **`sci-draft` v0.2 2–0** (`p01`
  Terra Article Opening: `"Both are quite good, slight edge to B"`; `p02` Neon Complete Brief:
  `"Both are *very* good. But rather than fence sit, I'd give A the edge in terms of clear prose,
  good audience pitch, and the right sort of language for a brief.."`). Simultaneously, Sol scored
  **`no-skill` 4–0** on strict `estimands.md` fidelity (raw error counts tied: Terra 3 vs 3, Neon
  14 vs 14) because narrative-hook and tightening pressure caused prominent estimand slips
  (Terra's Abstract shortened Murzuq's combined encounter product to `"local delivery"` and its brief
  omitted `431.2 Ma`; Neon's narrative hook created an unsupported `"20-million-year gap"` and
  spores-then-bodies chronology and dropped conditions beside `8–12×` / `15–23 Myr`).
- **Confirmed Abstract-closing rule (Barry, `p01`):** Flagged the closing sentence of both Abstracts
  (`"They do not establish..."` / `"These results describe conditions for compatibility, not..."`)
  as a classic AI tic: `"The last sentence of the abstract is a classic AI-tic way of caveating."` /
  `"Last sentence of abstract is, like A, a poor place to caveat."` Confirmed fix for `v0.3`: fold
  essential conditions positively into the finding sentence itself and close the Abstract on a
  concrete, positive scientific implication rather than a negative disclaimer list.
- **Lean 2-pair scorer format works:** ~2,900 words total across 2 pairs gave clear human signal in
  a single short pass while Codex Sol carried the full-manuscript estimand audit.

## 2026-12-16: `sci-draft` Iteration 1 Track B (`terra_prisca`) verdicts, AI-tic catches, and human-eval scale limit (Barry & Neon)

Completed Track B blind evaluation of `skill/sci-draft/` `v0.1.0-dev` vs undirected baseline across
Gemini 4 Neon and OpenAI Codex Terra (`gpt-6.1-terra`) on `BWBrook/terra_prisca` (6 model families,
9 papers; both journal article and two-page brief), audited blind by OpenAI Codex Sol (`gpt-6.2-sol`)
and scored blind by Barry across 6 complete sections (`evals/sci-draft/results/iter-01-terra-prisca.md`):

- **Overall result:** Barry split **3–3** (`Neon 2–1 with`, `Terra 1–2 with`); Sol scored **3–1 `with`**
  (**2–0 `with` on briefs**, 1–1 on articles). On Neon, `sci-draft` sharply cut sentence bloat and AI
  punctuation (`29.3 -> 20.1` w/sent, `16 -> 0` em-dashes, `63 -> 8` semicolons, `4 -> 0` brief bold
  bullets), whereas Terra was already concise at baseline (`17.6` w/sent) and over-pruned concrete
  anchors and model names under the Cut List.
- **Human-eval scale limit confirmed (Barry):** "This was a LOT of prose for me to work through. Too
  much really... this workflow is [not] really scalable to my attention, alas :( My overall impression
  is that they were all rather good though, haha." Future `sci-draft` human passes must stay small
  (2–3 targeted short pairs, ~1,500–2,000 words total), offloading full-manuscript fidelity and
  structural auditing to cross-lab agents (`Sol` / `Opus`) and mechanical scripts, and testing on raw
  multi-file evidence packs rather than pre-polished synthesis essays.
- **Exact-words phrasing catches (`p01`, `p02`):** Barry flagged `"confirms what the archiving buys"`,
  `"without foresight"`, `"four-decimal polynomial shifts"`, and `"what the printed record leaves open"`
  as AI tics or unclear jargon. Several were lifted verbatim from informal working prose in
  `docs/synthesis.md`, confirming that `sci-draft` v0.2 must translate working-note idioms into plain
  scientific prose, keep unglossed technical shorthand out of the Abstract, add an anti-over-pruning /
  named-entity floor (for concise models like Terra), and add a Step 4 conditionality-preservation
  check (for compressing models like Neon).
- **Early shared-skill rollout approved (Barry):** Installed `sci-draft` `v0.1.0-dev` into
  `~/.claude/skills/sci-draft/` (`7a5e32e`) and synced `mini` so active projects can use it immediately
  and receive future iterations automatically via `claude-config-sync`.

## 2026-12-06: held-out three-lab `dsipa-dev` validation, `sci-edit` v1.0.0 freeze, and single-source install (Barry & Neon)

Validated `sci-edit` `v0.5.0-rc` on an untouched 4,559-word manuscript (`BWBrook/dsipa-dev@fdbad64`
plus companion tables/figures) across Anthropic Claude Sonnet 5.5, OpenAI Codex `gpt-6.2-sol`, and
Google Gemini 4 Neon (9 runs: `edit` with skill vs baseline + `review` with skill), audited blind
by OpenAI Codex `gpt-6.2-astra` and scored blind by Barry across 6 complete sections (`d01–d06`;
`evals/sci-edit/results/heldout-dsipa.md`):

- **Blind human result:** `sci-edit` beat no-skill **4–2** overall (**2–0 Codex**, **2–0 Gemini**,
  **0–2 Claude** where Claude Sonnet over-preserved dense sentences, confirming Fable's prediction;
  Astra simultaneously rated `claude-with` strictly higher on full-manuscript fidelity and
  readability). Across all three labs, `sci-edit` cut word bloat vs baseline, kept zero dropped
  citations and zero spelling drift, and converged 3/3 in `review` mode on real manuscript defects.
- **Confirmed wording rule (`d03`):** Barry flagged `"During review,"` as confusing AI/process-log
  phrasing while favouring `"selected post hoc"`. Folded into `v1.0.0` alongside a Gotcha 5
  clarification against over-timidity on overloaded sentences and a final period-by-period
  sign-change / inline-pointer check.
- **Freeze & install layout confirmed (Barry: "I agree with your mounting recommenation."):**
  Stamped `skill/sci-edit/` **`v1.0.0`**, installed once globally in `~/.claude/skills/sci-edit/`
  (synced to Claude, Codex, and Gemini via `~/.claude/bin/install-shared-skills`), kept
  `BWBrook/sci-writer/skill/sci-edit/` as the public upstream source, and referenced `sci-edit` by
  name in `research-advisor/workflows/A-manuscript-rescue.md` without mounting duplicate copies.

## 2026-11-19: hypotheses to test, in Barry's words (Barry)

These are Barry's views with his own qualifications kept. They direct the first test and are not
yet decisions.

- On the cause: "this 'curse of knowledge' and accretion, I agree, lies at the core of the problem
  (hypothesis, admittedly)".
- On who writes: "I think having models from all three labs writing into a paper will help, but also
  one should take the 'lead author' role."
- On separating the work from the writing: "the idea of having action agents write 'papers for
  agents' as they go, with evidence ledgers etc., but then have a fresh agent(s) write the actual
  paper once the work is ready, is a great one."
- On the existing drafts: "I suspect that all the current draft papers might benefit from being
  re-written rather than fixed, although I'm not 100% on that, and we might want to work through a
  test case." The test case he named is `rc-dates`.
- Writers available for tests: Astra, Sol and Terra (OpenAI; of Terra, "a small model, but actually
  a good writer"), Fable and Opus (Anthropic), Carbon and Neon (Google).

## 2026-11-19: Barry's writing methods are committed (Barry)

Barry supplied four of his own documents on how to write a paper, one of them written with Jessie
Buettel. They are in `docs/methods/`. On committing them publicly: "commit those: Jessie gives her
imprimatur. It's meant for general helpfulness." The other project named in the agent prompts is
public: "Haze World is all public, yes, so that's fine too."

He also confirmed where the agent version of the method fell short. See the last section of
`docs/methods/README.md`.

## 2026-11-19: the standard is a draft fit for a last author (Barry)

Barry spoke this and the quotations are from the transcript. He works as the leader of a laboratory
whose members are AI agents: "Me as last author." He helps with the early ideas, gives decisions
when they are needed, and at the end reads the draft and returns comments and line edits, "just
like I would with the student or postdoc project". Journals do not yet list AI systems as authors,
so he is the named author and declares in the AI statement that he acted as senior author.

The problem this repository exists to solve is the draft he receives. "Everything that you need to
put in an article is there, but I can't read it. It's just not written for a person." He has "10 or
20 projects that are 90 to 95% done", and the writing is "a mental block for me to even try and
tackle it".

The aim is guidance and skills that let the agents "write a much better draft as their first draft
or as their near final draft that they present to me as the last author". Two constraints: "I also
don't want to reinvent the wheel", so the work builds on published guidance for scientific writing
and on what other scientists have already tried; and the answer should be "enduring", tested across
Claude, Codex and Gemini. The brief and the article "are the two we need to get right".

## 2026-11-19: overused devices are moderated, never banned (Barry)

Barry supplied a table of ten habits of AI prose. `docs/overused-devices.md` restates them in our
own words with examples from our own texts. On whether any is a fault in itself: "All are valid
writing methods, but rendered comical by a recent history of AI overuse (as was the now-famed
em-dash)." And: "nothing banned, but great care must always be made to moderate such stylistic
tricks."

The guiding rule: "everything is written in a careful, deliberative and measured hand, with a
[view] to communicative scientific clarity rather than an inclination towards rhetorical flourish."

On headings that state a finding: "Declarative finding headings are okay, again if used with care
and purpose."

## 2026-11-19: this repository (Barry)

Barry asked Fable to set up a repository for improving "the quality, tone and general communicative
value of the final written artefacts that attach to my science repos (the brief and articles
specifically)". He suggested the name `sci-writer`. Its purpose: "to create documentation as
guidance for new agents, and also be used to develop skills, read and summarise 'how to write' pdfs
that I have, etc." It "might include some checking/parsing code eventually" and "it'll be built by
iteration". Fable created it public from `BWBrook/open-repo-template` and wrote the founding files.
A fresh agent takes the work from here.

## 2026-11-16: the lanes (Barry)

One writer owns the voice; Barry reads first and is the final arbiter; a second model edits for the
reader; the agents that did the science check for truth and flag faults without rewriting. Barry:
"Yes, I agree with your proposal for how you'd run it. It's an excellent framework that keeps the
right lanes." Detail in `docs/founding-note.md`.

## 2026-11-16: audiences (Barry)

The brief is "journalistic (broad audience: anyone who stumbles on the repo)". The article is "for
the semi-specialist (i.e., targeted at palaeobotanists and their ilk, readable by any evolutionary
ecologist or biologist)".

## Confirmed before this repository existed (Barry)

`docs/founding-note.md` records these with their quotations. They are listed here so that the
guidance has one place to cite confirmed rules from.

- **The eight symptoms** of the agents' prose: every sentence defends itself; too many numbers; a
  private dialect; everything has equal weight; no author; nothing to picture; the order of the
  analysis and not of the argument; no enthusiasm. Barry agreed with the first seven and added the
  eighth (16 November 2026).
- **What good looks like**: one question; one argument a reader could repeat; the example before the
  rule; one job per paragraph; few numbers in the prose, with exact values in tables; ordinary words
  and one name for each thing; a stated view; omission. Barry called the list "on target" (16
  November 2026).
- **From his critique of the storyline paragraph** (16 November 2026): a term is not used before it
  is defined; a metaphor does not stand in for a literal statement; a quantity is introduced before
  it is used. The wording of these three rules is Fable's; the critique they rest on is his.
- **Restraint** (16 November 2026): "Short sentences where the conclusions land, but nothing can be
  overdone, or too clever."
- **Findings are stated positively** (10 November 2026): "main messages with a '... are not x'
  negation is bad form."
- **Point first, condition second, number last; one name per thing** (12 November 2026).
- **Caveats are gathered in one short section**, with the detail in a supplement table (15 November
  2026). He also found that the agents obeyed this "to extremis", so the section itself needs a
  limit.

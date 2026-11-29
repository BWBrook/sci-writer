# `sci-edit` Iteration 1 — Baseline (unassisted Neon) vs `sci-edit` v0.1

Date: 29 November 2026.  
Writer model (held constant across both arms): Google Gemini 4 Neon (Antigravity isolated subagents).  
Tier 1 cross-lab fidelity & assertion grader (blinded): OpenAI Codex (`gpt-6.2-sol`, high effort, via `codex-delegate`).  
Tier 2 human oracle (blinded): Barry W. Brook.

## Headline outcome

- **Review mode (`06`, `07`, `08` — Tier 1 blinded Codex audit):** `sci-edit` v0.1 scored **18/18 assertions and 3/3 factual fidelity**, versus **14/18 assertions and 0/3 fidelity** for unassisted Neon.
- **Rescue mode (`01–05` — Tier 1 blinded Codex audit):** `sci-edit` v0.1 scored **19/22 assertions (3/5 fidelity)** versus **18/22 assertions (3/5 fidelity)** for Baseline.
- **Rescue mode (`01`, `03`, `05` — Tier 2 Barry blind verdicts):** **`sci-edit` v0.1 won 2–1** (won `03` and `05`; lost `01`).

---

## Tier 1 detailed breakdown (Codex `sol`, blinded)

| ID | Task | Mode | Baseline assertions | Baseline fidelity | `v01` assertions | `v01` fidelity | Key Tier 1 findings |
|---|---|---|---:|---:|---:|---:|---|
| 01 | `dsdm-results` | rescue | 4/5 | Pass | 5/5 | **Fail** | Baseline kept private shorthand (`development predictions`, `target-only`); `v01` added unsupported exclusivity (`"turned modestly positive only with the full pool"`). |
| 02 | `haze-results` | rescue | 4/5 | Pass | 4/5 | Pass | Both arms kept the figure-led closing sentence (`Figure 2*c* compares...`). |
| 03 | `silurian-conditions` | rescue | 3/4 | **Fail** | 3/4 | Pass | Both left internal shorthand (`the step, the rises`, `model of (e)`) unexplained; Baseline misattached `"whose size follows..."` to fossils rather than the conditional requirement. |
| 04 | `dwarf-nova-abstract` | rescue | 4/4 | Pass | 4/4 | Pass | Both clean (174w / 175w). |
| 05 | `haze-brief` | rescue | 3/4 | **Fail** | 3/4 | **Fail** | Baseline dropped `"measured over small changes"`; `v01` dropped the `"on the haze-cooling branch"` regime condition. |
| 06 | `student-camera-trap` | review | 8/8 | **Fail** | 8/8 | Pass | Baseline bloated to 1,685w (technical peer review + full rewrite) and overstated latency as direct evidence of detection rate; `v01` (1,262w) stayed in scope with exact severity tags and untagged Content notes. |
| 07 | `abstract-no-result` | review | 2/6 | **Fail** | 6/6 | Pass | Baseline missed venue defaults and move-tagging, kept non-essential plot/covariate counts, graded missing result below CRITICAL, and silently strengthened `"may fail"` → `"will fail"`. |
| 08 | `clean-control` | review | 4/4 | **Fail** | 4/4 | Pass | Baseline mislabelled observed pond calling share as `"occupancy"` and added two minor nitpicks; `v01` reported 0 CRITICAL / 0 MAJOR / 0 MINOR ("Leave the prose as written") and placed the two-season pooling question under Content notes. |
| **Total** | | | **32/40** | **3/8** | **37/40** | **6/8** | |

---

## Tier 2 blind oracle verdicts (Barry W. Brook, 29 November 2026)

| Pair | Snippet | Blind A | Blind B | Winner | Barry's verbatim verdict |
|---|---|---|---|---|---|
| 1 | `01-dsdm-results` | `v01` | **Baseline** | **Baseline** | "Better narrative flow, more readable (right balance of numbers vs explanatory text) although 'genuinely' and 'also mattered' are somewhat AI tics." |
| 2 | `03-silurian-conditions` | Baseline | **`v01`** | **`v01`** | "More readable: prose is less dense than A, although still a little too clipped at times, and over-leans on semi-colons to break up long sentences, e.g. in paragraph 2. Sample A has AI tics like 'establishes x, not y'. Both suffer a little from feeling 'too close' to the topic versus considering their readers (wood for trees issue) although this is probably a side effect of us using snippets. I still prefer to evaluate cold snippets like this!" |
| 3 | `05-haze-brief` | **`v01`** | Baseline | **`v01`** | "The single paragraph is preferred over numbered points (in general, not strictly). Although dot points can break up text, they're unfortunately now seen as a classic AI tic, especially with a bolded first sentence on each point. Sample A reads well overall, although sometimes it got a little dense. Sample B prose was clear, and often felt like it was a person talking to the reader (it felt more expressive), after putting aside the numbered-point layout (not a crime, as I said, but needs to be used with care). But that expressiveness sometimes hinted at classic AI-formed prose that had been RLHFed to sound sweet… Hard to express exactly, but it just 'smelled' of AI. So if pressed, I'd favour A." |

---

## Diagnosis and changes queued for `sci-edit` v0.2

1. **Do not trade narrative flow and sentence clarity for mechanical numeral trimming (`01`, `03`, `05`).** Trying to compress numbers while keeping every contrast pushed `v01` to 27.9 words/sentence on `01`, 41–49 word sentences with parenthetical em-dashes on `05`, and semicolon-spliced sentences on `03`. Keep sentences direct (~15–25 words, one clear move each), break long clauses into separate sentences rather than leaning on semicolons or parenthetical em-dashes, and prefer a crisp anchor number over awkward paraphrase (`"roughly half those gains"`).
2. **Tighten qualification fidelity under simplification (`01`, `05`).** Never introduce unsupported exclusivity words (`"only"`) when summarising two endpoints, and preserve physical-regime conditions (`"once methane is abundant enough to form a cooling haze"`) and local-slope qualifiers (`"over small changes"`) when translating for lay readers.
3. **Add Barry's newly confirmed AI tells to `ai-rescue.md` and `check_tier1.py`.** Specifically: `"genuinely"`, padded additive topic openings (`"also mattered"`, `"also depended"`), bold-lead-in numbered/bullet lists in running prose, semicolon-spliced long sentences, and RLHF-sweet pop-science openings (`"Planets do not warm or cool overnight"`).
4. **Close the two structural gaps in `ai-rescue.md` (`02`, `03`).** Bring the "lead with the finding, not the figure" rule explicitly into `ai-rescue.md` (so rescue mode rewrites `Figure 2c compares...`), and add a "step back from the trees" reader-perspective pass to orient outside readers rather than leaving opaque script shorthand bare.

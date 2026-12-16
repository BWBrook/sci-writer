#!/usr/bin/env python3
"""Zero-dependency mechanical self-check for sci-draft manuscripts and briefs.

Inspects a drafted Markdown article or two-page plain-language brief for common
frontier-agent drafting traps: section word budgets, two-page brief overrun,
spreadsheet-prose numeral density in Results/Discussion (Methods exempt),
long 35+ word sentences, consecutive short-sentence runs, em-dash/semicolon
counts, bold-lead-in bullet clusters, workflow-diary phrases, raw `(C01)` claim
IDs in briefs, unresolved `[TODO]` markers, and missing BibTeX keys.

Standard library only. Treat counts strictly as places to look, never as targets.

Usage:
  python3 scripts/draft_check.py draft.md
  python3 scripts/draft_check.py draft.md --bib refs.bib
  python3 scripts/draft_check.py brief.md --brief
  python3 scripts/draft_check.py draft.md --json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

FOOTER_RE = re.compile(r"\n+(?:---\s*\n+)?###\s*(?:Drafting notes|Change record)[\s\S]*$", re.I)
WORD_RE = re.compile(r"[A-Za-z][A-Za-z'’-]*")
NUM_RE = re.compile(r"(?<![A-Za-z0-9_.])[-−+]?\d[\d,]*(?:\.\d+)?%?")
CITE_RE = re.compile(r"(?<![A-Za-z0-9._%+-])@([A-Za-z][A-Za-z0-9_.:-]*)")
RAW_CLAIM_ID_RE = re.compile(r"\((?:C\d{2,}(?:,\s*C\d{2,})*)\)")
TODO_RE = re.compile(r"\[(?:TODO|citation needed)[^\]]*\]", re.I)
BOLD_BULLET_RE = re.compile(r"(?m)^\s*(?:[-*]|\d+\.)\s+\*\*[^*]{2,80}\*\*")
WORKFLOW_TRACE_RE = re.compile(
    r"\b(?:during review|review-stage|supplied results?|provided results?|in the provided|according to the input)\b",
    re.I,
)
BRIEF_SHORTHAND_RE = re.compile(r"\b(?:Myr|Gyr|kyr|Ma|Ga|ka|RMSE|MAE|AIC|BIC)\b")
ABBREV_PATS = (
    r"\b(?:e\.g\.|i\.e\.|w\.r\.t\.|i\.i\.d\.)",
    r"\bet al\.",
    r"\b(?:Fig|Figs|Tab|Eq|Eqs|Sec|cf|vs|etc|resp|approx|Dr|Prof)\.",
    r"(?<=\d)\.(?=\d)",
)


def strip_footer(text: str) -> str:
    return FOOTER_RE.sub("", text).strip()


def split_sentences(text: str) -> list[str]:
    prot = text
    for pat in ABBREV_PATS:
        prot = re.sub(pat, lambda m: m.group().replace(".", "\uE000"), prot, flags=re.I)
    out, start = [], 0
    for m in re.finditer(r"(?<=[.!?])\s+(?=[A-Z\[“\"(])", prot):
        out.append(text[start:m.start()].strip())
        start = m.end()
    if text[start:].strip():
        out.append(text[start:].strip())
    return [s for s in out if s]


def scrub_markup(text: str) -> str:
    t = re.sub(r"(?s)^---\n.*?\n---\n", "", text)
    t = re.sub(r"(?s)```.*?```", "", t)
    t = re.sub(r"(?s)\$\$.*?\$\$", " EQN ", t)
    t = re.sub(r"\$[^$\n]*\$", " MATH ", t)
    t = re.sub(r"\[([^\]@]*)\]\{\.[^}]*\}", r"\1", t)
    t = re.sub(r"\[@[^\]]*\]", "", t)
    t = re.sub(r"@[A-Za-z][A-Za-z0-9_.:-]*", "", t)
    return t


def count_data_numerals(para: str) -> int:
    p = re.sub(r"\b(?:Fig(?:ure)?s?\.?|Table|Tab\.|Section|ESM|Appendix|S)\s*S?\d+(?:\.\d+)*[A-Za-z]?\b", " ", para, flags=re.I)
    p = re.sub(r"\b(?:19|20)\d{2}\b", " ", p)  # years in citations/dates aren't spreadsheet clutter
    p = re.sub(r"(?m)^\s*\d+\.\s+", " ", p)
    return len(NUM_RE.findall(p))


def split_sections(text: str) -> list[tuple[str, str]]:
    text = re.sub(r"(?s)^---\n.*?\n---\n", "", text).strip()
    matches = list(re.finditer(r"(?m)^##\s+(.+)$", text))
    if not matches:
        return [("Body", text)]
    secs = []
    preamble = text[:matches[0].start()].strip()
    if preamble:
        # Strip top-level # title line so only lead prose is counted in Opening
        pre_body = re.sub(r"(?m)^#\s+.+$", "", preamble).strip()
        if pre_body:
            secs.append(("Opening", pre_body))
    for i, m in enumerate(matches):
        name = m.group(1).strip()
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        secs.append((name, text[start:end].strip()))
    return secs


def is_methods_section(name: str) -> bool:
    return bool(re.search(r"\b(methods?|materials|design|protocol|corpus)\b", name, re.I))


def is_references_section(name: str) -> bool:
    return bool(re.search(r"^\s*(?:references|bibliography|works cited)\b", name, re.I))


def parse_bib_keys(bib_path: Path) -> set[str]:
    raw = bib_path.read_text(encoding="utf-8")
    return set(re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", raw))


def analyse(raw: str, is_brief: bool = False, bib_keys: set[str] | None = None) -> dict:
    body = strip_footer(raw)
    has_notes = body != raw.strip()
    secs = split_sections(body)

    sec_words: dict[str, int] = {}
    dense_num_paras: list[dict] = []
    long_sents = 0
    short_run_max = 0
    total_words = 0
    total_sents = 0

    for name, content in secs:
        if is_references_section(name):
            continue
        cleaned = scrub_markup(content)
        words_in_sec = len(WORD_RE.findall(cleaned))
        sec_words[name] = words_in_sec
        methods = is_methods_section(name)

        for idx, block in enumerate(re.split(r"\n\s*\n", cleaned), start=1):
            b = block.strip()
            if not b or b.startswith(("#", "|", ">", "![", "<")):
                continue
            bwords = WORD_RE.findall(b)
            if len(bwords) < 8:
                continue
            total_words += len(bwords)
            sents = split_sentences(b)
            total_sents += len(sents)
            cur_short = 0
            for s in sents:
                sw = len(WORD_RE.findall(s))
                if sw > 35:
                    long_sents += 1
                cur_short = cur_short + 1 if sw < 15 else 0
                short_run_max = max(short_run_max, cur_short)
            if not methods:
                n_nums = count_data_numerals(b)
                if n_nums >= 6:
                    dense_num_paras.append({
                        "section": name,
                        "paragraph": idx,
                        "numerals": n_nums,
                        "words": len(bwords),
                        "preview": " ".join(b.split())[:90],
                    })

    # Exclude References section from body-level punctuation/workflow scans too
    prose_body = "\n\n".join(c for n, c in secs if not is_references_section(n))
    cited = {
        k for k in CITE_RE.findall(prose_body)
        if not re.match(r"^(?:fig|tbl|sec|eq|lst)-", k, re.I)
    }
    missing_bib = sorted(cited - bib_keys) if bib_keys is not None else []

    warnings: list[str] = []
    if is_brief and total_words > 950:
        warnings.append(f"Brief prose is {total_words} words (target 750-950w for two A4 pages with displays).")
    if RAW_CLAIM_ID_RE.search(prose_body) and is_brief:
        warnings.append(f"Raw parenthetical claim IDs found in brief prose: {RAW_CLAIM_ID_RE.findall(prose_body)}")
    if is_brief and BRIEF_SHORTHAND_RE.search(prose_body):
        sh = sorted(set(BRIEF_SHORTHAND_RE.findall(prose_body)))
        warnings.append(f"Specialist shorthand in brief (check plain-English gloss or spell out): {sh}")
    if WORKFLOW_TRACE_RE.search(prose_body):
        warnings.append(f"Workflow-diary phrases found: {sorted(set(m.lower() for m in WORKFLOW_TRACE_RE.findall(prose_body)))}")
    if missing_bib:
        warnings.append(f"Citation keys absent from bibliography: {missing_bib}")

    return {
        "mode": "brief" if is_brief else "article",
        "total_words": total_words,
        "sentences": total_sents,
        "words_per_sentence": round(total_words / (total_sents or 1), 1),
        "section_words": sec_words,
        "sentences_over_35w": long_sents,
        "short_run_max": short_run_max,
        "em_dashes": prose_body.count("—"),
        "semicolons": prose_body.count(";"),
        "bold_lead_bullets": len(BOLD_BULLET_RE.findall(prose_body)),
        "dense_numeral_paragraphs": dense_num_paras,
        "todo_markers": TODO_RE.findall(prose_body),
        "has_drafting_notes": has_notes,
        "missing_bib_keys": missing_bib,
        "warnings": warnings,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Mechanical self-check for sci-draft outputs.")
    ap.add_argument("draft", help="Path to drafted Markdown file")
    ap.add_argument("--brief", action="store_true", help="Apply two-page brief budget checks")
    ap.add_argument("--bib", help="Optional .bib file to verify citation keys")
    ap.add_argument("--json", action="store_true", help="Emit JSON output")
    args = ap.parse_args()

    bib_keys = parse_bib_keys(Path(args.bib)) if args.bib else None
    res = analyse(Path(args.draft).read_text(encoding="utf-8"), is_brief=args.brief, bib_keys=bib_keys)

    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"Draft ({res['mode']}): {res['total_words']} words | {res['sentences']} sents ({res['words_per_sentence']} w/sent)")
        print("Sections:", ", ".join(f"{k}={v}w" for k, v in res["section_words"].items()))
        print(
            f"Mechanics: >35w={res['sentences_over_35w']} | short_run_max={res['short_run_max']} "
            f"| em_dashes={res['em_dashes']} | semicolons={res['semicolons']} "
            f"| bold_bullets={res['bold_lead_bullets']} | drafting_notes={res['has_drafting_notes']}"
        )
        if res["dense_numeral_paragraphs"]:
            print(f"Dense numeral paragraphs (non-Methods, >=6 data numerals): {len(res['dense_numeral_paragraphs'])}")
            for d in res["dense_numeral_paragraphs"][:6]:
                print(f"  - {d['section']} ¶{d['paragraph']}: {d['numerals']} nums / {d['words']}w ({d['preview']}...)")
        if res["todo_markers"]:
            print(f"TODO markers ({len(res['todo_markers'])}): {res['todo_markers'][:6]}")
        for w in res["warnings"]:
            print(f"WARN: {w}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

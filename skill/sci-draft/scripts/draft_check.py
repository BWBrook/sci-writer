#!/usr/bin/env python3
"""Zero-dependency mechanical self-check for sci-draft manuscripts and briefs.

Inspects a drafted Markdown article or two-page plain-language brief for common
frontier-agent drafting traps: section and table word counts, two-page brief
overrun, dense numeral paragraphs in non-Methods prose (counting an estimate
with its CI/SD/SE as one anchor), long 35+ word sentences, choppy fragment runs
(<10w), em-dashes/semicolons in clean prose, bold-lead-in bullets, workflow-
diary phrases, raw claim IDs in briefs, undefined acronyms in briefs, body vs
handover [TODO] markers, and missing citations against .bib or CSL-YAML
refs.yaml files.

Standard library only. Treat counts strictly as places to inspect, never targets.

Usage:
  python3 ~/.claude/skills/sci-draft/scripts/draft_check.py draft.md
  python3 ~/.claude/skills/sci-draft/scripts/draft_check.py draft.md --bib refs.yaml
  python3 ~/.claude/skills/sci-draft/scripts/draft_check.py brief.md --brief
  python3 ~/.claude/skills/sci-draft/scripts/draft_check.py draft.md --json
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

FOOTER_RE = re.compile(r"\n+(?:---\s*\n+)?#{2,3}\s*(?:Drafting notes|Change record)[\s\S]*$", re.I)
WORD_RE = re.compile(r"[A-Za-z][A-Za-z'’-]*")
NUM_RE = re.compile(r"(?<![A-Za-z0-9_.])[-−+]?\d[\d,]*(?:\.\d+)?%?")
# Match Pandoc citation keys including suppress-author [-@key] and narrative @key, excluding email addresses.
CITE_RE = re.compile(r"(?<![A-Za-z0-9._%+])(?<![A-Za-z0-9]-)@([A-Za-z][A-Za-z0-9_.:-]*)")
RAW_CLAIM_ID_RE = re.compile(
    r"(?:\(|\[)C\d{2,}(?:\s*(?:[,;]|–|-)\s*C?\d{2,})*(?:\)|\])"
)
TODO_RE = re.compile(r"\[(?:TODO|citation needed)[^\]]*\]", re.I)
BOLD_BULLET_RE = re.compile(r"(?m)^\s*(?:[-*]|\d+\.)\s+\*\*[^*]{2,80}\*\*")
WORKFLOW_TRACE_RE = re.compile(
    r"\b(?:during review|review-stage|supplied results?|provided results?|in the provided|according to the input)\b",
    re.I,
)
DIGIT_TIME_UNIT_RE = re.compile(r"\b\d+(?:\.\d+)?\s*(?:Myr|Gyr|kyr|Ma|Ga|ka)\b")
ACRONYM_RE = re.compile(r"\b(?:[A-Z][A-Z0-9]{2,6}s?|OR|HR|RR|LR)\b")
EVERYDAY_ACRONYMS = {
    "AI", "DNA", "RNA", "UK", "US", "USA", "EU", "UN", "A4", "PDF", "CSV",
    "DOCX", "HTML", "URL", "DOI", "CO", "CI", "SD", "SE", "IQ", "UV", "IR",
    "GDP", "WHO", "NASA", "IPCC", "ISO", "MIT", "CC", "BY", "SA", "AD", "BC",
    "CE", "BCE", "OK", "TV", "PC", "IT", "ID", "II", "III", "IV", "VI", "VII",
}
ABBREV_PATS = (
    r"\b(?:e\.g\.|i\.e\.|w\.r\.t\.|i\.i\.d\.|s\.d\.|s\.e\.|U\.S\.|U\.K\.)",
    r"\bet al\.",
    r"\b(?:Fig|Figs|Tab|Eq|Eqs|Sec|cf|vs|etc|resp|approx|ca|sp|spp|Dr|Prof|No|Vol)\.",
    r"\b[A-Z]\.(?=\s+[A-Z])",  # author initials (e.g. R. A. Fisher)
    r"(?<=\d)\.(?=\d)",
)
# Uncertainty intervals attached to an estimate count as one anchor with the estimate.
UNCERTAINTY_SPAN_RE = re.compile(
    r"\(\s*(?:\d{2}(?:\.\d+)?%\s*)?(?:CI|CrI|HPD|PI|IQR|SD|SE|s\.d\.|s\.e\.|range)\b[^)]{0,45}\)"
    r"|\s*(?:±|\+/-)\s*\d[\d,]*(?:\.\d+)?%?",
    re.I,
)
PAREN_CITE_LIST_RE = re.compile(r"\([^()]*\b(?:19|20)\d{2}[a-z]?\b[^()]*\)")
PAREN_DISPLAY_RE = re.compile(
    r"\([^()]*\b(?:Fig(?:ure)?s?\.?|Table|Tab\.|Eq(?:uation)?s?\.?|Section|Appendix|ESM|Supplement)\b[^()]*\)",
    re.I,
)


def split_body_and_footer(raw: str) -> tuple[str, str]:
    m = FOOTER_RE.search(raw)
    if not m:
        return raw.strip(), ""
    return raw[:m.start()].strip(), raw[m.start():].strip()


def strip_frontmatter(text: str) -> str:
    return re.sub(r"(?s)^---\n.*?\n---\n", "", text).strip()


def split_sentences(text: str) -> list[str]:
    prot = text
    for pat in ABBREV_PATS:
        prot = re.sub(pat, lambda m: m.group().replace(".", "\uE000"), prot, flags=re.I)
    out, start = [], 0
    # Break after . ! ? (optionally followed by closing quote/paren) before uppercase, digit, italic/bold, code, quote, or bracket
    for m in re.finditer(r'(?<=[.!?])(?:["”’)\]])?\s+(?=[A-Z0-9*`_\[“"(\'])', prot):
        out.append(text[start:m.start()].strip())
        start = m.end()
    if text[start:].strip():
        out.append(text[start:].strip())
    return [s for s in out if s]


def scrub_markup(text: str) -> str:
    t = strip_frontmatter(text)
    t = re.sub(r"(?s)```.*?```", "", t)
    t = re.sub(r"`[^`\n]+`", " code ", t)
    t = re.sub(r"(?s)\$\$.*?\$\$", " eqn ", t)
    t = re.sub(r"\$[^$\n]*\$", " math ", t)
    t = re.sub(r"\[([^\]@]*)\]\{\.[^}]*\}", r"\1", t)
    t = re.sub(r"\[[^\]]*@[A-Za-z][A-Za-z0-9_.:-]*[^\]]*\]", "", t)
    t = re.sub(r"(?<![A-Za-z0-9._%+-])-?@[A-Za-z][A-Za-z0-9_.:-]*", "", t)
    return t


def scrub_for_punctuation(prose: str) -> str:
    """Remove citation and display-pointer parentheticals before counting prose semicolons."""
    t = PAREN_CITE_LIST_RE.sub("", prose)
    t = PAREN_DISPLAY_RE.sub("", t)
    return t


def count_data_numerals(para: str) -> int:
    p = UNCERTAINTY_SPAN_RE.sub(" ", para)
    p = re.sub(
        r"\b(?:Fig(?:ure)?s?\.?|Table|Tab\.|Eq(?:uation)?s?\.?|Section|ESM|Appendix|S)\s*S?\d+(?:\.\d+)*[A-Za-z]?\b",
        " ",
        p,
        flags=re.I,
    )
    # Strip four-digit years only when not preceded by sample-size prefixes (n = 2000)
    p = re.sub(r"(?<!n = )(?<!N = )(?<!n=)(?<!N=)\b(?:19|20)\d{2}\b", " ", p)
    p = re.sub(r"(?m)^\s*\d+\.\s+", " ", p)
    return len(NUM_RE.findall(p))


def split_sections(text: str) -> list[tuple[str, str]]:
    text = strip_frontmatter(text)
    matches = list(re.finditer(r"(?m)^##\s+(.+)$", text))
    # Support #-level sectioned manuscripts (e.g., Quarto # Introduction / # Methods) when no ## sections exist
    if not matches:
        h1 = list(re.finditer(r"(?m)^#\s+(.+)$", text))
        if len(h1) >= 2:
            matches = h1
        else:
            return [("Body", text)]
    secs: list[tuple[str, str]] = []
    preamble = text[:matches[0].start()].strip()
    if preamble:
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
    if re.search(r"\b(results?|discussion|findings?|comparison|implications?|limitations?)\b", name, re.I):
        return False
    return bool(
        re.search(
            r"\b(methods?|materials?|design|protocol|corpus|statistical\s+analysis|"
            r"model\s+(?:formulation|description|setup)|algorithm|simulation\s+setup|"
            r"implementation|architecture|study\s+(?:area|site|system)|"
            r"experimental\s+procedures?|evidence|data\s+and\s+(?:code|methods))\b",
            name,
            re.I,
        )
    )


def is_references_section(name: str) -> bool:
    return bool(re.search(r"^\s*(?:\d+\.?\s+)?(?:references|bibliography|works cited|sources)\b", name, re.I))


def parse_bib_keys(bib_path: Path) -> set[str]:
    raw = bib_path.read_text(encoding="utf-8")
    suf = bib_path.suffix.lower()
    if suf in {".yaml", ".yml"}:
        return set(re.findall(r"(?m)^\s*(?:-\s*)?(?:id|citation-key):\s*['\"]?([A-Za-z0-9_.:-]+)['\"]?\s*$", raw))
    return set(re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", raw))


def extract_citations(text: str) -> set[str]:
    cleaned = re.sub(r"(?s)```.*?```", "", strip_frontmatter(text))
    cleaned = re.sub(r"`[^`\n]+`", "", cleaned)
    keys: set[str] = set()
    for raw_key in CITE_RE.findall(cleaned):
        k = raw_key.rstrip(".,;:)")
        if not k or re.match(r"^(?:fig|tbl|sec|eq|lst|sup|app)-", k, re.I):
            continue
        keys.add(k)
    return keys


def find_undefined_acronyms(prose: str) -> list[str]:
    clean = TODO_RE.sub(" ", prose)
    defined = set(re.findall(r"\(([A-Z][A-Z0-9]{1,6})\)", clean))
    found: set[str] = set()
    for m in ACRONYM_RE.findall(clean):
        base = m[:-1] if m.endswith("s") and len(m) >= 3 else m
        if base in EVERYDAY_ACRONYMS or base in defined:
            continue
        # Ignore bare claim IDs handled separately (C01)
        if re.fullmatch(r"C\d{2,}", base):
            continue
        found.add(base)
    return sorted(found)


def analyse(raw: str, is_brief: bool = False, bib_keys: set[str] | None = None) -> dict:
    body, footer = split_body_and_footer(raw)
    has_notes = bool(footer)
    secs = split_sections(body)

    sec_words: dict[str, int] = {}
    dense_num_paras: list[dict] = []
    prose_blocks: list[str] = []
    long_sents = 0
    short_run_max = 0
    total_words = 0
    table_words = 0
    total_sents = 0
    has_sources = False

    for name, content in secs:
        if is_references_section(name):
            has_sources = True
            continue
        cleaned = scrub_markup(content)
        # Replace heading lines with blank lines so tight prose right after ### Heading is never skipped
        cleaned_no_hdrs = re.sub(r"(?m)^#{1,6}\s+.+$", "\n", cleaned)
        words_in_sec = 0
        methods = is_methods_section(name)

        for idx, block in enumerate(re.split(r"\n\s*\n", cleaned_no_hdrs), start=1):
            b = block.strip()
            if not b or b.startswith(("![", "<", "---")):
                continue
            # Count Markdown tables separately (never hidden from brief budget)
            if b.startswith("|") or (len(b.splitlines()) >= 2 and "|" in b.splitlines()[0] and re.search(r"\|[-:\s]+\|", b.splitlines()[1])):
                table_words += len(WORD_RE.findall(b))
                continue
            # Unwrap blockquote lead decks so brief decks are counted as prose
            if b.startswith(">"):
                b = " ".join(ln.lstrip(">").strip() for ln in b.splitlines()).strip()
            bwords = WORD_RE.findall(b)
            if not bwords:
                continue
            words_in_sec += len(bwords)
            total_words += len(bwords)
            prose_blocks.append(b)
            sents = split_sentences(b)
            total_sents += len(sents)
            cur_short = 0
            for s in sents:
                sw = len(WORD_RE.findall(s))
                if sw > 35:
                    long_sents += 1
                cur_short = cur_short + 1 if 0 < sw < 10 else 0
                short_run_max = max(short_run_max, cur_short)
            if not methods and len(bwords) >= 8:
                n_nums = count_data_numerals(b)
                if n_nums >= 6:
                    dense_num_paras.append({
                        "section": name,
                        "paragraph": idx,
                        "numerals": n_nums,
                        "words": len(bwords),
                        "preview": " ".join(b.split())[:90],
                    })
        sec_words[name] = words_in_sec

    clean_prose = "\n\n".join(prose_blocks)
    punct_prose = scrub_for_punctuation(clean_prose)

    # Citations check on non-reference sections
    non_ref_raw = "\n\n".join(c for n, c in secs if not is_references_section(n))
    cited = extract_citations(non_ref_raw)
    missing_bib = sorted(cited - bib_keys) if bib_keys is not None else []

    body_todos = TODO_RE.findall(clean_prose)
    handover_todos = TODO_RE.findall(footer) if footer else []

    em_dashes = punct_prose.count("—") + len(re.findall(r"(?<!-)(?:---)(?!-)", punct_prose)) + punct_prose.count(" – ")
    semicolons = punct_prose.count(";")
    bold_bullets = len(BOLD_BULLET_RE.findall(clean_prose))

    warnings: list[str] = []
    if is_brief:
        total_with_tables = total_words + table_words
        if table_words > 0 and total_with_tables > 950:
            warnings.append(
                f"Brief has {total_words} prose + {table_words} table = {total_with_tables} words "
                "(target ~650-850w prose with 1 display so <= 2 rendered A4 pages with metadata)."
            )
        elif table_words == 0 and total_words > 1000:
            warnings.append(
                f"Brief prose is {total_words} words (target ~650-850w with displays or <= 1,000w text-only for 2 A4 pages)."
            )
        if RAW_CLAIM_ID_RE.search(clean_prose):
            warnings.append(f"Raw claim IDs found in brief prose: {RAW_CLAIM_ID_RE.findall(clean_prose)}")
        undef_acr = find_undefined_acronyms(clean_prose)
        if undef_acr:
            warnings.append(f"Undefined acronyms in brief (verify plain gloss): {undef_acr}")
        digit_units = sorted(set(DIGIT_TIME_UNIT_RE.findall(clean_prose)))
        if digit_units:
            warnings.append(f"Specialist time-unit shorthand in brief (consider spelling out): {digit_units[:6]}")
    if WORKFLOW_TRACE_RE.search(clean_prose):
        warnings.append(f"Workflow-diary phrases found: {sorted(set(m.lower() for m in WORKFLOW_TRACE_RE.findall(clean_prose)))}")
    if missing_bib:
        warnings.append(f"Citation keys absent from bibliography ({len(missing_bib)}/{len(cited)} checked): {missing_bib}")

    return {
        "mode": "brief" if is_brief else "article",
        "total_words": total_words,
        "table_words": table_words,
        "total_with_tables": total_words + table_words,
        "sentences": total_sents,
        "words_per_sentence": round(total_words / (total_sents or 1), 1),
        "section_words": sec_words,
        "sentences_over_35w": long_sents,
        "short_run_max": short_run_max,
        "em_dashes": em_dashes,
        "semicolons": semicolons,
        "bold_lead_bullets": bold_bullets,
        "dense_numeral_paragraphs": dense_num_paras,
        "citations_checked": len(cited),
        "bib_supplied": bib_keys is not None,
        "missing_bib_keys": missing_bib,
        "body_todos": body_todos,
        "handover_todos": handover_todos,
        "has_drafting_notes": has_notes,
        "has_sources_section": has_sources,
        "warnings": warnings,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Mechanical self-check for sci-draft outputs.")
    ap.add_argument("draft", help="Path to drafted Markdown file")
    ap.add_argument("--brief", action="store_true", help="Apply two-page brief budget and clarity checks")
    ap.add_argument("--bib", help="Optional .bib or CSL-YAML (.yaml/.yml) file to verify citation keys")
    ap.add_argument("--json", action="store_true", help="Emit JSON output")
    args = ap.parse_args()

    bib_keys = parse_bib_keys(Path(args.bib)) if args.bib else None
    res = analyse(Path(args.draft).read_text(encoding="utf-8"), is_brief=args.brief, bib_keys=bib_keys)

    if args.json:
        print(json.dumps(res, indent=2))
    else:
        tbl_str = f" (+{res['table_words']}w tables = {res['total_with_tables']}w)" if res["table_words"] else ""
        print(f"Draft ({res['mode']}): {res['total_words']}w prose{tbl_str} | {res['sentences']} sents ({res['words_per_sentence']} w/sent)")
        print("Sections:", ", ".join(f"{k}={v}w" for k, v in res["section_words"].items()))
        bib_str = f"cites={res['citations_checked']} (missing={len(res['missing_bib_keys'])})" if res["bib_supplied"] else f"cites={res['citations_checked']} (no --bib)"
        print(
            f"Mechanics: >35w={res['sentences_over_35w']} | short_run(<10w)={res['short_run_max']} "
            f"| dashes={res['em_dashes']} | semicolons={res['semicolons']} "
            f"| bold_bullets={res['bold_lead_bullets']} | {bib_str} | inline_notes={res['has_drafting_notes']}"
        )
        if res["dense_numeral_paragraphs"]:
            print(f"Dense numeral paragraphs (non-Methods, >=6 anchors): {len(res['dense_numeral_paragraphs'])}")
            for d in res["dense_numeral_paragraphs"][:6]:
                print(f"  - {d['section']} ¶{d['paragraph']}: {d['numerals']} anchors / {d['words']}w ({d['preview']}...)")
        if res["body_todos"]:
            print(f"Body TODO markers ({len(res['body_todos'])}): {res['body_todos'][:6]}")
        if res["handover_todos"]:
            print(f"Handover TODO markers ({len(res['handover_todos'])}): {res['handover_todos'][:6]}")
        for w in res["warnings"]:
            print(f"WARN: {w}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

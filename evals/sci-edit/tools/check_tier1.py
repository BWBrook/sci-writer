#!/usr/bin/env python3
"""Deterministic Tier 1 checks for sci-edit snippet evaluations.

Standard library only. Reports prose metrics, invariant diffs (added/removed
numerals, exclusivity words, bidirectional UK <-> US spelling drift), required
token preservation, and review-mode noise statistics.

Usage:
  python3 evals/sci-edit/tools/check_tier1.py --source snippets/01.md --candidate out.md --mode rescue
  python3 evals/sci-edit/tools/check_tier1.py --source snippets/06.md --candidate out.md --mode review
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

# Import the portable invariant differ bundled inside skill/sci-edit/scripts
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "skill/sci-edit/scripts"))
import diff_invariants as di  # noqa: E402

# Unconditional filler/AI-tell phrases (excludes technical terms like robust/landscape/quiet/-shaped)
WATCH_WORDS = (
    "delve", "crucial", "crucially", "genuinely", "notably", "importantly",
    "nuanced", "underscore", "underscores", "pivotal", "striking",
    "strikingly", "tapestry", "interplay", "multifaceted", "testament",
    "bolster", "showcase", "serves as", "stands as", "bear on",
    "also mattered", "also depended",
)
HEDGES = (
    "may", "might", "could", "possibly", "potentially", "perhaps", "suggest",
    "suggests", "suggesting", "appear", "appears", "seem", "seems", "likely",
    "plausibly", "arguably",
)

NEG_RE = re.compile(r"\b(not|no|never|neither|nor|cannot|without)\b|n't\b", re.I)
WORD_RE = re.compile(r"[A-Za-z][A-Za-z'’-]*")
ANTITHESIS_RE = re.compile(r"\bnot only\b|\brather than\b|\bnot [a-z]+,\s+but\b", re.I)
PARTICIPLE_TAIL_RE = re.compile(
    r",\s+(?:thereby\s+)?(?!during|including|according|following|using|regarding|concerning|excluding|notwithstanding)[a-z]{3,}ing\b"
)
ABBREV_PATS = (
    r"\b(?:e\.g\.|i\.e\.|w\.r\.t\.|i\.i\.d\.)",
    r"\bet al\.",
    r"\b(?:Fig|Figs|Tab|Eq|Eqs|Sec|cf|vs|etc|resp|approx|Dr|Prof)\.",
    r"(?<=\d)\.(?=\d)",
)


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


def clean_prose(text: str) -> str:
    text = re.sub(r"(?s)^---\n.*?\n---\n", "", text)
    text = re.sub(r"(?s)```.*?```", "", text)
    text = re.sub(r"(?s)\$\$.*?\$\$", " EQN ", text)
    text = re.sub(r"\$[^$\n]*\$", " MATH ", text)
    text = re.sub(r"\[([^\]@]*)\]\{\.[^}]*\}", r"\1", text)
    text = re.sub(r"\[@[^\]]*\]", "", text)
    text = re.sub(r"@[A-Za-z][A-Za-z0-9_.:-]*", "", text)
    text = re.sub(r"<[^>]+>", "", text)
    return text


def count_numerals(par: str) -> int:
    par = re.sub(r"(?m)^\s*\d+\.\s+", "", par)
    par = re.sub(
        r"\b(Fig(ure)?s?\.?|Table|Tab\.|Section|Supplementary [A-Za-z]+\.?|ESM)\s+S?\d[\w.*]*",
        "",
        par,
    )
    return len(
        re.findall(
            r"(?<![A-Za-z])[-−+]?\d[\d,]*(?:\.\d+)?(?:[–-]\d[\d,]*(?:\.\d+)?)?%?",
            par,
        )
    )


def prose_metrics(text: str) -> dict:
    cleaned = clean_prose(text)
    words = 0
    sents = 0
    numerals = 0
    negations = 0
    hedges = 0
    parens = 0
    em_dashes = text.count("—")
    semicolons = text.count(";")
    antitheses = len(ANTITHESIS_RE.findall(cleaned))
    long_sents = 0
    participle_tails = 0
    short_run_max = 0
    paras = 0
    watch_hits: set[str] = set()

    blocks = []
    for raw_block in re.split(r"\n\s*\n", cleaned):
        for sub in re.split(r"\n(?=\s*\d+\.\s+)", raw_block):
            blocks.append(sub)

    for block in blocks:
        block = block.strip()
        if not block or block.startswith(("#", "|", ">", "![", "<")):
            continue
        block = re.sub(r"^\d+\.\s+", "", block)
        bwords = WORD_RE.findall(block)
        if len(bwords) < 6:
            continue
        paras += 1
        words += len(bwords)
        low = [w.lower() for w in bwords]
        low_block = block.lower()
        bsents = split_sentences(block)
        sents += len(bsents)
        cur_short = 0
        for s in bsents:
            sw = len(WORD_RE.findall(s))
            if sw > 35:
                long_sents += 1
            if PARTICIPLE_TAIL_RE.search(s):
                participle_tails += 1
            cur_short = cur_short + 1 if sw < 15 else 0
            short_run_max = max(short_run_max, cur_short)
        numerals += count_numerals(block)
        negations += len(NEG_RE.findall(block))
        hedges += sum(low.count(h) for h in HEDGES)
        parens += block.count("(")
        for w in WATCH_WORDS:
            if " " in w or w.startswith("-"):
                if w in low_block:
                    watch_hits.add(w)
            elif w in low:
                watch_hits.add(w)

    w_denom = words or 1
    return {
        "paragraphs": paras,
        "words": words,
        "words_per_sentence": round(words / (sents or 1), 1),
        "numerals": numerals,
        "numerals_per_100w": round(100 * numerals / w_denom, 2),
        "negations_per_100w": round(100 * negations / w_denom, 2),
        "hedges_per_100w": round(100 * hedges / w_denom, 2),
        "parentheses": parens,
        "em_dashes": em_dashes,
        "semicolons": semicolons,
        "antitheses": antitheses,
        "participle_tails": participle_tails,
        "short_run_max": short_run_max,
        "sentences_over_35w": long_sents,
        "watch_words": sorted(watch_hits),
    }


def strip_footer(text: str) -> tuple[str, bool]:
    stripped = di.strip_footer(text)
    return stripped, stripped != text.strip()


def review_noise_stats(text: str) -> dict:
    # Accept both **[CRITICAL]** and **CRITICAL ...** formats
    counts = {
        s: len(re.findall(rf"(?:\*\*\[{s}\]\*\*|\[{s}\]|\*\*{s}\b)", text))
        for s in ("CRITICAL", "MAJOR", "MINOR")
    }
    minor_list = 0
    m = re.search(r"#+\s*Minor edits\s*\n(.*?)(\n#+\s|\Z)", text, re.S | re.I)
    if m:
        items = re.findall(r"^\s*[-*\d]+\.?\s+(.+)", m.group(1), re.M)
        minor_list = sum(
            1 for it in items if not re.match(r"^(none|no minor|leave the prose)", it.strip(), re.I)
        )
    return {
        "report_words": len(text.split()),
        "critical_findings": counts["CRITICAL"],
        "major_findings": counts["MAJOR"],
        "minor_findings": counts["MINOR"],
        "minor_list_items": minor_list,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Tier 1 deterministic check for sci-edit evals")
    ap.add_argument("--source", required=True)
    ap.add_argument("--candidate", required=True)
    ap.add_argument("--mode", choices=["rescue", "review"], required=True)
    ap.add_argument("--preserve", nargs="*", default=[])
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--strict", action="store_true", help="Exit 1 on missing tokens or spelling drift")
    args = ap.parse_args()

    src = Path(args.source).read_text(encoding="utf-8")
    cand_raw = Path(args.candidate).read_text(encoding="utf-8")
    cand, has_note = strip_footer(cand_raw) if args.mode == "rescue" else (cand_raw, False)

    missing_tokens = [tok for tok in args.preserve if tok not in cand]
    inv = di.compare(src, cand_raw) if args.mode == "rescue" else None
    drift = inv["spelling_drift"] if inv else di.spelling_drift(src, cand)

    result: dict = {
        "mode": args.mode,
        "missing_tokens": missing_tokens,
        "spelling_drift": drift,
    }
    if args.mode == "rescue":
        result["has_change_record"] = has_note
        result["invariants"] = {
            "numerals_added": inv["numerals"]["added"],
            "numerals_removed": inv["numerals"]["removed"],
            "citations_removed": inv["citations_and_xrefs"]["removed"],
            "bindings_removed": inv["claim_bindings"]["removed"],
            "added_exclusivity": inv["added_exclusivity"],
        }
        result["source_metrics"] = prose_metrics(src)
        result["candidate_metrics"] = prose_metrics(cand)
    else:
        result["review_stats"] = review_noise_stats(cand)

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"Mode: {args.mode}" + (" (footer stripped)" if has_note else ""))
        if missing_tokens:
            print(f"  MISSING TOKENS: {missing_tokens}")
        if drift:
            print(f"  SPELLING DRIFT: {drift}")
        if args.mode == "rescue":
            sm, cm = result["source_metrics"], result["candidate_metrics"]
            print(f"  Words:     {sm['words']} -> {cm['words']}")
            print(f"  Numerals:  {sm['numerals']} ({sm['numerals_per_100w']}/100w) -> {cm['numerals']} ({cm['numerals_per_100w']}/100w)")
            if result["invariants"]["numerals_added"]:
                print(f"  ADDED NUMS: {result['invariants']['numerals_added']}")
            if result["invariants"]["added_exclusivity"]:
                print(f"  ADDED EXCL: {result['invariants']['added_exclusivity']}")
            print(f"  W/sent:    {sm['words_per_sentence']} -> {cm['words_per_sentence']} (sents>35w: {sm['sentences_over_35w']} -> {cm['sentences_over_35w']})")
            print(f"  Em-dashes: {sm['em_dashes']} -> {cm['em_dashes']} | Semicolons: {sm['semicolons']} -> {cm['semicolons']}")
            print(f"  Watch:     {sm['watch_words']} -> {cm['watch_words']}")
        else:
            rs = result["review_stats"]
            print(f"  Report words: {rs['report_words']} | CRITICAL={rs['critical_findings']} MAJOR={rs['major_findings']} MINOR={rs['minor_findings']} (minor_list={rs['minor_list_items']})")

    if args.strict and (missing_tokens or drift):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

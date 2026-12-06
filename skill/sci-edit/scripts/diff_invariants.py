#!/usr/bin/env python3
"""Zero-dependency invariant diff checker for sci-edit.

Compares a source draft (<before>) against an edited draft (<after>) to catch
silent factual drift: added or removed numerals, dropped or added citations,
Quarto cross-references, display pointers, living-paper claim bindings, added
exclusivity words, and bidirectional UK <-> US spelling drift.

Standard library only.

Usage:
  python3 scripts/diff_invariants.py before.md after.md
  python3 scripts/diff_invariants.py before.md after.md --json
  python3 scripts/diff_invariants.py before.md after.md --strict
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

FOOTER_RE = re.compile(
    r"\n+(?:---\s*\n+)?(?:###\s*Change record|(?:[-*]\s+)?\*{0,2}(?:Author (?:notes?|checks?)|Notes?):\*{0,2})[\s\S]*$",
    re.I,
)

CITE_RE = re.compile(r"@[A-Za-z][A-Za-z0-9_.:-]*|\\cite[a-z]*\*?(?:\[[^\]]*\])*\{[^}]+\}")
BINDING_RE = re.compile(r"\[[^\]]+\]\{\.[A-Za-z0-9_-]+\}|\{\.[A-Za-z0-9_-]+\}")
DISPLAY_RE = re.compile(
    r"\b(?:Fig(?:ure)?s?\.?|Table|Tab\.|ESM|Appendix|Section|Supporting\s+information)\s*(?:S?\d+[A-Za-z0-9.\-]*|[A-Z]\d+)?",
    re.I,
)
NUM_RE = re.compile(r"(?<![A-Za-z0-9_.])[-−+]?\d[\d,]*(?:\.\d+)?%?")
EXCLUSIVITY_WORDS = ("only", "never", "solely", "exclusively")

UK_US_PAIRS = (
    ("analysed", "analyzed"),
    ("analyse", "analyze"),
    ("recognisable", "recognizable"),
    ("understorey", "understory"),
    ("behaviour", "behavior"),
    ("favour", "favor"),
    ("favourable", "favorable"),
    ("modelled", "modeled"),
    ("modelling", "modeling"),
    ("characterised", "characterized"),
    ("optimisation", "optimization"),
    ("normalisation", "normalization"),
    ("organise", "organize"),
    ("stabilise", "stabilize"),
    ("stabilises", "stabilizes"),
    ("destabilises", "destabilizes"),
    ("generalise", "generalize"),
    ("minimise", "minimize"),
    ("maximise", "maximize"),
    ("summarised", "summarized"),
    ("disc", "disk"),
)


def strip_footer(text: str) -> str:
    return FOOTER_RE.sub("", text).strip()


def norm_num(token: str) -> str:
    return token.replace("−", "-").replace(",", "")


def extract_numbers(text: str) -> Counter[str]:
    # Exclude Pandoc citations, bindings, and display IDs so "Fig. 2" or "C01" isn't treated as a data numeral
    scrubbed = CITE_RE.sub(" ", text)
    scrubbed = re.sub(r"\{\.[A-Za-z0-9_-]+\}", " ", scrubbed)
    scrubbed = re.sub(r"\b(?:Fig(?:ure)?s?\.?|Table|Tab\.|ESM|S)\s*S?\d+(?:\.\d+)*[A-Za-z]?\b", " ", scrubbed, flags=re.I)
    scrubbed = re.sub(r"\bC\d{2,}\b", " ", scrubbed)
    scrubbed = re.sub(r"(?m)^\s*\d+\.\s+", " ", scrubbed)
    return Counter(norm_num(m.group(0)) for m in NUM_RE.finditer(scrubbed))


def extract_refs(text: str) -> dict[str, Counter[str]]:
    cites = Counter(CITE_RE.findall(text))
    bindings = Counter(BINDING_RE.findall(text))
    displays = Counter(
        re.sub(r"\s+", " ", m.group(0).strip())
        for m in DISPLAY_RE.finditer(text)
        if re.search(r"\d|Supporting\s+information", m.group(0), re.I)
    )
    return {"citations_and_xrefs": cites, "claim_bindings": bindings, "display_pointers": displays}


def diff_counters(before: Counter[str], after: Counter[str]) -> dict[str, list[str]]:
    added = sorted((after - before).elements())
    removed = sorted((before - after).elements())
    return {"added": added, "removed": removed}


def spelling_drift(before: str, after: str) -> list[str]:
    b_low = before.lower()
    a_low = after.lower()
    drifts: list[str] = []
    for uk, us in UK_US_PAIRS:
        if re.search(rf"\b{uk}\b", b_low) and re.search(rf"\b{us}\b", a_low):
            drifts.append(f"{uk} -> {us}")
        if re.search(rf"\b{us}\b", b_low) and re.search(rf"\b{uk}\b", a_low):
            drifts.append(f"{us} -> {uk}")
    return drifts


def exclusivity_added(before: str, after: str) -> dict[str, int]:
    b_low = before.lower()
    a_low = after.lower()
    added: dict[str, int] = {}
    for w in EXCLUSIVITY_WORDS:
        bc = len(re.findall(rf"\b{w}\b", b_low))
        ac = len(re.findall(rf"\b{w}\b", a_low))
        if ac > bc:
            added[w] = ac - bc
    return added


def compare(before_raw: str, after_raw: str) -> dict:
    before = before_raw.strip()
    after = strip_footer(after_raw)
    b_nums = extract_numbers(before)
    a_nums = extract_numbers(after)
    b_refs = extract_refs(before)
    a_refs = extract_refs(after)

    return {
        "words_before": len(before.split()),
        "words_after": len(after.split()),
        "numerals": diff_counters(b_nums, a_nums),
        "citations_and_xrefs": diff_counters(b_refs["citations_and_xrefs"], a_refs["citations_and_xrefs"]),
        "claim_bindings": diff_counters(b_refs["claim_bindings"], a_refs["claim_bindings"]),
        "display_pointers": diff_counters(b_refs["display_pointers"], a_refs["display_pointers"]),
        "added_exclusivity": exclusivity_added(before, after),
        "spelling_drift": spelling_drift(before, after),
    }


def has_high_risk_flags(res: dict) -> bool:
    return bool(
        res["numerals"]["added"]
        or res["citations_and_xrefs"]["removed"]
        or res["claim_bindings"]["removed"]
        or res["display_pointers"]["removed"]
        or res["spelling_drift"]
    )


def main() -> int:
    ap = argparse.ArgumentParser(description="Diff scientific invariants between before and after drafts.")
    ap.add_argument("before", help="Path to source text")
    ap.add_argument("after", help="Path to edited text")
    ap.add_argument("--json", action="store_true", help="Emit JSON output")
    ap.add_argument("--strict", action="store_true", help="Exit 1 on added numerals, dropped citations/bindings/pointers, or spelling drift")
    args = ap.parse_args()

    res = compare(
        Path(args.before).read_text(encoding="utf-8"),
        Path(args.after).read_text(encoding="utf-8"),
    )

    if args.json:
        print(json.dumps(res, indent=2))
    else:
        delta = res["words_after"] - res["words_before"]
        print(f"Words: {res['words_before']} -> {res['words_after']} ({delta:+d})")
        for key, label in (
            ("numerals", "Numerals"),
            ("citations_and_xrefs", "Citations / Quarto xrefs"),
            ("claim_bindings", "Claim bindings {.Cxx}"),
            ("display_pointers", "Display pointers"),
        ):
            add = res[key]["added"]
            rem = res[key]["removed"]
            if add or rem:
                print(f"{label}:")
                if add:
                    print(f"  + added:   {', '.join(add)}")
                if rem:
                    print(f"  - removed: {', '.join(rem)}")
        if res["added_exclusivity"]:
            pairs = ", ".join(f"{k} (+{v})" for k, v in res["added_exclusivity"].items())
            print(f"Added exclusivity words: {pairs}")
        if res["spelling_drift"]:
            print(f"Spelling drift: {', '.join(res['spelling_drift'])}")
        if not any((
            res["numerals"]["added"],
            res["numerals"]["removed"],
            res["citations_and_xrefs"]["added"],
            res["citations_and_xrefs"]["removed"],
            res["claim_bindings"]["added"],
            res["claim_bindings"]["removed"],
            res["display_pointers"]["added"],
            res["display_pointers"]["removed"],
            res["added_exclusivity"],
            res["spelling_drift"],
        )):
            print("No invariant differences detected.")

    if args.strict and has_high_risk_flags(res):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Build a strictly blinded standalone HTML A/B scorer for de novo sci-draft outputs.

Standard library only. Reads ONLY pairs.json and blind/<id>-{A,B}.md;
never reads blind-key.json, so unblinded arm or model labels never enter the HTML.

Features:
- Clean Markdown rendering for headings, paragraphs, lists, and Markdown tables
- Side-by-side (2-column) or Stacked (full-width) toggle for long excerpts/tables
- Pair jump navigation in sticky header
- Separate + / - tag chips and optional note field inside BOTH Option A and Option B cards
- Free text selection (no card-click hijack) and live copyable verdicts summary

Usage:
  python3 evals/sci-draft/tools/build_draft_scorer_html.py \
    --pairs local/eval-runs/sci-draft/iter-01-terra-prisca/pairs.json \
    --blind-dir local/eval-runs/sci-draft/iter-01-terra-prisca/blind \
    --title "sci-draft · Iteration 1 (Terra Prisca) Blind A/B Scorer" \
    --summary-header "sci-draft Iteration 1 (Terra Prisca) verdicts:" \
    --out local/eval-runs/sci-draft/iter-01-terra-prisca/scorer.html
"""
from __future__ import annotations

import argparse
import html
import json
import re
from pathlib import Path

POS_TAGS = [
    "Clear argument",
    "Concrete & vivid",
    "Good selection",
    "Plain & direct",
    "Strong structure",
    "Reads human",
]

NEG_TAGS = [
    "Catalogue / inventory",
    "Number dump",
    "Caveat bloat",
    "Long sents / ;",
    "AI tic / hype",
    "Unclear / jargon",
]

WORD_RE = re.compile(r"[A-Za-z][A-Za-z'’-]*")


def inline_md(text: str) -> str:
    s = html.escape(text.strip())
    s = re.sub(r"`([^`]+)`", r'<code class="font-mono text-[12px] px-1 py-0.5 rounded bg-[var(--secondary)] text-[var(--code-foreground)]">\1</code>', s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", s)
    s = re.sub(r"\$([A-Za-z0-9_\\^.\-+=\s{}]+)\$", lambda m: f"<i>{m.group(1)}</i>", s)
    return s


def is_table_sep(line: str) -> bool:
    s = line.strip()
    if "|" not in s:
        return False
    cells = [c.strip() for c in s.strip("|").split("|")]
    return bool(cells) and all(re.fullmatch(r":?-{2,}:?", c) for c in cells)


def render_table(lines: list[str]) -> str:
    rows = []
    for ln in lines:
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        rows.append(cells)
    if len(rows) < 2:
        return f'<p class="text-[14px] leading-[1.65]">{inline_md(" ".join(lines))}</p>'
    header = rows[0]
    body = rows[2:] if is_table_sep(lines[1]) else rows[1:]
    th = "".join(
        f'<th class="text-left font-semibold px-2.5 py-1.5 border-b border-[var(--border)] text-[var(--foreground)]">{inline_md(c)}</th>'
        for c in header
    )
    trs = []
    for r in body:
        tds = "".join(
            f'<td class="align-top px-2.5 py-1.5 border-b border-[var(--card-border)] text-[var(--foreground)]">{inline_md(c)}</td>'
            for c in r
        )
        trs.append(f"<tr>{tds}</tr>")
    return (
        '<div class="overflow-x-auto my-2 rounded-lg border border-[var(--border)] bg-[var(--card)]">'
        f'<table class="w-full border-collapse text-xs"><thead><tr class="bg-[var(--secondary)]/60">{th}</tr></thead>'
        f'<tbody>{"".join(trs)}</tbody></table></div>'
    )


def markdown_to_html(raw: str) -> tuple[str, int, int]:
    """Render Markdown to clean semantic HTML; return (html_str, prose_words, table_count)."""
    lines = raw.strip().splitlines()
    out: list[str] = []
    prose_words = 0
    table_count = 0
    i = 0
    n = len(lines)

    while i < n:
        ln = lines[i].rstrip()
        if not ln.strip():
            i += 1
            continue

        # Headings
        hm = re.match(r"^(#{1,4})\s+(.+)$", ln)
        if hm:
            lvl = len(hm.group(1))
            txt = inline_md(hm.group(2))
            if lvl == 1:
                out.append(f'<h3 class="text-[16px] font-semibold text-[var(--foreground)] leading-snug pt-0.5">{txt}</h3>')
            elif lvl == 2:
                out.append(f'<h4 class="text-[14px] font-semibold text-[var(--foreground)] leading-snug pt-2">{txt}</h4>')
            else:
                out.append(f'<h5 class="text-[13px] font-semibold text-[var(--muted-foreground)] uppercase tracking-wide pt-2">{txt}</h5>')
            i += 1
            continue

        # Horizontal rule
        if re.fullmatch(r"\s*[-*_]{3,}\s*", ln):
            out.append('<hr class="border-[var(--card-border)] my-2" />')
            i += 1
            continue

        # Markdown table
        if "|" in ln and i + 1 < n and is_table_sep(lines[i + 1]):
            tbl = [ln, lines[i + 1]]
            i += 2
            while i < n and lines[i].strip() and "|" in lines[i]:
                tbl.append(lines[i].rstrip())
                i += 1
            table_count += 1
            out.append(render_table(tbl))
            continue

        # Blockquote
        if ln.lstrip().startswith(">"):
            qlines = []
            while i < n and lines[i].lstrip().startswith(">"):
                qlines.append(lines[i].lstrip().lstrip(">").strip())
                i += 1
            qtxt = " ".join(qlines)
            prose_words += len(WORD_RE.findall(qtxt))
            out.append(f'<blockquote class="border-l-2 border-[var(--primary)] pl-3 py-0.5 text-[13px] italic text-[var(--muted-foreground)]">{inline_md(qtxt)}</blockquote>')
            continue

        # Unordered or ordered list
        if re.match(r"^\s*(?:[-*]|\d+\.)\s+", ln):
            ordered = bool(re.match(r"^\s*\d+\.\s+", ln))
            items: list[str] = []
            pat = r"^\s*\d+\.\s+" if ordered else r"^\s*[-*]\s+"
            while i < n and re.match(pat, lines[i]):
                item_txt = re.sub(pat, "", lines[i]).strip()
                i += 1
                while i < n and lines[i].strip() and not re.match(r"^\s*(?:[-*]|\d+\.|#{1,4}\s|>)", lines[i]) and "|" not in lines[i]:
                    item_txt += " " + lines[i].strip()
                    i += 1
                prose_words += len(WORD_RE.findall(item_txt))
                items.append(f'<li class="text-[14px] leading-[1.6] text-[var(--foreground)]">{inline_md(item_txt)}</li>')
            tag = "ol" if ordered else "ul"
            cls = "list-decimal" if ordered else "list-disc"
            out.append(f'<{tag} class="{cls} pl-5 space-y-1.5">{"".join(items)}</{tag}>')
            continue

        # Normal paragraph
        plines = [ln.strip()]
        i += 1
        while i < n and lines[i].strip():
            nxt = lines[i]
            if re.match(r"^(?:#{1,4}\s|\s*(?:[-*]|\d+\.)\s|\s*>|\s*[-*_]{3,}\s*$)", nxt):
                break
            if "|" in nxt and i + 1 < n and is_table_sep(lines[i + 1]):
                break
            plines.append(nxt.strip())
            i += 1
        ptxt = " ".join(plines)
        prose_words += len(WORD_RE.findall(ptxt))
        out.append(f'<p class="text-[14px] leading-[1.65] text-[var(--foreground)]">{inline_md(ptxt)}</p>')

    return "\n".join(out), prose_words, table_count


def render_html(pairs: list[dict], title: str, summary_header: str) -> str:
    pairs_json = json.dumps(pairs, ensure_ascii=False, indent=2)
    pos_json = json.dumps(POS_TAGS, ensure_ascii=False)
    neg_json = json.dumps(NEG_TAGS, ensure_ascii=False)
    header_json = json.dumps(summary_header, ensure_ascii=False)
    safe_title = html.escape(title)

    jump_links = "".join(
        f'<a href="#pair-{html.escape(p["id"])}" class="text-xs px-2 py-1 rounded border border-[var(--border)] bg-[var(--card)] text-[var(--muted-foreground)] hover:text-[var(--foreground)] whitespace-nowrap">{html.escape(p["id"])}</a>'
        for p in pairs
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{safe_title}</title>
  <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
  <style>
    .chip {{ transition: background-color 120ms ease, border-color 120ms ease, color 120ms ease; }}
    .option-card {{ transition: border-color 120ms ease, box-shadow 120ms ease; }}
    body.layout-stacked .pair-grid {{ grid-template-columns: minmax(0, 1fr) !important; }}
  </style>
</head>
<body class="bg-[var(--background)] text-[var(--foreground)] antialiased m-0 p-0">
  <header class="sticky top-0 z-20 bg-[var(--background)]/95 backdrop-blur border-b border-[var(--border)] px-4 sm:px-6 py-3">
    <div class="max-w-7xl mx-auto flex flex-wrap items-center justify-between gap-3">
      <div class="min-w-0">
        <h1 class="text-base font-semibold tracking-tight text-[var(--foreground)]">{safe_title}</h1>
        <p class="text-xs text-[var(--muted-foreground)]">
          Blinded de novo drafting comparison (same evidence pack, same target section). Separate +/&minus; tags and notes live inside each option card.
        </p>
      </div>
      <div class="flex flex-wrap items-center gap-2">
        <div class="inline-flex items-center gap-1 overflow-x-auto">{jump_links}</div>
        <div class="inline-flex rounded-md border border-[var(--border)] bg-[var(--card)] p-0.5 text-xs" role="group" aria-label="Layout mode">
          <button type="button" data-layout="side" class="layout-btn px-2.5 py-1 rounded font-medium cursor-pointer bg-[var(--primary)] text-[var(--primary-foreground)]">
            Side-by-side
          </button>
          <button type="button" data-layout="stacked" class="layout-btn px-2.5 py-1 rounded font-medium cursor-pointer text-[var(--muted-foreground)] hover:text-[var(--foreground)]">
            Stacked
          </button>
        </div>
        <span id="progress-pill" class="text-xs font-mono px-2.5 py-1 rounded-full bg-[var(--card)] border border-[var(--border)] text-[var(--muted-foreground)]">
          0 / {len(pairs)} rated
        </span>
        <button id="copy-top" type="button" class="text-xs font-medium px-3 py-1.5 rounded-md bg-[var(--primary)] text-[var(--primary-foreground)] hover:opacity-90 cursor-pointer">
          Copy verdicts
        </button>
      </div>
    </div>
  </header>

  <main class="max-w-7xl mx-auto px-4 sm:px-6 py-5 space-y-6">
    <div id="pairs-root" class="space-y-6"></div>

    <section class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 sm:p-5 space-y-3">
      <div class="flex flex-wrap items-center justify-between gap-2">
        <div>
          <h2 class="text-sm font-semibold text-[var(--foreground)]">Ready to paste into chat</h2>
          <p class="text-xs text-[var(--muted-foreground)]">Updates live with separate A and B feedback. No unblinded keys exist in this page.</p>
        </div>
        <div class="flex items-center gap-2">
          <button id="reset-all" type="button" class="text-xs px-2.5 py-1.5 rounded-md bg-[var(--secondary)] text-[var(--secondary-foreground)] border border-[var(--border)] hover:opacity-90 cursor-pointer">
            Reset all
          </button>
          <button id="copy-bottom" type="button" class="text-xs font-medium px-3 py-1.5 rounded-md bg-[var(--primary)] text-[var(--primary-foreground)] hover:opacity-90 cursor-pointer">
            Copy verdicts
          </button>
        </div>
      </div>
      <textarea id="summary-out" readonly rows="14" class="w-full font-mono text-xs bg-[var(--content)] text-[var(--foreground)] border border-[var(--border)] rounded-lg p-3 leading-relaxed focus:outline-none"></textarea>
      <p id="copy-status" class="text-xs text-[var(--success)] min-h-[1rem]"></p>
    </section>
  </main>

  <script>
    const POS_TAGS = {pos_json};
    const NEG_TAGS = {neg_json};
    const SUMMARY_HEADER = {header_json};
    const PAIRS = {pairs_json};

    function emptySide() {{ return {{ pos: new Set(), neg: new Set(), note: "" }}; }}
    const state = {{}};
    PAIRS.forEach(p => {{ state[p.id] = {{ pick: "", A: emptySide(), B: emptySide() }}; }});

    function renderOptionColumn(p, side) {{
      const st = p.stats[side];
      const tblNote = st.tables > 0 ? ` · ${{st.tables}} tbl` : "";
      return `
        <div data-card="${{p.id}}:${{side}}" class="option-card min-w-0 flex flex-col justify-between rounded-lg p-4 bg-[var(--content)] border border-[var(--border)] space-y-3.5">
          <div class="space-y-3 min-w-0">
            <div class="flex items-center justify-between gap-2 pb-2 border-b border-[var(--card-border)]">
              <div class="flex items-center gap-2">
                <span class="text-xs font-semibold uppercase tracking-wide text-[var(--foreground)]">Option ${{side}}</span>
                <span class="text-xs font-mono text-[var(--muted-foreground)]">${{st.words}}w prose${{tblNote}}</span>
              </div>
              <button type="button" data-quick-pick="${{p.id}}:${{side}}" class="text-xs px-2.5 py-0.5 rounded border border-[var(--border)] bg-[var(--card)] text-[var(--muted-foreground)] hover:text-[var(--foreground)] cursor-pointer">
                Prefer ${{side}}
              </button>
            </div>
            <div class="space-y-2.5 min-w-0">${{p.html[side]}}</div>
          </div>

          <div class="pt-3 border-t border-[var(--card-border)] space-y-2">
            <div class="flex flex-wrap items-center gap-1">
              <span class="text-xs text-[var(--muted-foreground)] mr-0.5">+</span>
              ${{POS_TAGS.map(tag => `
                <button type="button" data-chip="${{p.id}}:${{side}}:pos:${{tag}}" class="chip text-xs px-2 py-0.5 rounded-full border border-[var(--border)] bg-[var(--card)] text-[var(--muted-foreground)] hover:text-[var(--foreground)] cursor-pointer">${{tag}}</button>
              `).join("")}}
            </div>
            <div class="flex flex-wrap items-center gap-1">
              <span class="text-xs text-[var(--muted-foreground)] mr-0.5">&minus;</span>
              ${{NEG_TAGS.map(tag => `
                <button type="button" data-chip="${{p.id}}:${{side}}:neg:${{tag}}" class="chip text-xs px-2 py-0.5 rounded-full border border-[var(--border)] bg-[var(--card)] text-[var(--muted-foreground)] hover:text-[var(--foreground)] cursor-pointer">${{tag}}</button>
              `).join("")}}
            </div>
            <input
              type="text"
              data-note="${{p.id}}:${{side}}"
              placeholder="Optional note on Option ${{side}}…"
              class="w-full text-xs px-2.5 py-1.5 rounded-md bg-[var(--card)] text-[var(--foreground)] placeholder:text-[var(--placeholder)] border border-[var(--border)] focus:outline-none focus:border-[var(--primary)]"
            />
          </div>
        </div>
      `;
    }}

    function buildUI() {{
      const root = document.getElementById("pairs-root");
      root.innerHTML = PAIRS.map(p => `
        <article id="pair-${{p.id}}" data-pair="${{p.id}}" class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 sm:p-5 space-y-4 scroll-mt-20">
          <div class="space-y-1.5 pb-2.5 border-b border-[var(--card-border)]">
            <div class="flex flex-wrap items-baseline justify-between gap-2">
              <div class="flex flex-wrap items-baseline gap-2">
                <span class="text-xs font-mono px-2 py-0.5 rounded bg-[var(--secondary)] text-[var(--secondary-foreground)]">Pair ${{p.num}} · ${{p.id}}</span>
                <h2 class="text-sm font-semibold text-[var(--foreground)]">${{p.title}}</h2>
                <span class="text-xs text-[var(--muted-foreground)]">${{p.audience}}</span>
              </div>
              <span class="text-xs font-mono text-[var(--muted-foreground)]">Target: ${{p.target}}</span>
            </div>
            ${{p.focus ? `<p class="text-xs text-[var(--muted-foreground)] leading-snug"><span class="font-medium text-[var(--foreground)]">Focus:</span> ${{p.focus}}</p>` : ""}}
          </div>

          <div class="pair-grid grid grid-cols-1 lg:grid-cols-2 gap-4">
            ${{renderOptionColumn(p, "A")}}
            ${{renderOptionColumn(p, "B")}}
          </div>

          <div class="flex flex-wrap items-center gap-2 pt-1" role="radiogroup" aria-label="Overall verdict for ${{p.id}}">
            <span class="text-xs text-[var(--muted-foreground)] mr-1">Verdict:</span>
            ${{[
              ["A", "Prefer A"],
              ["B", "Prefer B"],
              ["tie-good", "Tie (both good)"],
              ["both-weak", "Both weak"]
            ].map(([val, label]) => `
              <label class="inline-flex items-center gap-1.5 text-xs font-medium px-3 py-1.5 rounded-md border border-[var(--border)] bg-[var(--content)] cursor-pointer select-none" data-radio-label="${{p.id}}:${{val}}">
                <input type="radio" name="pick-${{p.id}}" value="${{val}}" class="accent-[var(--primary)] cursor-pointer" />
                <span>${{label}}</span>
              </label>
            `).join("")}}
          </div>
        </article>
      `).join("");

      bindEvents();
      refreshAll();
    }}

    function setPick(id, val) {{
      state[id].pick = val;
      const radio = document.querySelector(`input[name="pick-${{id}}"][value="${{val}}"]`);
      if (radio) radio.checked = true;
      refreshAll();
    }}

    function setLayout(mode) {{
      document.body.classList.toggle("layout-stacked", mode === "stacked");
      document.querySelectorAll(".layout-btn").forEach(btn => {{
        if (btn.dataset.layout === mode) {{
          btn.classList.add("bg-[var(--primary)]", "text-[var(--primary-foreground)]");
          btn.classList.remove("text-[var(--muted-foreground)]");
        }} else {{
          btn.classList.remove("bg-[var(--primary)]", "text-[var(--primary-foreground)]");
          btn.classList.add("text-[var(--muted-foreground)]");
        }}
      }});
    }}

    function bindEvents() {{
      document.querySelectorAll(".layout-btn").forEach(btn => {{
        btn.addEventListener("click", () => setLayout(btn.dataset.layout));
      }});
      document.querySelectorAll("[data-quick-pick]").forEach(btn => {{
        btn.addEventListener("click", () => {{
          const [id, side] = btn.dataset.quickPick.split(":");
          setPick(id, side);
        }});
      }});
      document.querySelectorAll('input[type="radio"]').forEach(el => {{
        el.addEventListener("change", () => {{
          const id = el.name.replace("pick-", "");
          state[id].pick = el.value;
          refreshAll();
        }});
      }});
      document.querySelectorAll("[data-chip]").forEach(btn => {{
        btn.addEventListener("click", () => {{
          const [id, side, kind, ...rest] = btn.dataset.chip.split(":");
          const tag = rest.join(":");
          const bucket = state[id][side][kind];
          if (bucket.has(tag)) bucket.delete(tag); else bucket.add(tag);
          refreshAll();
        }});
      }});
      document.querySelectorAll("[data-note]").forEach(inp => {{
        inp.addEventListener("input", () => {{
          const [id, side] = inp.dataset.note.split(":");
          state[id][side].note = inp.value;
          updateSummary();
        }});
      }});
      document.getElementById("reset-all").addEventListener("click", () => {{
        PAIRS.forEach(p => {{
          state[p.id] = {{ pick: "", A: emptySide(), B: emptySide() }};
          document.querySelectorAll(`input[name="pick-${{p.id}}"]`).forEach(r => r.checked = false);
          ["A", "B"].forEach(side => {{
            const inp = document.querySelector(`[data-note="${{p.id}}:${{side}}"]`);
            if (inp) inp.value = "";
          }});
        }});
        refreshAll();
      }});
      const doCopy = async () => {{
        const ta = document.getElementById("summary-out");
        const status = document.getElementById("copy-status");
        try {{
          await navigator.clipboard.writeText(ta.value);
          status.textContent = "Copied verdicts to clipboard — paste straight into chat.";
        }} catch {{
          ta.focus(); ta.select();
          try {{
            document.execCommand("copy");
            status.textContent = "Copied verdicts to clipboard — paste straight into chat.";
          }} catch {{
            status.textContent = "Selected text above — press Cmd+C to copy into chat.";
          }}
        }}
        setTimeout(() => {{ status.textContent = ""; }}, 4000);
      }};
      document.getElementById("copy-top").addEventListener("click", doCopy);
      document.getElementById("copy-bottom").addEventListener("click", doCopy);
    }}

    function refreshAll() {{
      let rated = 0;
      PAIRS.forEach(p => {{
        const s = state[p.id];
        if (s.pick) rated++;
        ["A", "B"].forEach(side => {{
          const card = document.querySelector(`[data-card="${{p.id}}:${{side}}"]`);
          const qbtn = document.querySelector(`[data-quick-pick="${{p.id}}:${{side}}"]`);
          if (card) {{
            if (s.pick === side) {{
              card.classList.add("border-[var(--primary)]", "ring-1", "ring-[var(--primary)]");
              card.classList.remove("border-[var(--border)]");
            }} else {{
              card.classList.remove("border-[var(--primary)]", "ring-1", "ring-[var(--primary)]");
              card.classList.add("border-[var(--border)]");
            }}
          }}
          if (qbtn) {{
            if (s.pick === side) {{
              qbtn.classList.add("bg-[var(--primary)]", "text-[var(--primary-foreground)]", "border-[var(--primary)]");
              qbtn.classList.remove("bg-[var(--card)]", "text-[var(--muted-foreground)]", "border-[var(--border)]");
            }} else {{
              qbtn.classList.remove("bg-[var(--primary)]", "text-[var(--primary-foreground)]", "border-[var(--primary)]");
              qbtn.classList.add("bg-[var(--card)]", "text-[var(--muted-foreground)]", "border-[var(--border)]");
            }}
          }}
          [["pos", POS_TAGS], ["neg", NEG_TAGS]].forEach(([kind, tags]) => {{
            tags.forEach(tag => {{
              const btn = document.querySelector(`[data-chip="${{p.id}}:${{side}}:${{kind}}:${{tag}}"]`);
              if (!btn) return;
              if (s[side][kind].has(tag)) {{
                btn.classList.add("bg-[var(--primary)]", "text-[var(--primary-foreground)]", "border-[var(--primary)]");
                btn.classList.remove("bg-[var(--card)]", "text-[var(--muted-foreground)]", "border-[var(--border)]");
              }} else {{
                btn.classList.remove("bg-[var(--primary)]", "text-[var(--primary-foreground)]", "border-[var(--primary)]");
                btn.classList.add("bg-[var(--card)]", "text-[var(--muted-foreground)]", "border-[var(--border)]");
              }}
            }});
          }});
        }});
        ["A", "B", "tie-good", "both-weak"].forEach(val => {{
          const lbl = document.querySelector(`[data-radio-label="${{p.id}}:${{val}}"]`);
          if (!lbl) return;
          if (s.pick === val) {{
            lbl.classList.add("border-[var(--primary)]", "bg-[var(--secondary)]", "text-[var(--foreground)]");
            lbl.classList.remove("border-[var(--border)]", "bg-[var(--content)]");
          }} else {{
            lbl.classList.remove("border-[var(--primary)]", "bg-[var(--secondary)]", "text-[var(--foreground)]");
            lbl.classList.add("border-[var(--border)]", "bg-[var(--content)]");
          }}
        }});
      }});
      document.getElementById("progress-pill").textContent = `${{rated}} / ${{PAIRS.length}} rated`;
      updateSummary();
    }}

    function formatSide(side, data) {{
      const parts = [];
      if (data.pos.size) parts.push(`worked=[${{Array.from(data.pos).join(", ")}}]`);
      if (data.neg.size) parts.push(`faults=[${{Array.from(data.neg).join(", ")}}]`);
      if (data.note.trim()) parts.push(`note="${{data.note.trim()}}"`);
      return parts.length ? `  ${{side}}: ${{parts.join(" | ")}}` : "";
    }}

    function updateSummary() {{
      const lines = [SUMMARY_HEADER];
      PAIRS.forEach(p => {{
        const s = state[p.id];
        const pick = s.pick || "(unrated)";
        lines.push(`- ${{p.id}} (${{p.title}}): ${{pick}}`);
        const aLine = formatSide("A", s.A);
        const bLine = formatSide("B", s.B);
        if (aLine) lines.push(aLine);
        if (bLine) lines.push(bLine);
      }});
      document.getElementById("summary-out").value = lines.join("\\n");
    }}

    buildUI();
  </script>
</body>
</html>
"""


def main() -> int:
    ap = argparse.ArgumentParser(description="Build a strictly blinded standalone HTML A/B scorer for sci-draft.")
    ap.add_argument("--pairs", required=True, help="Path to pairs.json (blinded metadata only)")
    ap.add_argument("--blind-dir", required=True, help="Directory containing <id>-A.md and <id>-B.md")
    ap.add_argument("--title", required=True, help="Page title")
    ap.add_argument("--summary-header", required=True, help="Header line for pasted verdicts")
    ap.add_argument("--out", required=True, help="Output HTML file path")
    args = ap.parse_args()

    meta = json.loads(Path(args.pairs).read_text(encoding="utf-8"))
    blind_dir = Path(args.blind_dir)
    pairs = []
    for idx, item in enumerate(meta["pairs"], start=1):
        pid = item["id"]
        a_raw = (blind_dir / f"{pid}-A.md").read_text(encoding="utf-8")
        b_raw = (blind_dir / f"{pid}-B.md").read_text(encoding="utf-8")
        a_html, a_w, a_t = markdown_to_html(a_raw)
        b_html, b_w, b_t = markdown_to_html(b_raw)
        pairs.append({
            "num": idx,
            "id": pid,
            "title": item["title"],
            "audience": item["audience"],
            "target": item["target"],
            "focus": item.get("focus", ""),
            "html": {"A": a_html, "B": b_html},
            "stats": {
                "A": {"words": a_w, "tables": a_t},
                "B": {"words": b_w, "tables": b_t},
            },
        })

    out_html = render_html(pairs, title=args.title, summary_header=args.summary_header)
    # Blindness assertion: forbid any arm/model leakage strings inside rendered HTML
    leak_re = re.compile(r"no-skill|noskill|blind-key|neon-with|neon-noskill|terra-with|terra-noskill|with-skill|Drafting notes", re.I)
    leaks = leak_re.findall(out_html)
    if leaks:
        raise SystemExit(f"BLINDING LEAK DETECTED: {leaks}")

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(out_html, encoding="utf-8")
    print(f"Wrote {out_path} ({len(out_html):,} bytes, {len(pairs)} blinded pairs, 0 leaks)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

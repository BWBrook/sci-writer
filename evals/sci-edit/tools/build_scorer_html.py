#!/usr/bin/env python3
"""Build a strictly blinded standalone HTML A/B scorer from an eval pack and blind dir.

Standard library only. Reads ONLY evals.json, source snippets, and blind/<id>-{A,B}.md;
never reads blind-key.json, so unblinded labels can never leak into the HTML.

Usage:
  python3 evals/sci-edit/tools/build_scorer_html.py \
    --evals evals/sci-edit/micro-iter3/evals.json \
    --eval-root evals/sci-edit \
    --blind-dir local/eval-runs/sci-edit/iter-03/blind \
    --title "sci-edit · Iteration 3 Blind A/B Scorer" \
    --summary-header "sci-edit Iteration 3 verdicts:" \
    --out local/eval-runs/sci-edit/iter-03/scorer.html
"""
from __future__ import annotations

import argparse
import html
import json
import re
from pathlib import Path

POS_TAGS = [
    "Cleaner flow",
    "Crisper sents",
    "Number balance",
    "Plain & direct",
    "Good opening/close",
    "Reads human",
]

NEG_TAGS = [
    "Too dense",
    "Long sents / ;",
    "Clipped / choppy",
    "AI tic / RLHF-sweet",
    "Wood for trees",
    "Lost nuance",
]


def md_inline_to_html(text: str) -> str:
    s = html.escape(text.strip())
    # Strip markdown heading prefix if present inside a snippet
    s = re.sub(r"^#{1,6}\s+", "", s)
    # Minimal readable math rendering for common tokens
    s = re.sub(r"\$([A-Za-z])\s*=\s*([0-9.\-]+)\$", r"<i>\1</i> = \2", s)
    s = re.sub(r"\$([A-Za-z])\$", r"<i>\1</i>", s)
    s = s.replace(r"$P_{\mathrm{osc}}^2/(2\pi^2 t_d)$", "<i>P</i><sub>osc</sub><sup>2</sup>/(2&pi;<sup>2</sup><i>t</i><sub><i>d</i></sub>)")
    s = s.replace(r"$P_{\mathrm{osc}}$", "<i>P</i><sub>osc</sub>")
    s = s.replace(r"$t_d$", "<i>t</i><sub><i>d</i></sub>")
    # Bold then italics
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", s)
    return s


def split_paragraphs(raw: str) -> list[str]:
    paras = []
    for block in re.split(r"\n\s*\n", raw.strip()):
        b = block.strip()
        if not b or re.fullmatch(r"#{1,6}\s+.*", b):
            continue
        # Handle numbered lists in source excerpts cleanly as individual lines
        if re.match(r"^\d+\.\s+", b):
            for item in re.split(r"\n(?=\d+\.\s+)", b):
                paras.append(md_inline_to_html(" ".join(item.split())))
        else:
            paras.append(md_inline_to_html(" ".join(b.split())))
    return paras


def render_html(pairs: list[dict], title: str, summary_header: str) -> str:
    pairs_json = json.dumps(pairs, ensure_ascii=False, indent=2)
    pos_json = json.dumps(POS_TAGS, ensure_ascii=False)
    neg_json = json.dumps(NEG_TAGS, ensure_ascii=False)
    header_json = json.dumps(summary_header, ensure_ascii=False)
    safe_title = html.escape(title)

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
    details > summary {{ list-style: none; }}
    details > summary::-webkit-details-marker {{ display: none; }}
  </style>
</head>
<body class="bg-[var(--background)] text-[var(--foreground)] antialiased m-0 p-0">
  <header class="sticky top-0 z-20 bg-[var(--background)]/95 backdrop-blur border-b border-[var(--border)] px-4 sm:px-6 py-3">
    <div class="max-w-6xl mx-auto flex flex-wrap items-center justify-between gap-3">
      <div>
        <h1 class="text-base font-semibold tracking-tight text-[var(--foreground)]">{safe_title}</h1>
        <p class="text-xs text-[var(--muted-foreground)]">
          Separate +/&minus; tags and notes live inside each option card. Highlight text freely; pick your overall verdict below each pair.
        </p>
      </div>
      <div class="flex items-center gap-2">
        <span id="progress-pill" class="text-xs font-mono px-2.5 py-1 rounded-full bg-[var(--card)] border border-[var(--border)] text-[var(--muted-foreground)]">
          0 / {len(pairs)} rated
        </span>
        <button id="copy-top" type="button" class="text-xs font-medium px-3 py-1.5 rounded-md bg-[var(--primary)] text-[var(--primary-foreground)] hover:opacity-90 cursor-pointer">
          Copy verdicts
        </button>
      </div>
    </div>
  </header>

  <main class="max-w-6xl mx-auto px-4 sm:px-6 py-5 space-y-5">
    <div id="pairs-root" class="space-y-5"></div>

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
      <textarea id="summary-out" readonly rows="11" class="w-full font-mono text-xs bg-[var(--content)] text-[var(--foreground)] border border-[var(--border)] rounded-lg p-3 leading-relaxed focus:outline-none"></textarea>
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

    function wordCount(arr) {{
      const text = arr.join(" ").replace(/<[^>]+>/g, " ");
      return text.trim().split(/\\s+/).filter(Boolean).length;
    }}

    function renderParagraphs(arr) {{
      return arr.map(t => `<p class="text-[14px] leading-[1.6] text-[var(--foreground)]">${{t}}</p>`).join("");
    }}

    function renderOptionColumn(p, side) {{
      return `
        <div data-card="${{p.id}}:${{side}}" class="option-card flex flex-col justify-between rounded-lg p-3.5 bg-[var(--content)] border border-[var(--border)] space-y-3">
          <div class="space-y-2.5">
            <div class="flex items-center justify-between gap-2 pb-1.5 border-b border-[var(--card-border)]">
              <div class="flex items-center gap-2">
                <span class="text-xs font-semibold uppercase tracking-wide text-[var(--foreground)]">Option ${{side}}</span>
                <span class="text-xs font-mono text-[var(--muted-foreground)]">${{wordCount(p[side])}}w</span>
              </div>
              <button type="button" data-quick-pick="${{p.id}}:${{side}}" class="text-xs px-2 py-0.5 rounded border border-[var(--border)] bg-[var(--card)] text-[var(--muted-foreground)] hover:text-[var(--foreground)] cursor-pointer">
                Prefer ${{side}}
              </button>
            </div>
            <div class="space-y-2.5">${{renderParagraphs(p[side])}}</div>
          </div>

          <div class="pt-2.5 border-t border-[var(--card-border)] space-y-2">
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
        <article data-pair="${{p.id}}" class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-4 sm:p-5 space-y-3.5">
          <div class="space-y-1.5 pb-2.5 border-b border-[var(--card-border)]">
            <div class="flex flex-wrap items-baseline justify-between gap-2">
              <div class="flex flex-wrap items-baseline gap-2">
                <span class="text-xs font-mono px-2 py-0.5 rounded bg-[var(--secondary)] text-[var(--secondary-foreground)]">Pair ${{p.num}} · ${{p.id}}</span>
                <h2 class="text-sm font-semibold text-[var(--foreground)]">${{p.title}}</h2>
                <span class="text-xs text-[var(--muted-foreground)]">${{p.audience}}</span>
              </div>
              <details class="text-xs">
                <summary class="cursor-pointer text-[var(--link)] hover:underline select-none">Peek at original (${{wordCount(p.source)}}w)</summary>
                <div class="mt-2 p-3 rounded-lg bg-[var(--content)] border border-[var(--border)] space-y-2 text-xs text-[var(--muted-foreground)] leading-relaxed">
                  ${{p.source.map(s => `<p>${{s}}</p>`).join("")}}
                </div>
              </details>
            </div>
            ${{p.context ? `<p class="text-xs text-[var(--muted-foreground)] leading-snug"><span class="font-medium text-[var(--foreground)]">Context:</span> ${{p.context}}</p>` : ""}}
          </div>

          <div class="grid grid-cols-1 md:grid-cols-2 gap-3.5">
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

    function bindEvents() {{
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
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--evals", required=True)
    ap.add_argument("--eval-root", required=True)
    ap.add_argument("--blind-dir", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--summary-header", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    evals = json.loads(Path(args.evals).read_text(encoding="utf-8"))["evals"]
    eval_root = Path(args.eval_root)
    blind_dir = Path(args.blind_dir)

    pairs = []
    for idx, ev in enumerate(evals, start=1):
        eid = ev["id"]
        title = ev["name"].replace("-", " ")
        src_text = (eval_root / ev["file"]).read_text(encoding="utf-8")
        a_text = (blind_dir / f"{eid}-A.md").read_text(encoding="utf-8")
        b_text = (blind_dir / f"{eid}-B.md").read_text(encoding="utf-8")
        pairs.append({
            "id": eid,
            "num": idx,
            "title": title,
            "audience": ev.get("audience", ""),
            "context": html.escape(ev.get("context", "")),
            "source": split_paragraphs(src_text),
            "A": split_paragraphs(a_text),
            "B": split_paragraphs(b_text),
        })

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(render_html(pairs, args.title, args.summary_header), encoding="utf-8")
    print(f"Wrote {out_path} ({len(pairs)} pairs)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

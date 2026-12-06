#!/usr/bin/env python3
"""Build a strictly blinded standalone HTML A/B scorer with word-level diffs.

Standard library only. Reads ONLY evals.json, source snippets, and blind/<id>-{A,B}.md;
never reads blind-key.json, so unblinded labels can never leak into the HTML.

Features:
- Compact Original block (open by default, collapsible) above Option A and Option B
- Word-level inline diffs against the Original (with tiny stop-word noise islands merged)
- Sticky global view switch: Diff (all) | Added only | Clean prose
- Separate + / - tag chips and optional note field inside BOTH Option A and Option B cards
- Free text selection (no card-click hijack) and live copyable verdicts summary

Usage:
  python3 evals/sci-edit/tools/build_scorer_html.py \
    --evals evals/sci-edit/micro-iter4/evals.json \
    --eval-root evals/sci-edit \
    --blind-dir local/eval-runs/sci-edit/iter-04/blind \
    --title "sci-edit · Iteration 4 Blind A/B Scorer" \
    --summary-header "sci-edit Iteration 4 verdicts:" \
    --out local/eval-runs/sci-edit/iter-04/scorer.html
"""
from __future__ import annotations

import argparse
import difflib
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

STOP_BRIDGE = {
    "a", "an", "the", "of", "in", "on", "to", "for", "at", "by", "as", "or",
    "and", "but", "is", "are", "was", "were", "be", "that", "this", "it",
    "with", "from", "its", "their", "our", "we", "not", "no", "if",
}

PARA_TOKEN = "\u2029"  # internal paragraph-break sentinel


def md_inline_to_html(text: str) -> str:
    s = html.escape(text.strip())
    s = re.sub(r"^#{1,6}\s+", "", s)
    # Readable math rendering for common tokens
    s = re.sub(r"\$([A-Za-z])\s*=\s*([0-9.\-]+)\$", r"<i>\1</i> = \2", s)
    s = re.sub(r"\$([A-Za-z])\$", r"<i>\1</i>", s)
    s = s.replace(
        r"$P_{\mathrm{osc}}^2/(2\pi^2 t_d)$",
        "<i>P</i><sub>osc</sub><sup>2</sup>/(2&pi;<sup>2</sup><i>t</i><sub><i>d</i></sub>)",
    )
    s = s.replace(r"$P_{\mathrm{osc}}$", "<i>P</i><sub>osc</sub>")
    s = s.replace(r"$t_d$", "<i>t</i><sub><i>d</i></sub>")
    # Bold then italics
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", s)
    return s


def extract_clean_blocks(raw: str) -> list[str]:
    """Split a snippet into paragraph/list-item strings, dropping bare headings."""
    blocks: list[str] = []
    for block in re.split(r"\n\s*\n", raw.strip()):
        b = block.strip()
        if not b or re.fullmatch(r"#{1,6}\s+.*", b):
            continue
        # Numbered list
        if re.match(r"^\d+\.\s+", b):
            for item in re.split(r"\n(?=\d+\.\s+)", b):
                blocks.append(" ".join(item.split()))
        # Bullet list
        elif re.match(r"^[-*]\s+", b):
            for item in re.split(r"\n(?=[-*]\s+)", b):
                blocks.append(" ".join(item.split()))
        else:
            blocks.append(" ".join(b.split()))
    return blocks


def split_paragraphs_html(raw: str) -> list[str]:
    return [md_inline_to_html(b) for b in extract_clean_blocks(raw)]


def tokenize_for_diff(raw: str) -> list[str]:
    """Tokenize cleaned blocks into whitespace-separated tokens plus PARA_TOKEN breaks."""
    blocks = extract_clean_blocks(raw)
    tokens: list[str] = []
    for i, block in enumerate(blocks):
        if i > 0:
            tokens.append(PARA_TOKEN)
        # Strip leading markdown list bullets and multi-word bold wrappers so diff spans never split unmatched **
        clean = re.sub(r"^(?:[-*]|\d+\.)\s+", "", block)
        clean = re.sub(r"\*\*([^*]+)\*\*", r"\1", clean)
        for tok in clean.split():
            tokens.append(tok)
    return tokens


def norm_key(tok: str) -> str:
    """Comparison key that ignores pure markdown wrappers (**bold**, *ital*) and case."""
    if tok == PARA_TOKEN:
        return PARA_TOKEN
    k = tok.replace("**", "").replace("*", "").replace("$", "")
    return k.lower()


def merge_noisy_opcodes(
    opcodes: list[tuple[str, int, int, int, int]],
    src_keys: list[str],
    dst_keys: list[str],
) -> list[tuple[str, int, int, int, int]]:
    """Merge tiny 1-2 stop-word/punctuation 'equal' islands wedged between edits."""
    if len(opcodes) < 3:
        return opcodes
    merged: list[tuple[str, int, int, int, int]] = []
    i = 0
    while i < len(opcodes):
        op = opcodes[i]
        if (
            op[0] == "equal"
            and merged
            and merged[-1][0] != "equal"
            and i + 1 < len(opcodes)
            and opcodes[i + 1][0] != "equal"
        ):
            eq_keys = src_keys[op[1]:op[2]]
            has_para = PARA_TOKEN in eq_keys
            stripped = [re.sub(r"^[^\w]+|[^\w]+$", "", k) for k in eq_keys]
            short_noise = (
                not has_para
                and len(eq_keys) <= 2
                and all((w == "" or w in STOP_BRIDGE or len(w) <= 2) for w in stripped)
            )
            if short_noise:
                prev = merged.pop()
                nxt = opcodes[i + 1]
                merged.append(("replace", prev[1], nxt[2], prev[3], nxt[4]))
                i += 2
                continue
        merged.append(op)
        i += 1

    # Second pass: coalesce adjacent non-equal blocks
    final: list[tuple[str, int, int, int, int]] = []
    for op in merged:
        if final and final[-1][0] != "equal" and op[0] != "equal":
            prev = final.pop()
            final.append(("replace", prev[1], op[2], prev[3], op[4]))
        else:
            final.append(op)
    return final


def join_tokens_html(tokens: list[str]) -> str:
    """Render a span of non-paragraph tokens cleanly as HTML."""
    text = " ".join(t for t in tokens if t != PARA_TOKEN)
    return md_inline_to_html(text) if text else ""


def build_diff_paragraphs(src_raw: str, dst_raw: str) -> tuple[list[str], dict]:
    """Return paragraph-preserving inline diff HTML and factual edit summary stats."""
    src_toks = tokenize_for_diff(src_raw)
    dst_toks = tokenize_for_diff(dst_raw)
    src_keys = [norm_key(t) for t in src_toks]
    dst_keys = [norm_key(t) for t in dst_toks]

    sm = difflib.SequenceMatcher(None, src_keys, dst_keys, autojunk=False)
    opcodes = merge_noisy_opcodes(sm.get_opcodes(), src_keys, dst_keys)

    paras: list[list[str]] = [[]]
    kept_words = 0
    added_words = 0
    deleted_words = 0

    def emit_dst_tokens(toks: list[str], tag: str | None) -> None:
        nonlocal kept_words, added_words
        buf: list[str] = []

        def flush() -> None:
            if not buf:
                return
            chunk = join_tokens_html(buf)
            if chunk:
                if tag == "ins":
                    paras[-1].append(f'<ins class="diff-ins">{chunk}</ins>')
                else:
                    paras[-1].append(chunk)
            buf.clear()

        for tok in toks:
            if tok == PARA_TOKEN:
                flush()
                if paras[-1]:
                    paras.append([])
            else:
                if tag == "ins":
                    added_words += 1
                else:
                    kept_words += 1
                buf.append(tok)
        flush()

    def emit_src_deleted(toks: list[str]) -> None:
        nonlocal deleted_words
        clean = [t for t in toks if t != PARA_TOKEN]
        if not clean:
            return
        deleted_words += len(clean)
        chunk = join_tokens_html(clean)
        if chunk:
            paras[-1].append(f'<del class="diff-del">{chunk}</del>')

    for tag, i1, i2, j1, j2 in opcodes:
        if tag == "equal":
            emit_dst_tokens(dst_toks[j1:j2], None)
        elif tag == "delete":
            emit_src_deleted(src_toks[i1:i2])
        elif tag == "insert":
            emit_dst_tokens(dst_toks[j1:j2], "ins")
        elif tag == "replace":
            emit_src_deleted(src_toks[i1:i2])
            emit_dst_tokens(dst_toks[j1:j2], "ins")

    rendered = [" ".join(p) for p in paras if p]
    src_wc = sum(1 for t in src_toks if t != PARA_TOKEN)
    dst_wc = sum(1 for t in dst_toks if t != PARA_TOKEN)
    stats = {
        "words": dst_wc,
        "delta": dst_wc - src_wc,
        "kept": kept_words,
        "added": added_words,
        "deleted": deleted_words,
    }
    return rendered, stats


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

    /* Semantic diff styling (works in light and dark themes automatically) */
    .diff-del {{
      background-color: color-mix(in srgb, var(--error) 14%, transparent);
      color: var(--muted-foreground);
      text-decoration: line-through;
      text-decoration-color: color-mix(in srgb, var(--error) 70%, transparent);
      border-radius: 3px;
      padding: 0 2px;
    }}
    .diff-ins {{
      background-color: color-mix(in srgb, var(--success) 16%, transparent);
      color: var(--foreground);
      text-decoration: none;
      border-radius: 3px;
      padding: 0 2px;
    }}

    /* View-mode classes toggled on body */
    body.mode-added .diff-del {{
      display: none;
    }}
    body.mode-clean .diff-del {{
      display: none;
    }}
    body.mode-clean .diff-ins {{
      background-color: transparent;
      padding: 0;
    }}
  </style>
</head>
<body class="bg-[var(--background)] text-[var(--foreground)] antialiased m-0 p-0 mode-diff">
  <header class="sticky top-0 z-20 bg-[var(--background)]/95 backdrop-blur border-b border-[var(--border)] px-4 sm:px-6 py-3">
    <div class="max-w-6xl mx-auto flex flex-wrap items-center justify-between gap-3">
      <div>
        <h1 class="text-base font-semibold tracking-tight text-[var(--foreground)]">{safe_title}</h1>
        <p class="text-xs text-[var(--muted-foreground)]">
          Inline diffs compare each blinded option against the original. Switch view modes anytime; +/&minus; tags and notes live inside each option card.
        </p>
      </div>
      <div class="flex flex-wrap items-center gap-2">
        <div class="inline-flex rounded-md border border-[var(--border)] bg-[var(--card)] p-0.5 text-xs" role="group" aria-label="Diff view mode">
          <button type="button" data-view-mode="mode-diff" class="view-btn px-2.5 py-1 rounded font-medium cursor-pointer bg-[var(--primary)] text-[var(--primary-foreground)]">
            Diff (all)
          </button>
          <button type="button" data-view-mode="mode-added" class="view-btn px-2.5 py-1 rounded font-medium cursor-pointer text-[var(--muted-foreground)] hover:text-[var(--foreground)]">
            Added only
          </button>
          <button type="button" data-view-mode="mode-clean" class="view-btn px-2.5 py-1 rounded font-medium cursor-pointer text-[var(--muted-foreground)] hover:text-[var(--foreground)]">
            Clean prose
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

  <main class="max-w-6xl mx-auto px-4 sm:px-6 py-5 space-y-5">
    <div class="flex flex-wrap items-center justify-between gap-2 text-xs text-[var(--muted-foreground)] px-1">
      <div class="flex flex-wrap items-center gap-3">
        <span>Legend:</span>
        <span><del class="diff-del">removed from original</del></span>
        <span><ins class="diff-ins">added or rewritten</ins></span>
        <span>unchanged text</span>
      </div>
      <button id="toggle-originals" type="button" class="text-xs text-[var(--link)] hover:underline cursor-pointer">
        Collapse all originals
      </button>
    </div>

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

    function fmtDelta(d) {{
      if (d === 0) return "±0w";
      return d > 0 ? `+${{d}}w` : `${{d}}w`;
    }}

    function renderParagraphs(arr) {{
      return arr.map(t => `<p class="text-[14px] leading-[1.65] text-[var(--foreground)]">${{t}}</p>`).join("");
    }}

    function renderOptionColumn(p, side) {{
      const st = p.stats[side];
      return `
        <div data-card="${{p.id}}:${{side}}" class="option-card flex flex-col justify-between rounded-lg p-3.5 bg-[var(--content)] border border-[var(--border)] space-y-3">
          <div class="space-y-2.5">
            <div class="flex items-center justify-between gap-2 pb-1.5 border-b border-[var(--card-border)]">
              <div class="flex items-center gap-2">
                <span class="text-xs font-semibold uppercase tracking-wide text-[var(--foreground)]">Option ${{side}}</span>
                <span class="text-xs font-mono text-[var(--muted-foreground)]">${{st.words}}w (${{fmtDelta(st.delta)}})</span>
              </div>
              <button type="button" data-quick-pick="${{p.id}}:${{side}}" class="text-xs px-2 py-0.5 rounded border border-[var(--border)] bg-[var(--card)] text-[var(--muted-foreground)] hover:text-[var(--foreground)] cursor-pointer">
                Prefer ${{side}}
              </button>
            </div>
            <div class="space-y-2.5">${{renderParagraphs(p.diff[side])}}</div>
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
          <div class="space-y-2 pb-2.5 border-b border-[var(--card-border)]">
            <div class="flex flex-wrap items-baseline justify-between gap-2">
              <div class="flex flex-wrap items-baseline gap-2">
                <span class="text-xs font-mono px-2 py-0.5 rounded bg-[var(--secondary)] text-[var(--secondary-foreground)]">Pair ${{p.num}} · ${{p.id}}</span>
                <h2 class="text-sm font-semibold text-[var(--foreground)]">${{p.title}}</h2>
                <span class="text-xs text-[var(--muted-foreground)]">${{p.audience}}</span>
              </div>
              <span class="text-xs font-mono text-[var(--muted-foreground)]">Original: ${{p.source_words}}w</span>
            </div>
            ${{p.context ? `<p class="text-xs text-[var(--muted-foreground)] leading-snug"><span class="font-medium text-[var(--foreground)]">Context:</span> ${{p.context}}</p>` : ""}}
            <details open class="orig-box text-xs">
              <summary class="cursor-pointer text-[var(--link)] hover:underline select-none font-medium">Original excerpt (${{p.source_words}}w) — click to toggle</summary>
              <div class="mt-2 p-3 rounded-lg bg-[var(--content)] border border-[var(--border)] space-y-1.5 text-xs text-[var(--muted-foreground)] leading-relaxed">
                ${{p.source.map(s => `<p>${{s}}</p>`).join("")}}
              </div>
            </details>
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

    function setViewMode(mode) {{
      document.body.classList.remove("mode-diff", "mode-added", "mode-clean");
      document.body.classList.add(mode);
      document.querySelectorAll(".view-btn").forEach(btn => {{
        if (btn.dataset.viewMode === mode) {{
          btn.classList.add("bg-[var(--primary)]", "text-[var(--primary-foreground)]");
          btn.classList.remove("text-[var(--muted-foreground)]");
        }} else {{
          btn.classList.remove("bg-[var(--primary)]", "text-[var(--primary-foreground)]");
          btn.classList.add("text-[var(--muted-foreground)]");
        }}
      }});
    }}

    function bindEvents() {{
      document.querySelectorAll(".view-btn").forEach(btn => {{
        btn.addEventListener("click", () => setViewMode(btn.dataset.viewMode));
      }});
      const toggleOrig = document.getElementById("toggle-originals");
      let origOpen = true;
      toggleOrig.addEventListener("click", () => {{
        origOpen = !origOpen;
        document.querySelectorAll(".orig-box").forEach(d => {{ d.open = origOpen; }});
        toggleOrig.textContent = origOpen ? "Collapse all originals" : "Expand all originals";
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

        diff_a, stats_a = build_diff_paragraphs(src_text, a_text)
        diff_b, stats_b = build_diff_paragraphs(src_text, b_text)
        src_words = sum(1 for t in tokenize_for_diff(src_text) if t != PARA_TOKEN)

        pairs.append({
            "id": eid,
            "num": idx,
            "title": title,
            "audience": ev.get("audience", ""),
            "context": html.escape(ev.get("context", "")),
            "source": split_paragraphs_html(src_text),
            "source_words": src_words,
            "diff": {"A": diff_a, "B": diff_b},
            "stats": {"A": stats_a, "B": stats_b},
        })

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(render_html(pairs, args.title, args.summary_header), encoding="utf-8")
    print(f"Wrote {out_path} ({len(pairs)} pairs)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

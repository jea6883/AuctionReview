"""Render the research documents in docs/ as one readable web page.

    python tools/render_docs.py [-o data/field-guide.html]

The two documents are long, heavily cross-referenced, and tagged throughout
with provenance emoji (✅ statute, 📄 official document, 📊 statistic,
🏷️ asking price, 💬 commentary, ❓ unverified). Reading them as raw Markdown
buries the one thing that matters most — how well any given claim is sourced.
This turns those tags into labelled chips, gives the whole thing a contents
rail, and sets the verbatim statute quotes apart from the summary around them.

Deliberately not a general Markdown engine. It handles exactly the subset
these documents use: h1-h3, tables, blockquotes, ordered and unordered lists
with one level of nesting, bold, italic, inline code, links, and rules. If a
document starts using something else, this will pass it through as plain text
rather than fail, so check the output after adding new markup.

Stdlib only, like the rest of the project.
"""
from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
DEFAULT_OUT = ROOT / "data" / "field-guide.html"

# The shared citation legend both documents use, strongest evidence first.
TAGS = {
    "\u2705": ("statute", "Verified verbatim against statute or ordinance text"),
    "\U0001F4C4": ("official", "Verified against an official government document or dataset"),
    "\U0001F4CA": ("statistic", "Published aggregate market statistic"),
    "\U0001F3F7\ufe0f": ("asking", "An asking price or portal estimate — NOT a sale price"),
    "\U0001F3F7": ("asking", "An asking price or portal estimate — NOT a sale price"),
    "\U0001F4AC": ("commentary", "Attorney or industry commentary only — not primary"),
    "\u2753": ("unverified", "Could not verify from a primary source"),
}

LEGEND = [
    ("statute", "verbatim statute or ordinance"),
    ("official", "government document or dataset"),
    ("statistic", "published aggregate statistic"),
    ("asking", "asking price, not a sale price"),
    ("commentary", "commentary, unconfirmed"),
    ("unverified", "no primary source found"),
]


# --------------------------------------------------------------------------
# inline
# --------------------------------------------------------------------------

def inline(text: str) -> str:
    out = html.escape(text, quote=False)
    # links first, so their URLs are not mangled by the emphasis passes
    out = re.sub(r"\[([^\]]+)\]\(([^)]+)\)",
                 lambda m: f'<a href="{html.escape(m.group(2), quote=True)}" '
                           f'target="_blank" rel="noopener">{m.group(1)}</a>', out)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    # bold wrapping a trailing italic ("**a *b***") — the three closing stars
    # would otherwise split wrong and leave a stray one behind
    out = re.sub(r"\*\*([^*]*)\*([^*]+)\*\*\*",
                 r"<strong>\1<em>\2</em></strong>", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"(?<![*\w])\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", out)
    for glyph, (name, title) in TAGS.items():
        out = out.replace(
            glyph, f'<span class="tag tag--{name}" title="{title}">{name}</span>')
    return out


def slug(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", text).lower())
    return s.strip("-")


# --------------------------------------------------------------------------
# block
# --------------------------------------------------------------------------

def render(lines: list[str], prefix: str = "") -> tuple[str, list[tuple[str, str]]]:
    body: list[str] = []
    toc: list[tuple[str, str]] = []
    i, n = 0, len(lines)
    open_section = False

    def close_section():
        nonlocal open_section
        if open_section:
            body.append("</section>")
            open_section = False

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # --- horizontal rule: sections carry their own separation ----------
        if stripped == "---":
            i += 1
            continue

        # --- headings ------------------------------------------------------
        m = re.match(r"^(#{1,3})\s+(.*)$", stripped)
        if m:
            level, text = len(m.group(1)), m.group(2)
            if level == 1:
                body.append(f"<h1>{inline(text)}</h1>")
            elif level == 2:
                close_section()
                num, _, rest = text.partition(". ")
                anchor = prefix + slug(text)
                toc.append((anchor, rest or text))
                eyebrow = (f'<span class="sec-num">{html.escape(num)}</span>'
                           if rest and num.strip().rstrip(".").isdigit() else "")
                body.append(f'<section id="{anchor}">')
                open_section = True
                body.append(f"<h2>{eyebrow}<span>{inline(rest or text)}</span></h2>")
            else:
                body.append(f'<h3 id="{prefix}{slug(text)}">{inline(text)}</h3>')
            i += 1
            continue

        # --- table ---------------------------------------------------------
        if stripped.startswith("|"):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            body.append(table_html(rows))
            continue

        # --- blockquote (statute text) --------------------------------------
        if stripped.startswith(">"):
            quote = []
            while i < n and lines[i].strip().startswith(">"):
                quote.append(lines[i].strip()[1:].strip())
                i += 1
            paras, buf = [], []
            for q in quote:
                if q:
                    buf.append(q)
                elif buf:
                    paras.append(" ".join(buf))
                    buf = []
            if buf:
                paras.append(" ".join(buf))
            inner = "".join(f"<p>{inline(p)}</p>" for p in paras)
            body.append(f"<blockquote>{inner}</blockquote>")
            continue

        # --- lists ----------------------------------------------------------
        if re.match(r"^[-*]\s+", stripped) or re.match(r"^\d+\.\s+", stripped):
            block, i = collect_list(lines, i)
            body.append(block)
            continue

        # --- paragraph -------------------------------------------------------
        para = []
        while i < n and lines[i].strip() and not lines[i].strip().startswith(
                ("|", ">", "#", "---")) and not re.match(
                r"^[-*]\s+|^\d+\.\s+", lines[i].strip()):
            para.append(lines[i].strip())
            i += 1
        text = " ".join(para)
        cls = ' class="callout"' if text.startswith("\u26a0") else ""
        body.append(f"<p{cls}>{inline(text)}</p>")

    close_section()
    return "\n".join(body), toc


def collect_list(lines: list[str], i: int) -> tuple[str, int]:
    """One list, allowing wrapped continuation lines and one nesting level."""
    ordered = bool(re.match(r"^\d+\.\s+", lines[i].strip()))
    items: list[list[str]] = []
    n = len(lines)
    while i < n:
        raw = lines[i]
        stripped = raw.strip()
        if not stripped:
            # a blank line ends the list unless the next line continues it
            if i + 1 < n and re.match(r"^(\s{2,})?([-*]|\d+\.)\s+", lines[i + 1]):
                i += 1
                continue
            break
        indent = len(raw) - len(raw.lstrip())
        m = re.match(r"^([-*]|\d+\.)\s+(.*)$", stripped)
        if m and indent < 2:
            items.append([m.group(2)])
        elif m and indent >= 2:
            items.append(["\u0000NEST\u0000" + m.group(2)])
        elif items:
            items[-1].append(stripped)
        else:
            break
        i += 1

    out, nested_open = [], False
    tag = "ol" if ordered else "ul"
    out.append(f"<{tag}>")
    for parts in items:
        text = " ".join(parts)
        if text.startswith("\u0000NEST\u0000"):
            if not nested_open:
                out.append("<ul class='nested'>")
                nested_open = True
            out.append(f"<li>{inline(text.replace(chr(0) + 'NEST' + chr(0), ''))}</li>")
        else:
            if nested_open:
                out.append("</ul>")
                nested_open = False
            out.append(f"<li>{inline(text)}</li>")
    if nested_open:
        out.append("</ul>")
    out.append(f"</{tag}>")
    return "\n".join(out), i


def table_html(rows: list[str]) -> str:
    def cells(row):
        return [c.strip() for c in row.strip().strip("|").split("|")]

    head = cells(rows[0])
    body_rows = [cells(r) for r in rows[2:]] if len(rows) > 2 else []
    th = "".join(f"<th>{inline(c)}</th>" for c in head)
    trs = []
    for r in body_rows:
        tds = "".join(f"<td>{inline(c)}</td>" for c in r)
        trs.append(f"<tr>{tds}</tr>")
    return ('<div class="table-wrap"><table><thead><tr>' + th
            + "</tr></thead><tbody>" + "".join(trs) + "</tbody></table></div>")


# --------------------------------------------------------------------------

CSS = """
:root {
  color-scheme: light dark;
  --ground:    #F2F4EF;
  --surface:   #FAFBF7;
  --surface-2: #E9EDE4;
  --ink:       #151A15;
  --ink-soft:  #5A6459;
  --rule:      #D2D8CB;
  --accent:    #2E5B41;
  --accent-dim:#4A7A5C;
  --ochre:     #8A5A12;
  --clay:      #8C3A2B;
  --serif: "Iowan Old Style", "Palatino Linotype", Palatino, "Book Antiqua",
           "Hoefler Text", Georgia, serif;
  --mono: ui-monospace, "SF Mono", "Cascadia Mono", "Roboto Mono", Consolas, monospace;
  --measure: 68ch;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --ground:    #0F120E;
    --surface:   #161A14;
    --surface-2: #1E241C;
    --ink:       #E5EAE0;
    --ink-soft:  #98A395;
    --rule:      #2C3329;
    --accent:    #7CB693;
    --accent-dim:#5C9070;
    --ochre:     #D6A249;
    --clay:      #D08672;
  }
}
:root[data-theme="dark"] {
  --ground:    #0F120E;
  --surface:   #161A14;
  --surface-2: #1E241C;
  --ink:       #E5EAE0;
  --ink-soft:  #98A395;
  --rule:      #2C3329;
  --accent:    #7CB693;
  --accent-dim:#5C9070;
  --ochre:     #D6A249;
  --clay:      #D08672;
}

* { box-sizing: border-box; }
body {
  margin: 0;
  background: var(--ground);
  color: var(--ink);
  font-family: var(--serif);
  font-size: 17px;
  line-height: 1.62;
  -webkit-font-smoothing: antialiased;
}

.wrap { display: grid; grid-template-columns: 15.5rem minmax(0, 1fr); gap: 3.5rem;
        max-width: 78rem; margin: 0 auto; padding: 0 2rem 6rem; }

/* ---- masthead ---- */
.masthead { grid-column: 1 / -1; padding: 4.5rem 0 2.25rem; border-bottom: 1px solid var(--rule); }
.eyebrow { font-family: var(--mono); font-size: .68rem; letter-spacing: .16em;
           text-transform: uppercase; color: var(--accent); margin: 0 0 1.1rem; }
h1 { font-size: clamp(2rem, 4.2vw, 3.1rem); line-height: 1.08; margin: 0 0 1.1rem;
     font-weight: 600; letter-spacing: -.015em; text-wrap: balance; max-width: 22ch; }
.standfirst { max-width: var(--measure); color: var(--ink-soft); font-size: 1.05rem; margin: 0; }

/* ---- rail ---- */
.rail { position: sticky; top: 0; align-self: start; max-height: 100vh; overflow-y: auto;
        padding: 2.5rem 0 3rem; font-family: var(--mono); font-size: .74rem; }
.rail h2 { font-family: var(--mono); font-size: .66rem; letter-spacing: .16em;
           text-transform: uppercase; color: var(--ink-soft); margin: 0 0 .9rem; font-weight: 500; }
.rail ol { list-style: none; margin: 0 0 2.5rem; padding: 0;
           display: flex; flex-direction: column; gap: .05rem; }
.rail a { display: flex; gap: .6rem; padding: .3rem .5rem .3rem 0; color: var(--ink-soft);
          text-decoration: none; border-radius: 3px; line-height: 1.35; }
.rail a:hover, .rail a:focus-visible { color: var(--accent); background: var(--surface-2); }
.rail .n { color: var(--accent-dim); font-variant-numeric: tabular-nums; min-width: 1.4ch; }
.rail h2 a { color: inherit; text-decoration: none; }
.rail h2 a:hover { color: var(--accent); }
.rail h2 + ol { margin-bottom: 1.9rem; }
.key-head { border-top: 1px solid var(--rule); padding-top: 1.4rem; }

.key { padding-top: 0;
       display: flex; flex-direction: column; gap: .6rem; }
.key div { display: flex; gap: .55rem; align-items: baseline; color: var(--ink-soft);
           font-size: .68rem; line-height: 1.3; }

/* ---- article ---- */
article { padding-top: 2.5rem; min-width: 0; }
article > section { padding-top: 2.75rem; margin-top: 2.75rem; border-top: 1px solid var(--rule); }

/* part divider — the two documents this page merges */
.part { padding: 3.25rem 0 0; margin-top: 4rem; border-top: 3px double var(--accent-dim);
        scroll-margin-top: 1rem; }
article > .part:first-child { margin-top: 0; padding-top: .5rem; border-top: 0; }
.part .eyebrow { color: var(--ochre); }
.part-title { display: block; font-size: clamp(1.7rem, 3vw, 2.3rem); font-weight: 600;
              letter-spacing: -.015em; margin: 0 0 1rem; }
.part + section { border-top: 0; margin-top: 1.5rem; padding-top: 1.5rem; }
article p, article ul, article ol { max-width: var(--measure); }
p { margin: 0 0 1.15rem; }

h2 { display: flex; gap: .9rem; align-items: baseline; font-size: 1.65rem; line-height: 1.2;
     font-weight: 600; letter-spacing: -.01em; margin: 0 0 1.4rem; text-wrap: balance; }
.sec-num { font-family: var(--mono); font-size: .82rem; color: var(--accent);
           font-variant-numeric: tabular-nums; padding-top: .35rem; }
h3 { font-size: 1.08rem; font-weight: 600; margin: 2.1rem 0 .75rem; color: var(--ink);
     text-wrap: balance; }

ul, ol { margin: 0 0 1.3rem; padding-left: 1.35rem; display: flex;
         flex-direction: column; gap: .5rem; }
ul.nested { margin: .5rem 0 .25rem; padding-left: 1.2rem; }
li { padding-left: .2rem; }
li::marker { color: var(--accent-dim); }

a { color: var(--accent); text-underline-offset: .18em;
    text-decoration-color: color-mix(in srgb, var(--accent) 35%, transparent); }
a:hover { text-decoration-color: var(--accent); }
strong { font-weight: 650; }
code { font-family: var(--mono); font-size: .84em; background: var(--surface-2);
       padding: .1em .35em; border-radius: 3px; word-break: break-word; }

/* ---- statute quotes ---- */
blockquote { margin: 1.5rem 0; padding: 1.1rem 1.4rem; max-width: var(--measure);
             background: var(--surface); border-left: 2px solid var(--accent);
             font-family: var(--mono); font-size: .8rem; line-height: 1.65; }
blockquote p { margin: 0 0 .8rem; }
blockquote p:last-child { margin: 0; }

/* ---- warnings ---- */
p.callout { max-width: var(--measure); background: color-mix(in srgb, var(--ochre) 9%, var(--surface));
            border-left: 2px solid var(--ochre); padding: .9rem 1.2rem; margin: 1.4rem 0; }

/* ---- provenance chips ---- */
.tag { font-family: var(--mono); font-size: .58rem; letter-spacing: .09em;
       text-transform: uppercase; padding: .18em .45em; border-radius: 3px;
       border: 1px solid; white-space: nowrap; vertical-align: .12em; font-weight: 500; }
.tag--statute    { color: var(--accent); border-color: color-mix(in srgb, var(--accent) 40%, transparent); }
.tag--official   { color: var(--accent-dim); border-color: color-mix(in srgb, var(--accent-dim) 35%, transparent); }
.tag--commentary { color: var(--ochre); border-color: color-mix(in srgb, var(--ochre) 40%, transparent); }
.tag--unverified { color: var(--clay); border-color: color-mix(in srgb, var(--clay) 40%, transparent); }

/* ---- tables ---- */
.table-wrap { overflow-x: auto; margin: 1.5rem 0 1.8rem; border: 1px solid var(--rule);
              border-radius: 4px; background: var(--surface); }
table { border-collapse: collapse; width: 100%; font-size: .82rem; font-family: var(--mono);
        font-variant-numeric: tabular-nums; }
th, td { text-align: left; padding: .6rem .85rem; border-bottom: 1px solid var(--rule);
         vertical-align: top; line-height: 1.45; }
thead th { background: var(--surface-2); font-size: .64rem; letter-spacing: .09em;
           text-transform: uppercase; color: var(--ink-soft); font-weight: 600;
           position: sticky; top: 0; white-space: nowrap; }
tbody tr:last-child td { border-bottom: 0; }
tbody tr:hover td { background: var(--surface-2); }

:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
@media (prefers-reduced-motion: reduce) { * { scroll-behavior: auto !important; } }
html { scroll-behavior: smooth; }

@media (max-width: 62rem) {
  .wrap { grid-template-columns: 1fr; gap: 0; padding: 0 1.25rem 4rem; }
  .rail { position: static; max-height: none; padding: 2rem 0 0;
          border-bottom: 1px solid var(--rule); }
  .rail ol { margin-bottom: 1.75rem; }
  article { padding-top: 1.5rem; }
  body { font-size: 16px; }
}
"""


PARTS = [
    {
        "file": "PROPERTY-TYPES.md",
        "prefix": "buy-",
        "roman": "I",
        "title": "What to buy",
        "blurb": "Every kind of property that comes up at a Dallas County tax "
                 "foreclosure sale — what it costs, how long it ties up your "
                 "money, which liens survive, and the statute that decides.",
    },
    {
        "file": "LAND-MARKET.md",
        "prefix": "sell-",
        "roman": "II",
        "title": "How to sell it",
        "blurb": "The exit. Who buys a vacant lot in Dallas County, in which "
                 "submarkets, for roughly how much, and how long it sits — "
                 "in a state that does not publish sale prices.",
    },
]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("-o", "--out", type=Path, default=DEFAULT_OUT,
                    help=f"output path (default: {DEFAULT_OUT.relative_to(ROOT)})")
    args = ap.parse_args()

    missing = [p["file"] for p in PARTS if not (DOCS / p["file"]).exists()]
    if missing:
        print(f"missing in {DOCS}: {', '.join(missing)}", file=sys.stderr)
        return 1

    sections, nav_groups, total = [], [], 0
    for part in PARTS:
        md = (DOCS / part["file"]).read_text(encoding="utf-8").splitlines()
        body, toc = render(md[1:], part["prefix"])   # the H1 becomes the part header
        total += len(toc)
        sections.append(f"""
  <header class="part" id="{part['prefix']}top">
    <p class="eyebrow">Part {part['roman']}</p>
    <h2 class="part-title">{part['title']}</h2>
    <p class="standfirst">{part['blurb']}</p>
  </header>
{body}""")
        links = "\n".join(
            f'<li><a href="#{a}"><span class="n">{i}</span>'
            f'<span>{html.escape(t)}</span></a></li>'
            for i, (a, t) in enumerate(toc))
        nav_groups.append(
            f'<h2><a href="#{part["prefix"]}top">Part {part["roman"]} &middot; '
            f'{part["title"]}</a></h2>\n<ol>{links}</ol>')

    key = "\n".join(
        f'<div><span class="tag tag--{name}">{name}</span><span>{desc}</span></div>'
        for name, desc in LEGEND)

    page = f"""<title>Dallas Tax Sale Field Guide</title>
<style>{CSS}</style>
<div class="wrap">
  <header class="masthead">
    <p class="eyebrow">Tex. Tax Code ch. 34 &middot; Dallas County &middot; screening research</p>
    <h1>Dallas tax sale field guide</h1>
    <p class="standfirst">Two halves of one question. <strong>Part I</strong> is
      what you can buy at a Dallas County tax foreclosure sale and what each
      type really costs. <strong>Part II</strong> is who buys it back from you,
      and when. Screening research for a cash bidder &mdash;
      <strong>not legal advice, not an appraisal</strong>. Every claim carries a
      chip showing how well it is sourced; the key is in the sidebar.</p>
  </header>
  <nav class="rail" aria-label="Contents">
    {nav_groups[0]}
    {nav_groups[1]}
    <h2 class="key-head">Citation key</h2>
    <div class="key">{key}</div>
  </nav>
  <article>
{"".join(sections)}
  </article>
</div>
"""
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(page, encoding="utf-8")
    print(f"wrote {args.out} — {len(page):,} bytes, "
          f"{total} sections across {len(PARTS)} parts")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# -*- coding: utf-8 -*-
"""Generate a self-contained, accessible (WCAG 2.1 AA) HTML edition.

Design goals
------------
* Single file, zero external requests (strict CSP), no web fonts.
* Semantic landmarks, logical heading order (h1 > h2 > h3, no skips).
* In-text citations are superscript links (role="doc-noteref") to endnotes;
  every endnote (role="doc-endnote") carries back-links to each reference.
* Endnote source links sit on the cited work's title (descriptive link text,
  WCAG 2.4.4) instead of printing the bare URL.

Exposes render_html() and PRINT_CSS so build_pdf.py renders the same markup.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as C
from inline import iter_segments, strip_trailing_url

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "document", "community-based-violence-interruption.html")


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def esc_attr(s):
    return esc(s).replace('"', "&quot;")


def render_endnote_text(note, idx):
    """Escape an endnote; if it ends in a URL, anchor it on the work's title."""
    before, url = strip_trailing_url(note)
    if url is None:
        return esc(before)
    anchor = C.ENDNOTE_LINKS[idx]
    pos = before.find(anchor)
    return (
        esc(before[:pos])
        + f'<a href="{esc_attr(url)}">{esc(anchor)}</a>'
        + esc(before[pos + len(anchor):])
    )


def render_paragraph(text, ref_registry):
    """Render one paragraph; record citation reference ids in ref_registry."""
    out = []
    for kind, val in iter_segments(text):
        if kind == "text":
            out.append(esc(val))
        elif kind == "bold":
            out.append(f"<strong>{esc(val)}</strong>")
        elif kind == "cite":
            links = []
            for n in val:
                occ = len(ref_registry.setdefault(n, [])) + 1
                ref_id = f"ref-{n}-{occ}"
                ref_registry[n].append(ref_id)
                links.append(
                    f'<a id="{ref_id}" href="#en-{n}" role="doc-noteref" '
                    f'aria-label="See endnote {n}">{n}</a>'
                )
            out.append('<sup class="cite">' + "".join(links) + "</sup>")
    return "<p>" + "".join(out) + "</p>"


def render_body(ref_registry):
    parts = []
    for sec in C.SECTIONS:
        tag = f"h{sec['level']}"
        parts.append(f'<section aria-labelledby="{sec["id"]}-h">')
        parts.append(f'<{tag} id="{sec["id"]}-h">{esc(sec["heading"])}</{tag}>')
        for p in sec["paras"]:
            parts.append(render_paragraph(p, ref_registry))
        parts.append("</section>")
    return "\n".join(parts)


def render_endnotes(ref_registry):
    items = []
    for i, note in enumerate(C.ENDNOTES, start=1):
        backlinks = ""
        refs = ref_registry.get(i, [])
        for j, ref_id in enumerate(refs, start=1):
            label = f"Back to reference {i}" + (f" ({j})" if len(refs) > 1 else "")
            sup = f"<sup>{j}</sup>" if len(refs) > 1 else ""
            backlinks += (
                f' <a class="backlink" href="#{ref_id}" '
                f'aria-label="{esc_attr(label)}">\u21a9{sup}</a>'
            )
        items.append(
            f'<li id="en-{i}" role="doc-endnote">'
            f'{render_endnote_text(note, i)}{backlinks}</li>'
        )
    return (
        '<section aria-labelledby="endnotes-h" role="doc-endnotes">\n'
        '<h2 id="endnotes-h">Endnotes</h2>\n'
        '<ol class="endnotes">\n' + "\n".join(items) + "\n</ol>\n</section>"
    )


def render_toc():
    rows = []
    for sec in C.SECTIONS:
        cls = "toc-sub" if sec["level"] == 3 else "toc-top"
        rows.append(
            f'<li class="{cls}"><a href="#{sec["id"]}-h">{esc(sec["heading"])}</a></li>'
        )
    rows.append('<li class="toc-top"><a href="#endnotes-h">Endnotes</a></li>')
    return (
        '<nav class="toc" aria-labelledby="toc-h">\n'
        '<h2 id="toc-h">Contents</h2>\n<ol>\n' + "\n".join(rows) + "\n</ol>\n</nav>"
    )


CSS = """
:root{
  --ink:#15161a; --muted:#41454d; --bg:#ffffff; --rule:#d7dae0;
  --accent:#16235e;            /* large headings on white (>= 7:1) */
  --link:#0e3aa3;              /* body links on white (>= 7:1) */
  --link-visited:#5a2a8c;
  --hero-bg:#0a0b12; --hero-title:#5f7bff; --hero-text:#f4f5f8;
  --note-bg:#f4f6fb; --note-rule:#16235e;
  --measure:38rem; --space:clamp(2.5rem,2rem+2.5vw,4.5rem);
}
*{box-sizing:border-box}
html{font-size:112.5%}
body{
  margin:0;background:var(--bg);color:var(--ink);
  font-family:Georgia,"Times New Roman",serif;line-height:1.65;
  -webkit-text-size-adjust:100%;
}
.skip{position:absolute;left:-9999px;top:0;background:var(--accent);color:#fff;
  padding:.6rem 1rem;z-index:10;border-radius:0 0 .4rem 0}
.skip:focus{left:0}
a{color:var(--link);text-underline-offset:.15em}
a:visited{color:var(--link-visited)}
a:focus-visible{outline:3px solid var(--link);outline-offset:2px;border-radius:2px}
.wrap{max-width:var(--measure);margin:0 auto;padding:0 1.25rem}

header.cover{background:var(--hero-bg);color:var(--hero-text);padding:var(--space) 0}
header.cover .wrap{max-width:46rem}
.eyebrow{font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
  letter-spacing:.14em;text-transform:uppercase;font-size:.8rem;font-weight:700;
  color:var(--hero-text)}
h1{font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
  color:var(--hero-title);font-weight:800;line-height:1.04;
  font-size:clamp(2.3rem,1.2rem+4.6vw,4.2rem);margin:.4rem 0 1.4rem;
  letter-spacing:-.01em}
.byline{font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
  font-weight:700;font-size:1.05rem;border-top:2px solid #2b2f44;padding-top:1.1rem}
.byline .meta{display:block;color:#c3c7d6;font-weight:600;margin-top:.2rem;font-size:.95rem}
.cover .series{margin-top:1.6rem;font-size:.92rem;color:#cfd3e2;
  border-top:1px solid #2b2f44;padding-top:1.1rem}
.cover .series a{color:#9fb2ff}
.cover .series a:visited{color:#c4a8ff}

main{padding:var(--space) 0}
.toc{margin:0 auto 3rem;max-width:var(--measure);padding:1.25rem 1.5rem;
  background:var(--note-bg);border:1px solid var(--rule);border-radius:.6rem}
.toc h2{font-size:.85rem;letter-spacing:.12em;text-transform:uppercase;
  margin:.2rem 0 .8rem;font-family:system-ui,sans-serif;color:var(--muted)}
.toc ol{list-style:none;margin:0;padding:0}
.toc li{margin:.2rem 0;font-family:system-ui,sans-serif;font-size:.95rem}
.toc .toc-sub{padding-left:1.25rem;font-size:.9rem}
.toc a{text-decoration:none}
.toc a:hover,.toc a:focus-visible{text-decoration:underline}

h2,h3{font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
  color:var(--accent);line-height:1.15;letter-spacing:-.005em}
h2{font-size:clamp(1.5rem,1.1rem+1.5vw,2.1rem);margin:2.8rem 0 1rem;
  padding-top:1.4rem;border-top:3px solid var(--accent)}
h3{font-size:1.18rem;margin:2rem 0 .7rem;color:var(--link)}
section:first-of-type h2{border-top:0;padding-top:0;margin-top:0}
p{margin:0 0 1.15rem;max-width:var(--measure)}
sup.cite{line-height:0}
sup.cite a{font-family:system-ui,sans-serif;font-weight:700;font-size:.62em;
  text-decoration:none;padding:0 .08em}
sup.cite a + a::before{content:",";color:var(--ink);font-weight:400}
sup.cite a:hover,sup.cite a:focus-visible{text-decoration:underline}

[role=doc-endnotes]{margin-top:3.5rem}
[role=doc-endnotes] h2{border-top:3px solid var(--accent)}
ol.endnotes{padding-left:2.2rem;font-size:.92rem;line-height:1.55;color:var(--muted)}
ol.endnotes li{margin:0 0 .75rem;padding-left:.2rem}
ol.endnotes li::marker{color:var(--ink);font-family:system-ui,sans-serif;font-weight:700}
ol.endnotes a{word-break:break-word}
.backlink{text-decoration:none;font-weight:700;white-space:nowrap}
.backlink:hover,.backlink:focus-visible{text-decoration:underline}

footer{border-top:1px solid var(--rule);margin-top:3.5rem;padding:2rem 0 3rem;
  font-family:system-ui,sans-serif;font-size:.85rem;color:var(--muted)}
.editorial{background:var(--note-bg);border-left:4px solid var(--note-rule);
  padding:1rem 1.25rem;border-radius:0 .4rem .4rem 0;margin:0 auto 2.5rem;
  max-width:var(--measure);font-family:system-ui,sans-serif;font-size:.9rem;
  line-height:1.55;color:var(--ink)}
.editorial strong{color:var(--accent)}

@media (prefers-reduced-motion:reduce){*{scroll-behavior:auto!important}}
@media (prefers-contrast:more){a{text-decoration:underline}}
"""

PRINT_CSS = """
@page{
  size:Letter;margin:22mm 20mm 20mm;
  @top-center{content:"Community-Based Violence Interruption & Public Safety";
    font-family:sans-serif;font-size:8pt;color:#555}
  @bottom-center{content:counter(page) " of " counter(pages);
    font-family:sans-serif;font-size:8pt;color:#555}
}
@page:first{ @top-center{content:none} }
html{font-size:11pt}
body{font-family:Georgia,serif;color:#15161a;line-height:1.5}
.skip,.toc{display:none!important}
a{color:#0e3aa3;text-decoration:underline}
header.cover{background:#0a0b12;color:#f4f5f8;padding:0 0 14mm;margin-bottom:8mm;
  break-after:avoid}
header.cover .wrap,main,.wrap{max-width:none;padding:0}
h1{color:#5f7bff;font-size:30pt;line-height:1.05}
.eyebrow,.byline{color:#f4f5f8}
.byline .meta{color:#c3c7d6}
.cover .series{color:#cfd3e2}
.cover .series a{color:#9fb2ff}
h2{color:#16235e;font-size:16pt;break-after:avoid;border-top:2px solid #16235e;
  padding-top:6pt;margin-top:18pt;
  bookmark-level:1;bookmark-label:content()}
h3{color:#0e3aa3;font-size:12.5pt;break-after:avoid;bookmark-level:2;bookmark-label:content()}
section:first-of-type h2{border-top:0}
p{orphans:2;widows:2}
[role=doc-endnotes] h2{break-before:auto}
ol.endnotes{font-size:9.5pt;color:#33373f}
ol.endnotes li{break-inside:avoid}
.editorial{background:#f4f6fb;border-left:3pt solid #16235e;color:#15161a}
"""


def render_html(for_print=False):
    ref_registry = {}
    body = render_body(ref_registry)            # populates ref_registry
    endnotes = render_endnotes(ref_registry)
    toc = render_toc()
    m = C.META
    series = (
        f'{esc(m["series_note_pre"])}'
        f'<a href="{esc_attr(m["series_link_href"])}">{esc(m["series_link_text"])}</a>.'
    )
    style = CSS + (PRINT_CSS if for_print else "")
    return f"""<!DOCTYPE html>
<html lang="{esc_attr(m['lang'])}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'">
<title>{esc(m['title'])} \u2014 {esc(m['author'])}</title>
<meta name="author" content="{esc_attr(m['author'])}">
<meta name="description" content="{esc_attr(m['description'])}">
<meta name="keywords" content="{esc_attr(m['keywords'])}">
<style>{style}</style>
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<header class="cover">
  <div class="wrap">
    <p class="eyebrow">{esc(m['publisher'])} \u00b7 Public Safety Series</p>
    <h1>{esc(m['title'])}</h1>
    <p class="byline">{esc(m['author'])}
      <span class="meta">{esc(m['affiliation'])} \u00b7 {esc(m['date'])}</span>
    </p>
    <p class="series">{series}</p>
  </div>
</header>
<main id="main">
  <div class="wrap">
    <aside class="editorial" aria-label="Editorial note">
      <strong>Editorial note.</strong> {esc(C.EDITORIAL_NOTE)}
    </aside>
    {toc}
    {body}
    {endnotes}
  </div>
</main>
<footer>
  <div class="wrap">
    <p>{esc(m['title'])} \u2014 {esc(m['author'])}, {esc(m['affiliation'])}.
    {esc(m['date'])}. Commissioned by {esc(m['publisher'])}.</p>
    <p>Accessible digital edition. Faithful transcription of the original PDF;
    text and citations unaltered.</p>
  </div>
</footer>
</body>
</html>
"""


def build():
    html = render_html(for_print=False)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    build()

# -*- coding: utf-8 -*-
"""Generate the Markdown deliverable from content.py.

Citations render as Pandoc/GitHub footnote references ([^n]); endnotes render
as footnote definitions so any compliant renderer produces linked, backlinked
notes. Where an endnote ends in a bare URL, that link is placed on the cited
work's title as a Markdown link rather than printed as a raw address.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as C
from inline import iter_segments, strip_trailing_url

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "document", "community-based-violence-interruption.md")


def md_inline(text):
    out = []
    for kind, val in iter_segments(text):
        if kind == "text":
            out.append(val)
        elif kind == "bold":
            out.append(f"**{val}**")
        elif kind == "cite":
            out.append("".join(f"[^{n}]" for n in val))
    return "".join(out)


def md_endnote(text, idx):
    """Place a terminal URL on the cited work's title as a Markdown link."""
    before, url = strip_trailing_url(text)
    if url is None:
        return before
    anchor = C.ENDNOTE_LINKS[idx]
    pos = before.find(anchor)
    return f"{before[:pos]}[{anchor}]({url}){before[pos + len(anchor):]}"


def build():
    L = []
    L.append(f"# {C.META['title']}")
    L.append("")
    L.append(f"**{C.META['author']}** \u2014 {C.META['affiliation']}  ")
    L.append(f"{C.META['date']} \u00b7 {C.META['publisher']}")
    L.append("")
    L.append(
        f"> {C.META['series_note_pre']}"
        f"[{C.META['series_link_text']}]({C.META['series_link_href']})."
    )
    L.append("")
    L.append(f"> **Editorial note.** {C.EDITORIAL_NOTE}")
    L.append("")

    for sec in C.SECTIONS:
        hashes = "#" * sec["level"]
        L.append(f"{hashes} {sec['heading']}")
        L.append("")
        for p in sec["paras"]:
            L.append(md_inline(p))
            L.append("")

    L.append("## Endnotes")
    L.append("")
    for i, note in enumerate(C.ENDNOTES, start=1):
        L.append(f"[^{i}]: {md_endnote(note, i)}")
        L.append("")

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(L).rstrip() + "\n")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    build()

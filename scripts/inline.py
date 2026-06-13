# -*- coding: utf-8 -*-
"""Shared inline parsing for paragraph strings and endnote text.

Paragraph tokens:
  {4,5}     -> citation group (list of ints)
  **text**  -> bold run

Endnote text: a terminal bare http(s) URL is split off so the generators can
anchor it on the cited work's title rather than printing the raw web address
(descriptive link text, WCAG 2.4.4 Link Purpose).
"""
import re

CITE_RE = re.compile(r"\{([\d,\s]+)\}")
BOLD_RE = re.compile(r"\*\*(.+?)\*\*")
# Match an http(s) URL; stop before trailing sentence punctuation.
URL_RE = re.compile(r"https?://[^\s]+")
_TRAILING = ".,;:)]}\u201d\u2019"
_CLOSERS = "\u201d\u2019\"')"


def split_url_trailing(url):
    """Return (clean_url, trailing_punct) so a period after a URL is not linked."""
    trail = ""
    while url and url[-1] in _TRAILING:
        trail = url[-1] + trail
        url = url[:-1]
    return url, trail


def strip_trailing_url(text):
    """Split a terminal bare http(s) URL off an endnote.

    Returns (visible_text, url). The URL and the connector that introduced it
    (", " / "; " / ". " / " ") are removed, and a sentence period is restored
    so the citation reads naturally without the raw address. Returns
    (text, None) when the endnote carries no http(s) URL.
    """
    m = URL_RE.search(text)
    if not m:
        return text, None
    url, _trail = split_url_trailing(m.group(0))
    before = text[:m.start()].rstrip()
    # Drop a dangling separator left where the URL was introduced.
    if before.endswith((",", ";")):
        before = before[:-1].rstrip()
    # Ensure the visible text ends in terminal punctuation (ignoring closers).
    core = before.rstrip(_CLOSERS)
    if not core.endswith((".", "?", "!")):
        before += "."
    return before, url


def iter_segments(text):
    """Yield ('text'|'cite'|'bold', value) preserving order.

    cite value is a list[int]; bold value is the inner raw string; text value
    is a raw string (may itself contain URLs, handled separately by callers).
    """
    pos = 0
    # Interleave citation and bold matches by scanning combined pattern.
    combined = re.compile(r"\{([\d,\s]+)\}|\*\*(.+?)\*\*")
    for m in combined.finditer(text):
        if m.start() > pos:
            yield ("text", text[pos:m.start()])
        if m.group(1) is not None:
            nums = [int(n) for n in m.group(1).replace(" ", "").split(",") if n]
            yield ("cite", nums)
        else:
            yield ("bold", m.group(2))
        pos = m.end()
    if pos < len(text):
        yield ("text", text[pos:])

# -*- coding: utf-8 -*-
"""Render the accessible HTML to a tagged PDF/UA-1 via WeasyPrint.

PDF accessibility tracks the HTML's structure, so fixes happen upstream in
build_html.py. This module only adds print CSS (page setup, running header,
page counter, and PDF bookmarks) and emits the PDF/UA-1 variant.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_html
from weasyprint import HTML

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "document", "community-based-violence-interruption.pdf")


def build():
    html = build_html.render_html(for_print=True)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    HTML(string=html, base_url=os.path.dirname(OUT)).write_pdf(
        OUT, pdf_variant="pdf/ua-1"
    )
    print(f"wrote {OUT}")


if __name__ == "__main__":
    build()

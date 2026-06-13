# Community-Based Violence Interruption & Public Safety — Accessible Edition

A faithful, accessible re-creation of the essay *Community-Based Violence
Interruption & Public Safety* by **Shani Buggs, Ph.D.** (University of
California, Davis), published by **Arnold Ventures** (Public Safety series,
July 2022).

The edition conforms to **WCAG 2.1 Level AA**; the PDF additionally targets
**PDF/UA-1** (ISO 14289-1). No source text, data, or endnotes were altered,
dropped, or invented — the only editorial addition is a clearly marked note
identifying this as the accessible edition.

## Read it

- **HTML** — `document/community-based-violence-interruption.html`
- **PDF (PDF/UA-1)** — `document/community-based-violence-interruption.pdf`
- **Markdown** — `document/community-based-violence-interruption.md`

A landing page (`index.html`) links to all three when served via GitHub Pages.

## How it's built

A single source of truth (`scripts/content.py`) generates all three
deliverables, so they cannot drift:

| File | Role |
|---|---|
| `scripts/content.py` | All text: `META`, `SECTIONS`, 97 `ENDNOTES`, `ENDNOTE_LINKS`, `EDITORIAL_NOTE` |
| `scripts/inline.py` | Shared inline parser (citations, bold, URL handling) |
| `scripts/build_md.py` | → Markdown (Pandoc/GitHub footnotes) |
| `scripts/build_html.py` | → self-contained HTML (strict CSP) |
| `scripts/build_pdf.py` | → PDF/UA-1 (WeasyPrint) |
| `scripts/verify_pdf.py` | pikepdf structural checks |

Build everything: `make export`. Verify the PDF: `make verify`.

## Accessibility

Endnote links are placed on the **title of each cited work** rather than
printed as bare web addresses (WCAG 2.4.4 Link Purpose), so references read
clearly with a screen reader or keyboard. The full conformance write-up is in
[`docs/ACCESSIBILITY.md`](docs/ACCESSIBILITY.md).

## Copyright

Originally published by Arnold Ventures. This accessible edition reproduces the
source faithfully for assistive-technology users; copyright in the underlying
text remains with the original authors and publisher.

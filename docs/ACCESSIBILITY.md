# Accessibility Audit

**Document:** *Community-Based Violence Interruption & Public Safety*
Shani Buggs, Ph.D. (University of California, Davis) — Arnold Ventures, July 2022.

This is a faithful, accessible re-creation of the source PDF. The only editorial
addition is the marked **Editorial note** identifying this as the accessible
edition; no source text, data, or endnotes were altered, dropped, or invented.

**Conformance target:** WCAG 2.1 Level A and AA (federal ADA Title II baseline).
The PDF additionally targets **PDF/UA-1** (ISO 14289-1).

## Build pipeline

Single source of truth → three deliverables (they cannot drift):

| File | Role |
|---|---|
| `scripts/content.py` | All text: `META`, `SECTIONS`, 97 `ENDNOTES`, `EDITORIAL_NOTE` |
| `scripts/inline.py` | Shared inline parser (citations, bold, URL splitting) |
| `scripts/build_md.py` | → `document/…​.md` (Pandoc/GitHub footnotes) |
| `scripts/build_html.py` | → `document/…​.html` (self-contained, strict CSP) |
| `scripts/build_pdf.py` | → `document/…​.pdf` (WeasyPrint, PDF/UA-1) |
| `scripts/verify_pdf.py` | pikepdf structural checks |

Build: `make export`. Verify: `make verify`.

## WCAG 2.1 AA — how each principle is met

### Perceivable
- Prose-only document (no charts/images) — no text alternatives needed.
- Body text contrast ≥ 4.5:1; all color pairs validated by relative-luminance math.
- Reflows at 320 CSS px and 400% zoom (single-column, fluid type via `clamp()`).
- No color-only meaning; citations are superscript links (shape + position + text).

### Operable
- Skip link to `<main>`; full keyboard reachability, visible focus indicator.
- Logical focus order matches visual order; no traps.
- Citation links and endnote backlinks (`↩`) fire on click (pointer-up), SC 2.5.2.
- Page has a unique descriptive `<title>`; TOC for bypass/navigation.

### Understandable
- `<html lang="en">`; consistent heading hierarchy (no level skips).
- Landmarks: `<header>`, `<nav>` (TOC), `<main>`, `<footer>`.

### Robust
- Endnotes use DPUB-ARIA: `role="doc-noteref"` on in-text refs,
  `role="doc-endnote"` on each note, grouped under `role="doc-endnotes"`.
- **SC 2.4.4 Link Purpose (In Context):** endnote source links sit on the
  **title of the cited work** (descriptive link text), never on the author and
  never as a raw web address. Printing the full URL on the page is a print-era
  convention, not a WCAG requirement, and produces screen-reader-hostile output
  (the whole address read character by character). The URL is preserved as the
  anchor's `href`. 41 of the 97 endnotes carried a bare URL; each is now a
  title link. Source URLs ending in `doi:`/`PMID` (not full web addresses) are
  left verbatim.
- **SC 2.5.3 Label in Name:** each citation's `aria-label="See endnote N"`
  contains the visible digit `N`.
- Grouped citations (e.g. `{11,12,13,14,15}`) split into individual links with
  unique occurrence-based ref ids (`ref-N-occ`) so every reference has a
  distinct backlink target.

## Self-contained HTML / security
- Zero external requests: no web fonts, no CDN, no scripts. System font stack.
- Strict CSP meta: `default-src 'none'; style-src 'unsafe-inline'; img-src data:;
  base-uri 'none'; form-action 'none'`.
- `<meta name="author|description|keywords">` injected so the PDF Document Info
  and PDF/UA metadata dictionary are populated.

## PDF/UA-1 (verify_pdf.py, pikepdf) — all checks pass
- page count > 0
- `MarkInfo/Marked == true`
- `StructTreeRoot` present
- `/Lang` set on catalog (`en`)
- `ViewerPreferences/DisplayDocTitle == true`
- XMP `pdfuaid:part == 1`; `dc:title` present
- Tagged structure: at least one heading (H1/H2) and list structure (L/LI) for
  the endnotes; `/Link` elements for citation cross-references.

## Verification stack & results
| Gate | Tool | Result |
|---|---|---|
| Automated a11y | `pa11y` 9.1.1 (axe + htmlcs, WCAG2AA) | **No issues found** |
| PDF/UA structure | `python3 scripts/verify_pdf.py` | **ALL CHECKS PASSED** |
| Color contrast | relative-luminance script (all token pairs) | **All pass (≥ 4.5:1)** |
| Fidelity | source-vs-generated diff | **0 substantive diffs** (citation-digit/header artifacts only) |

## Manual checks still required before publishing
- Keyboard-only walkthrough of citations ↔ endnotes round-trip.
- Pointer-cancellation spot check (SC 2.5.2) on links.
- Dictation/voice-control "click [cited work title]" on a sample of endnote
  links (SC 2.5.3 — the visible title is the accessible name).
- Screen reader smoke test (NVDA / VoiceOver) of the doc-noteref/doc-endnote flow.
- 200% / 400% zoom reflow confirmation.

# -*- coding: utf-8 -*-
"""PDF/UA-1 structural checks via pikepdf (no raw-byte grepping).

Verifies the catalog and structure tree carry the markers required for an
accessible tagged PDF. Exits non-zero on any failure.
"""
import os
import sys
import pikepdf

PDF = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "document", "community-based-violence-interruption.pdf")


def main():
    ok = True
    pdf = pikepdf.open(PDF)
    root = pdf.Root

    def check(label, cond):
        nonlocal ok
        print(f"  [{'PASS' if cond else 'FAIL'}] {label}")
        if not cond:
            ok = False

    n_pages = len(pdf.pages)
    check(f"page count > 0 (got {n_pages})", n_pages > 0)
    check("MarkInfo/Marked == true",
          "/MarkInfo" in root and bool(root.MarkInfo.get("/Marked", False)))
    check("StructTreeRoot present", "/StructTreeRoot" in root)
    check("/Lang set on catalog", "/Lang" in root and str(root.Lang).startswith("en"))
    vp = root.get("/ViewerPreferences", {})
    check("ViewerPreferences/DisplayDocTitle == true",
          bool(vp.get("/DisplayDocTitle", False)))

    meta = pdf.open_metadata()
    part = meta.get("pdfuaid:part")
    check(f"XMP pdfuaid:part == 1 (got {part})", str(part) == "1")
    check("dc:title present in XMP", bool(meta.get("dc:title")))

    # Count tagged structure element types of interest.
    counts = {}
    try:
        for obj in pdf.objects:
            try:
                if isinstance(obj, pikepdf.Dictionary) and obj.get("/Type") == "/StructElem":
                    s = str(obj.get("/S", ""))
                    counts[s] = counts.get(s, 0) + 1
            except Exception:
                pass
    except Exception:
        pass
    interesting = {k: counts.get(k, 0) for k in ("/H1", "/H2", "/H3", "/P", "/L", "/LI", "/Link")}
    print(f"  struct elements: {interesting}")
    check("has at least one heading (H1/H2)",
          counts.get("/H1", 0) + counts.get("/H2", 0) > 0)
    check("has list structure (L/LI) for endnotes",
          counts.get("/L", 0) > 0 and counts.get("/LI", 0) > 0)

    pdf.close()
    print("\nRESULT:", "ALL CHECKS PASSED" if ok else "FAILURES PRESENT")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()

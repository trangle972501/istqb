#!/usr/bin/env python3
"""Extract the English text of an ISTQB syllabus PDF for scripts/build_content.py.

Usage:
  pip install pypdf
  python3 scripts/extract_pdf.py ISTQB-CT-GenAI-Syllabus-v1.1.pdf content/source/ct-genai-v1.1-en.txt

The output keeps page markers (=====PAGE n=====); build_content.py removes headers,
footers and page numbers itself.
"""
import sys

from pypdf import PdfReader


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    src, dst = sys.argv[1], sys.argv[2]
    reader = PdfReader(src)
    parts = []
    for i, page in enumerate(reader.pages, start=1):
        parts.append(f"=====PAGE {i}=====\n" + (page.extract_text() or ""))
    with open(dst, "w", encoding="utf-8") as f:
        f.write("\n\n".join(parts))
    print(f"Extracted {len(reader.pages)} pages to {dst}")


if __name__ == "__main__":
    main()

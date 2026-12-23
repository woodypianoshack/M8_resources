#!/usr/bin/env python3
"""Convert the official M8 manual PDF to complete Markdown (local use only).

Source: reference/dirtywave-docs/*.pdf      (git-ignored)
Output: reference/markdown/m8-operation-manual.md  (git-ignored)

One "<!-- pdf page N (printed P) -->" marker per PDF page. Pages the converter
garbles, and figures it cannot read, are corrected from hand-made files in
reference/markdown/overrides/:
  NNN.md         replaces the whole text of PDF page NNN
  NNN.figure.md  is added at the end of PDF page NNN (what the figure shows)

Needs: pip install -r scripts/requirements.txt
Usage: python3 scripts/convert_docs.py
"""
import re
from pathlib import Path

import pymupdf4llm

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "reference" / "dirtywave-docs"
OUT = ROOT / "reference" / "markdown"
FRONT = 7  # unnumbered/roman pages before printed page 1

# Hyphens lost when the converter rejoins words split at a line end
WORDS = {"timebased": "time-based", "builtin": "built-in",
         "hardsync": "hard-sync", "bitdepth": "bit-depth"}


def clean(text: str) -> str:
    text = re.sub(r"</?u>", "", text)
    text = re.sub(r"<!-- (Start|End) of picture text -->(<br>)?", "", text)
    text = text.replace("<br>", "\n")
    text = re.sub(r"([a-z])- *\n+(?:- )?([a-z])", r"\1\2", text)  # word split over two lines
    text = re.sub(r"\b(set|com)- (?=tings|puter)", r"\1", text)
    for bad, good in WORDS.items():
        text = text.replace(bad, good)
    text = re.sub(r"[ \t]+$", "", text, flags=re.M)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def main():
    pdf = sorted(SRC.glob("*.pdf"))[-1]
    pages = pymupdf4llm.to_markdown(str(pdf), page_chunks=True, show_progress=False)
    out = [f"# Dirtywave M8 Operation Manual\n\nConverted from `{pdf.name}`. "
           "Local reference only: do not commit or publish."]
    for n, page in enumerate(pages, 1):
        printed = str(n - FRONT) if n > FRONT else "front matter"
        text = clean(page["text"])
        if n > FRONT:
            text = re.sub(rf"\n+{printed}$", "", text)
        override = OUT / "overrides" / f"{n:03}.md"
        figure = OUT / "overrides" / f"{n:03}.figure.md"
        if override.exists():
            text = override.read_text(encoding="utf-8").strip()
        if figure.exists():
            text += "\n\n" + figure.read_text(encoding="utf-8").strip()
        out.append(f"<!-- pdf page {n} (printed {printed}) -->\n\n{text}")
    target = OUT / "m8-operation-manual.md"
    target.write_text("\n\n".join(out) + "\n", encoding="utf-8")
    print(f"{pdf.name}: {len(pages)} pages -> {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

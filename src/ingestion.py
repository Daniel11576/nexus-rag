import sys
import pymupdf
import re
from pathlib import Path
def clean_text(text):
    # remove lines such as "12 | P a g e"
    text = re.sub(r"(?m)^\s*\d+\s*\|\s*P\s*a\s*g\s*e\s*$", "", text)
    return text.strip()

def extract_pages(pdf_path):
    pages = []
    with pymupdf.open(pdf_path) as doc:
        for number, page in enumerate(doc, start=1):
            text = clean_text(page.get_text())
            pages.append({"page": number, "text": text, "source": Path(pdf_path).name})
    return pages

if __name__ == "__main__":
    pages = extract_pages(sys.argv[1])
    print(f"Pages: {len(pages)}")
    for p in pages[:2]:
        print(f"\n--- Page {p['page']} ({len(p['text'])} characters) ---")
        print(p["text"][:300])
    print(pages[0]["source"])

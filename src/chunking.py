import sys
from ingestion import extract_pages

def split_text(text, size=500, overlap=100):
    pieces = []
    start = 0
    while start < len(text):
        end = start + size
        if end < len(text):
            space = text.rfind(" ", start, end)   # last space in the window
            if space > start + overlap:
                end = space
        pieces.append(text[start:end].strip())
        if end >= len(text):
            break
        start = end - overlap                     # step back to overlap
        space = text.find(" ", start, end)        # move to the next word
        if space != -1:
            start = space + 1
    return pieces

def chunk_pages(pages, size=500, overlap=100):
    chunks = []
    for p in pages:
        for piece in split_text(p["text"], size, overlap):
            chunks.append({"source": p["source"], "page": p["page"], "text": piece})
    return chunks

if __name__ == "__main__":
    chunks = chunk_pages(extract_pages(sys.argv[1]))
    print(f"Chunks: {len(chunks)}")
    for c in chunks[:3]:
        print(f"\n--- Page {c['page']}, {len(c['text'])} characters ---")
        print(c["text"])
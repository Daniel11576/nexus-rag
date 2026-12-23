import sys
import chromadb
from sentence_transformers import SentenceTransformer
from ingestion import extract_pages
from chunking import chunk_pages
from pathlib import Path

model = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.PersistentClient(path="data/chroma")
collection = client.get_or_create_collection(
    "nexus", configuration={"hnsw": {"space": "cosine"}})

def index_pdf(path):
    chunks = chunk_pages(extract_pages(path))
    if not chunks:
        raise ValueError("No text found. Is this a scanned PDF?")
    collection.delete(where={"source": Path(path).name})
    texts = [c["text"] for c in chunks]
    collection.upsert(
        ids=[f"{c['source']}-{i}" for i, c in enumerate(chunks)],
        documents=texts,
        embeddings=model.encode(texts).tolist(),
        metadatas=[{"source": c["source"], "page": c["page"]} for c in chunks])
    print(f"Stored: {collection.count()} chunks")

def search(question):
    r = collection.query(
        query_embeddings=[model.encode(question).tolist()], n_results=3)
    for text, meta, dist in zip(r["documents"][0], r["metadatas"][0], r["distances"][0]):
        print(f"\n--- {1 - dist:.3f} | {meta['source']}, page {meta['page']} ---\n{text}")

if __name__ == "__main__":
    if sys.argv[1] == "index":
        index_pdf(sys.argv[2])
    else:
        search(sys.argv[2])
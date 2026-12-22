import sys
from sentence_transformers import SentenceTransformer, util
from ingestion import extract_pages
from chunking import chunk_pages

model = SentenceTransformer("all-MiniLM-L6-v2")

chunks = chunk_pages(extract_pages(sys.argv[1]))
chunk_vectors = model.encode([c["text"] for c in chunks])

question = sys.argv[2]
q_vector = model.encode(question)

hits = util.semantic_search(q_vector, chunk_vectors, top_k=3)[0]
for hit in hits:
    c = chunks[hit["corpus_id"]]
    print(f"\n--- {hit['score']:.3f} | {c['source']}, page {c['page']} ---")
    print(c["text"])
import sys
from hybrid import hybrid_pages
import json
from vector_store import model, collection
from reranking import rerank_pages

K = 3

with open("evaluation/test_questions.json", encoding="utf-8") as f:
    tests = json.load(f)

hits = 0
total_rr = 0
for t in tests:
    r = collection.query(
        query_embeddings=[model.encode(t["question"]).tolist()], n_results=K)
    pages = [m["page"] for m in r["metadatas"][0]]
    if "hybrid" in sys.argv:
        pages = hybrid_pages(t["question"], K)
    expected = t.get("pages", [t.get("page")])
    if "rerank" in sys.argv:
        pages = rerank_pages(t["question"], K)
    rank = next((i for i, p in enumerate(pages, 1) if p in expected), 0)
    if rank:
        hits += 1
        total_rr += 1 / rank
    print(f"rank {rank} | expected {expected}, got {pages} | {t['question']}")
print(f"\nHit rate@{K}: {hits / len(tests):.2f}")
print(f"MRR@{K}: {total_rr / len(tests):.2f}")
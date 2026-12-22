import json
from vector_store import model, collection

K = 3

with open("evaluation/test_questions.json", encoding="utf-8") as f:
    tests = json.load(f)

hits = 0
total_rr = 0
for t in tests:
    r = collection.query(
        query_embeddings=[model.encode(t["question"]).tolist()], n_results=K)
    pages = [m["page"] for m in r["metadatas"][0]]
    rank = pages.index(t["page"]) + 1 if t["page"] in pages else 0
    if rank:
        hits += 1
        total_rr += 1 / rank
    print(f"rank {rank} | expected {t['page']}, got {pages} | {t['question']}")

print(f"\nHit rate@{K}: {hits / len(tests):.2f}")
print(f"MRR@{K}: {total_rr / len(tests):.2f}")
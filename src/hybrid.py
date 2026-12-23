import re
from rank_bm25 import BM25Okapi
from vector_store import model, collection

def tokenize(text):
    return re.findall(r"\w+", text.lower())

meta, texts = {}, {}

def load():
    global ids, bm25
    data = collection.get(include=["documents", "metadatas"])
    ids = data["ids"]
    meta.clear()
    meta.update(zip(ids, data["metadatas"]))
    texts.clear()
    texts.update(zip(ids, data["documents"]))
    bm25 = BM25Okapi([tokenize(d) for d in data["documents"]]) if ids else None

load()

def hybrid_ids(question, k=3):
    if not ids:
        return []
    by_vector = collection.query(
        query_embeddings=[model.encode(question).tolist()], n_results=20)["ids"][0]
    scores = bm25.get_scores(tokenize(question))
    order = sorted(range(len(ids)), key=lambda i: scores[i], reverse=True)[:20]
    by_words = [ids[i] for i in order]

    fused = {}
    for ranking in (by_vector, by_words):
        for rank, chunk_id in enumerate(ranking, 1):
            fused[chunk_id] = fused.get(chunk_id, 0) + 1 / (60 + rank)
    return sorted(fused, key=fused.get, reverse=True)[:k]

def hybrid_pages(question, k=3):
    return [meta[c]["page"] for c in hybrid_ids(question, k)]
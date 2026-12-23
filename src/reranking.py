from sentence_transformers import CrossEncoder
from hybrid import hybrid_ids, texts, meta

reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

def rerank_pages(question, k=3):
    candidates = hybrid_ids(question, 20)
    scores = reranker.predict([(question, texts[c]) for c in candidates])
    ranked = sorted(zip(scores, candidates), reverse=True)
    return [meta[c]["page"] for _, c in ranked[:k]]
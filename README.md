# NEXUS: Intelligent Knowledge Retrieval Assistant

A retrieval system for asking questions of my own PDF notes, built from the ground up to understand each part of RAG (Retrieval-Augmented Generation).

## What works today
- **PDF ingestion:** page-by-page text extraction, footer cleaning, file and page tracking
- **Chunking:** 500-character chunks with 100 overlap, cut at word boundaries
- **Semantic search:** `all-MiniLM-L6-v2` embeddings and cosine similarity, returning the top 3 passages with their sources
- **Vector storage:** embeddings persisted in ChromaDB, so searches don't re-read the PDF

Tested on a 44-page Android lab manual (107 chunks).
- **Web app:** upload a PDF, ask questions and inspect the retrieved passages

## Results so far
| Question | Top similarity |
|---|---|
| How do I launch an emulator? (in the notes) | 0.736 |
| How do I cook ugali? (not in the notes) | 0.099 |

Search returns results even when nothing is relevant. Two queries are too few to set a cut-off.

## Run it (Windows, Python 3.12)
```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python src\search.py "path\to\file.pdf" "your question"
```

## What I learned
- With no overlap, ideas get split between chunks; with too much, results repeat.
- My machine only had Python 3.15, so I set up 3.12 alongside it in a virtual environment.
- Semantic search can match meaning even when the wording differs.

## Roadmap
answer generation → Streamlit app

## Retrieval evaluation
Tested on 17 hand-labelled questions.

| Method | Hit rate@3 | MRR@3 |
|---|---|---|
| Vector only | 0.94 | 0.84 |
| Hybrid (BM25 + vector) | 0.94 | 0.88 |
| Hybrid + reranking | 1.00 | 0.93 |

Reranking recovered the question hybrid search lost, but moved one other from rank 1 to 3.
These 17 questions also guided my choice of method, so scores on new questions may be lower.

![NEXUS answering a question](screenshots/app.png)
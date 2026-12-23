# NEXUS: Intelligent Knowledge Retrieval Assistant

Upload PDFs, ask questions, and get answers with page references and the passages used. Built step by step to learn how RAG (Retrieval-Augmented Generation) works.

![NEXUS answering a question](screenshots/app.png)

## How it works
PDF → text extraction → overlapping chunks → embeddings in ChromaDB → hybrid search (BM25 + vectors) → cross-encoder reranking → Gemini answer

## Retrieval results
17 hand-labelled questions on one 44-page Android lab manual, with only that file indexed.

| Method | Hit rate@3 | MRR@3 |
|---|---|---|
| Vector only | 0.94 | 0.84 |
| Hybrid | 0.94 | 0.88 |
| Hybrid + reranking | 1.00 | 0.93 |

Two labels were corrected after the first run. These questions also guided my choice of method, so scores on new questions may be lower. The lab manual is not included in the repo.

## Run it (Windows, Python 3.12)
```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
Create a `.env` file containing `GEMINI_API_KEY=your-key`, then:
```powershell
streamlit run app.py
```
Upload a PDF in the sidebar and ask a question. The first run downloads the models.

## Known limitations
- On a question paper, NEXUS could not total one question's marks: part of it was missing from the retrieved chunks.
- Scanned PDFs are not supported.
- All uploaded files are searched together.
- The free Gemini tier has daily limits, and Google may use the text sent to improve its products.

## What I learned
- Chunk overlap is a trade-off between split ideas and repeated results.
- Retrieval and generation fail differently, so I inspect the retrieved passages first.
- APIs fail, so the app retries and falls back to another model.
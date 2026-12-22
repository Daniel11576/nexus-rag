# NEXUS: Intelligent Knowledge Retrieval Assistant

A RAG system built step by step to answer questions from my own documents.

## Status (in progress)
- [x] PDF text extraction with page and file tracking
- [x] Chunking with overlap, cut at word boundaries
- [x] Semantic search (in memory)
- [ ] Vector database (ChromaDB)
- [ ] Retrieval evaluation, hybrid search, reranking
- [ ] Answer generation and Streamlit app

## Run it (Windows, Python 3.12)
```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python src\search.py "path\to\file.pdf" "your question"
```

## What I learned
- (your own words: overlap trade-off, the Python version problem)

## Experiment 1: relevant vs. unrelated questions
Top similarity was 0.736 for an emulator question and 0.099 for a cooking question.
Search returns results even when nothing is relevant. Two queries are too few to set a cut-off.
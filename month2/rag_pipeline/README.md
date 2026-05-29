# Month 2 — RAG Pipeline with Claude + ChromaDB

A fully working Retrieval Augmented Generation system with a web UI.
Upload any text document, ask questions, and get answers grounded in your data.

## What it demonstrates

- Vector embeddings using sentence-transformers (all-MiniLM-L6-v2)
- Semantic search using ChromaDB as a persistent vector database
- Two-stage RAG: ingestion pipeline + retrieval + generation
- Grounded answers — Claude answers only from retrieved context, not training memory
- Source citation on every answer
- Full web UI built with Gradio

## Architecture

```
Document → chunk_text() → embed() → ChromaDB
Question → embed() → ChromaDB similarity search → top-3 chunks → Claude → Answer
```

## Run

```bash
# Ingest a document from command line
python ingest.py path/to/your/file.txt

# Ask a question from command line
python ask.py "Your question here"

# Launch the full web UI
python app.py
```

Then open http://127.0.0.1:7860 in your browser.

## Stack

- Python 3.11
- Anthropic Claude API (claude-sonnet-4-6)
- sentence-transformers (all-MiniLM-L6-v2) for embeddings
- ChromaDB for vector storage and retrieval
- Gradio for the web UI

## Key concepts demonstrated

**Chunking** — documents are split into 500-word overlapping chunks so
long files fit within the embedding model's limits and retrieval is precise.

**Semantic search** — queries are embedded into the same vector space as
documents. Cosine similarity finds the most relevant chunks regardless of
exact keyword matches.

**Grounded generation** — Claude receives only the retrieved chunks as
context, not the full document. This reduces hallucination and keeps
token costs low regardless of document size.

**Map-reduce for large docs** — the chunking strategy means a 100-page PDF
and a 1-page note are handled identically. Claude always sees ≤3 chunks
per query (~750 input tokens), keeping costs predictable.
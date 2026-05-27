# 03 — Document Summarizer

Summarizes text files of any length using a two-pass map-reduce approach.

## What it demonstrates

- Handling documents longer than the context window
- Map-reduce prompting: summarize chunks, then summarize the summaries
- Reading and processing text files in Python
- Reusable chunking logic

## Run

```bash
python month1/03_summarizer/summarizer.py path/to/your/file.txt
```

Example:
```bash
python month1/03_summarizer/summarizer.py month1/03_summarizer/test.txt
```

## How it works

1. Load the text file
2. Split into ~3000 character chunks
3. If only one chunk: summarize directly
4. If multiple chunks: summarize each chunk individually (Pass 1),
   then combine and summarize all chunk summaries (Pass 2)

## Key learning

This two-pass pattern (map-reduce) is used in production document
intelligence systems to handle PDFs, contracts, and reports that
exceed Claude's context window. It is a standard interview topic
for LLM Engineer roles.
# 04 — Text Classifier

Classifies any text into structured JSON: language, sentiment, category,
toxicity, and a one-sentence summary.

## What it demonstrates

- Forcing structured JSON output from an LLM via prompt engineering
- Parsing and validating LLM responses with json.loads()
- Handling malformed output gracefully
- Multilingual classification with no extra code

## Run

```bash
python month1/04_classifier/classifier.py
```

Runs on 6 built-in test inputs covering English, German, positive,
negative, legal, and technical text.

## Output format

```json
{
  "language": "English",
  "sentiment": "positive",
  "category": "technical",
  "toxicity": "none",
  "summary": "A guide to installing and importing the anthropic Python package."
}
```

## Key learning

The system prompt explicitly instructs Claude to return ONLY raw JSON
with no markdown, no code blocks, no explanation. Without this,
json.loads() breaks. Designing prompts that produce reliable,
parseable output is one of the most important real-world LLM
engineering skills.
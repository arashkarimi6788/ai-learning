# 01 — First Claude API Call

A minimal Python script that calls the Claude API and prints the response with token usage.

## What it demonstrates

- Authenticating with the Anthropic SDK
- Sending a single message and receiving a response
- Reading token usage (input + output)
- How system prompts and user messages are structured

## Run

```bash
python month1/01_first_call/main.py
```

## Key learning

Every API call returns `usage.input_tokens` and `usage.output_tokens`.
The system prompt counts toward input tokens on every single call —
even if the user message is short. This is why system prompt length
matters for cost in production.
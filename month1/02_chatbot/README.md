# 02 — Multi-turn Chatbot

A terminal chatbot that maintains conversation history across turns.

## What it demonstrates

- Multi-turn conversation using the messages array
- How LLMs are stateless — the full history is sent on every call
- Why input token count grows with each message
- How to reset conversation memory with a `clear` command

## Run

```bash
python month1/02_chatbot/chatbot.py
```

Commands:
- Type any message to chat
- Type `clear` to wipe conversation memory
- Type `quit` to exit

## Key learning

LLMs have no built-in memory. Every time you send a message, you re-send
the entire conversation history. This is why long conversations get expensive
and eventually hit the context window limit. In production apps, you either
summarize old history or use RAG to retrieve only relevant context.
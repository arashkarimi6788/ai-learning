# AI Learning Portfolio

A hands-on learning portfolio built while studying LLMs and the Claude API.
Goal: land a technical AI/LLM Engineer role in Germany.

## Projects

| Project | What it demonstrates |
|---|---|
| [01 - First API Call](month1/01_first_call/) | Claude API basics, tokens, parameters |
| [02 - Chatbot](month1/02_chatbot/) | Multi-turn conversation, message history, stateless LLMs |
| [03 - Summarizer](month1/03_summarizer/) | Chunking, map-reduce prompting, long document handling |
| [04 - Classifier](month1/04_classifier/) | Structured JSON output, prompt engineering for reliable output |

## Stack

- Python 3.11
- Anthropic Claude API (claude-sonnet-4-6)
- Libraries: anthropic, python-dotenv

## Setup

```bash
git clone https://github.com/YOUR_USERNAME/ai-learning.git
cd ai-learning
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file in the root:
```
ANTHROPIC_API_KEY=your-key-here
```
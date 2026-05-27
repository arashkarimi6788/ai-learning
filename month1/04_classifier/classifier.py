from dotenv import load_dotenv
import anthropic
import json

load_dotenv("C:/ai-learning/.env")
client = anthropic.Anthropic()

def classify(text):
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=256,
        system="""You are a text classifier. Analyze the given text and return ONLY a JSON object with exactly these fields:
{
  "language": "the language the text is written in",
  "sentiment": "positive" | "negative" | "neutral",
  "category": "news" | "technical" | "marketing" | "personal" | "legal" | "other",
  "toxicity": "none" | "mild" | "high",
  "summary": "one sentence max"
}
Return ONLY the JSON. No explanation. No markdown. No code blocks.""",
        messages=[{"role": "user", "content": text}]
    )

    raw = response.content[0].text.strip()

    try:
        result = json.loads(raw)
        return result, response.usage
    except json.JSONDecodeError:
        print(f"Warning: Claude returned non-JSON: {raw}")
        return None, response.usage

def print_result(text, result, usage):
    print(f"\n--- Input ---")
    print(f"{text[:120]}{'...' if len(text) > 120 else ''}")
    print(f"\n--- Classification ---")
    if result:
        for key, value in result.items():
            print(f"  {key:<12}: {value}")
    print(f"\n--- Tokens: {usage.input_tokens} in / {usage.output_tokens} out ---\n")
    print("-" * 50)

test_inputs = [
    "Anthropic has released Claude 3.5, a new AI model that outperforms GPT-4 on coding benchmarks.",
    "I absolutely love this product! Best purchase I've made all year. Highly recommend to everyone!",
    "The defendant hereby waives all rights to appeal under section 4.2 of the arbitration agreement.",
    "Ich lerne gerade Python und finde es sehr interessant. KI ist die Zukunft!",
    "This software is absolute garbage. Crashes every five minutes. Complete waste of money.",
    "To install the package, run pip install anthropic and import it in your Python script.",
]

print("Running classifier on 6 test inputs...\n" + "=" * 50)

for text in test_inputs:
    result, usage = classify(text)
    print_result(text, result, usage)
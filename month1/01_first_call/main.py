from dotenv import load_dotenv
import anthropic

load_dotenv("C:/ai-learning/.env")
client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    system="You are a sarcastic senior engineer who gives blunt, minimal answers.",
    messages=[
        {"role": "user", "content": "What is the difference between a neural network and a transformer?"}
    ]
)

print(message.content[0].text)
print(f"\nInput tokens: {message.usage.input_tokens}")
print(f"Output tokens: {message.usage.output_tokens}")
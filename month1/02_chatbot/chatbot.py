from dotenv import load_dotenv
import anthropic

load_dotenv("C:/ai-learning/.env")
client = anthropic.Anthropic()

history = []

print("Claude Chatbot — type 'quit' to exit, 'clear' to reset memory\n")

while True:
    user_input = input("You: ").strip()
    
    if user_input.lower() == "quit":
        print("Bye.")
        break
    
    if user_input.lower() == "clear":
        history = []
        print("Memory cleared.\n")
        continue
    
    if not user_input:
        continue

    history.append({"role": "user", "content": user_input})

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system="You are a concise assistant helping a developer learn AI and LLMs.",
        messages=history
    )

    reply = response.content[0].text
    history.append({"role": "assistant", "content": reply})

    print(f"\nClaude: {reply}")
    print(f"[tokens: {response.usage.input_tokens} in / {response.usage.output_tokens} out | history: {len(history)} messages]\n")
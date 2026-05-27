from dotenv import load_dotenv
import anthropic
import sys
import os

load_dotenv("C:/ai-learning/.env")
client = anthropic.Anthropic()

def chunk_text(text, chunk_size=3000):
    words = text.split()
    chunks = []
    current = []
    count = 0
    for word in words:
        current.append(word)
        count += len(word) + 1
        if count >= chunk_size:
            chunks.append(" ".join(current))
            current = []
            count = 0
    if current:
        chunks.append(" ".join(current))
    return chunks

def summarize_chunk(chunk, index, total):
    print(f"  Summarizing chunk {index+1}/{total}...")
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=512,
        system="You are a precise summarizer. Summarize the given text concisely, keeping all key facts.",
        messages=[{"role": "user", "content": f"Summarize this:\n\n{chunk}"}]
    )
    return response.content[0].text

def summarize_file(filepath):
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return

    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    print(f"\nFile: {filepath}")
    print(f"Characters: {len(text)}")

    chunks = chunk_text(text)
    print(f"Chunks: {len(chunks)}\n")

    if len(chunks) == 1:
        final = summarize_chunk(chunks[0], 0, 1)
    else:
        print("Pass 1: summarizing each chunk...")
        chunk_summaries = [summarize_chunk(c, i, len(chunks)) for i, c in enumerate(chunks)]

        print("\nPass 2: summarizing the summaries...")
        combined = "\n\n".join(chunk_summaries)
        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1024,
            system="You are a precise summarizer.",
            messages=[{"role": "user", "content": f"Combine these summaries into one coherent final summary:\n\n{combined}"}]
        )
        final = response.content[0].text

    print("\n=== FINAL SUMMARY ===")
    print(final)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python summarizer.py <path_to_textfile>")
        print("Example: python summarizer.py myfile.txt")
    else:
        summarize_file(sys.argv[1])
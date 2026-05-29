from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
import chromadb
import anthropic

load_dotenv("C:/ai-learning/.env")

model = SentenceTransformer("all-MiniLM-L6-v2")
chroma = chromadb.PersistentClient(path="month2/chroma_db")
collection = chroma.get_or_create_collection("documents")
client = anthropic.Anthropic()

def ask(question, k=3):
    query_embedding = model.encode([question]).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=min(k, collection.count())
    )

    chunks = results["documents"][0]
    sources = [m["source"] for m in results["metadatas"][0]]

    context = "\n\n---\n\n".join(chunks)

    prompt = f"""Answer the question based ONLY on the context below.
If the answer is not in the context, say "I don't have that information."
Always end your answer with: Source: [filename]

Context:
{context}

Question: {question}"""

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=512,
        messages=[{"role": "user", "content": prompt}]
    )

    print(f"\nQuestion: {question}")
    print(f"\nAnswer: {response.content[0].text}")
    print(f"\nRetrieved from: {set(sources)}")
    print(f"Tokens: {response.usage.input_tokens} in / {response.usage.output_tokens} out\n")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python ask.py 'your question here'")
    else:
        ask(" ".join(sys.argv[1:]))
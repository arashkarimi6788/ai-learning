from sentence_transformers import SentenceTransformer
import chromadb
import os

model = SentenceTransformer("all-MiniLM-L6-v2")
chroma = chromadb.PersistentClient(path="month2/chroma_db")
collection = chroma.get_or_create_collection("documents")

def chunk_text(text, chunk_size=500, overlap=50):
    words = text.split()
    chunks = []
    i = 0
    while i < len(words):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)
        i += chunk_size - overlap
    return chunks

def ingest_file(filepath):
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return

    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    chunks = chunk_text(text)
    print(f"File: {filepath}")
    print(f"Chunks created: {len(chunks)}")

    embeddings = model.encode(chunks).tolist()

    existing = collection.get()
    start_id = len(existing["ids"])

    ids = [str(start_id + i) for i in range(len(chunks))]
    metadatas = [{"source": filepath, "chunk": i} for i in range(len(chunks))]

    collection.add(
        documents=chunks,
        embeddings=embeddings,
        ids=ids,
        metadatas=metadatas
    )

    print(f"Ingested {len(chunks)} chunks into ChromaDB\n")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python ingest.py <filepath>")
    else:
        ingest_file(sys.argv[1])
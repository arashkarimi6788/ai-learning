from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
import chromadb
import anthropic
import gradio as gr
import os

load_dotenv("C:/ai-learning/.env")

model = SentenceTransformer("all-MiniLM-L6-v2")
chroma = chromadb.PersistentClient(path="month2/chroma_db")
collection = chroma.get_or_create_collection("documents")
client = anthropic.Anthropic()

def chunk_text(text, chunk_size=500, overlap=50):
    words = text.split()
    chunks = []
    i = 0
    while i < len(words):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)
        i += chunk_size - overlap
    return chunks

def ingest_text(text, source_name):
    if not text.strip():
        return "No text provided."
    chunks = chunk_text(text)
    embeddings = model.encode(chunks).tolist()
    existing = collection.get()
    start_id = len(existing["ids"])
    ids = [str(start_id + i) for i in range(len(chunks))]
    metadatas = [{"source": source_name, "chunk": i} for i in range(len(chunks))]
    collection.add(documents=chunks, embeddings=embeddings, ids=ids, metadatas=metadatas)
    return f"Ingested {len(chunks)} chunks from '{source_name}'. Total in DB: {collection.count()}"

def ingest_file(file, source_name):
    if file is None:
        return "No file uploaded."
    with open(file.name, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()
    name = source_name.strip() or os.path.basename(file.name)
    return ingest_text(text, name)

def ask(question, history):
    if not question.strip():
        return history, ""
    if collection.count() == 0:
        history.append({"role": "user", "content": question})
        history.append({"role": "assistant", "content": "No documents ingested yet. Please add some text or upload a file first."})
        return history, ""

    query_embedding = model.encode([question]).tolist()
    results = collection.query(
        query_embeddings=query_embedding,
        n_results=min(3, collection.count())
    )

    chunks = results["documents"][0]
    sources = list(set(m["source"] for m in results["metadatas"][0]))
    context = "\n\n---\n\n".join(chunks)

    prompt = f"""Answer the question based ONLY on the context below.
If the answer is not in the context, say "I don't have that information."

Context:
{context}

Question: {question}"""

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=512,
        messages=[{"role": "user", "content": prompt}]
    )

    answer = response.content[0].text
    answer += f"\n\n*Source: {', '.join(sources)} | Tokens: {response.usage.input_tokens} in / {response.usage.output_tokens} out*"

    history.append({"role": "user", "content": question})
    history.append({"role": "assistant", "content": answer})
    return history, ""

def clear_db():
    global collection
    chroma.delete_collection("documents")
    collection = chroma.get_or_create_collection("documents")
    return "Database cleared. 0 documents.", []

with gr.Blocks(title="RAG with Claude") as app:
    gr.Markdown("## RAG Pipeline — powered by Claude + ChromaDB")

    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("### Add documents")

            with gr.Tab("Upload file"):
                file_input = gr.File(label="Upload .txt file", file_types=[".txt"])
                file_source = gr.Textbox(label="Source name (optional)", placeholder="e.g. company_docs")
                upload_btn = gr.Button("Ingest file")

            with gr.Tab("Paste text"):
                text_input = gr.Textbox(label="Paste any text", lines=8, placeholder="Paste article, notes, docs...")
                text_source = gr.Textbox(label="Source name", placeholder="e.g. my_notes")
                paste_btn = gr.Button("Ingest text")

            db_status = gr.Textbox(
                label="Database status",
                value=f"Documents in DB: {collection.count()}",
                interactive=False
            )
            clear_btn = gr.Button("Clear database", variant="stop")

        with gr.Column(scale=2):
            gr.Markdown("### Ask questions")
            chatbot = gr.Chatbot(height=400)
            question_input = gr.Textbox(
                label="Your question",
                placeholder="Ask anything about your documents..."
            )
            ask_btn = gr.Button("Ask Claude", variant="primary")

    upload_btn.click(ingest_file, inputs=[file_input, file_source], outputs=[db_status])
    paste_btn.click(ingest_text, inputs=[text_input, text_source], outputs=[db_status])
    ask_btn.click(ask, inputs=[question_input, chatbot], outputs=[chatbot, question_input])
    question_input.submit(ask, inputs=[question_input, chatbot], outputs=[chatbot, question_input])
    clear_btn.click(clear_db, outputs=[db_status, chatbot])

app.launch()
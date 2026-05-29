from sentence_transformers import SentenceTransformer
import math

model = SentenceTransformer("all-MiniLM-L6-v2")

def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    mag_a = math.sqrt(sum(x ** 2 for x in a))
    mag_b = math.sqrt(sum(x ** 2 for x in b))
    return dot / (mag_a * mag_b)

sentences = [
    "Python is a programming language",
    "I love coding in Python",
    "The Eiffel Tower is in Paris",
    "France is a country in Europe",
    "Machine learning uses data to train models",
    "Neural networks learn patterns from examples",
]

print("Generating embeddings...\n")
embeddings = model.encode(sentences)

print(f"Each embedding is a vector of {len(embeddings[0])} numbers\n")
print("=" * 55)

print("\nSIMILARITY MATRIX (1.0 = identical, 0.0 = unrelated)\n")
print(f"{'':>4}", end="")
for i in range(len(sentences)):
    print(f"  S{i+1} ", end="")
print()

for i, s1 in enumerate(sentences):
    print(f"S{i+1} ", end="")
    for j, s2 in enumerate(sentences):
        score = cosine_similarity(embeddings[i], embeddings[j])
        print(f" {score:.2f}", end="")
    print(f"  ← {s1[:35]}")

print("\n" + "=" * 55)
print("\nCLOSEST MATCH for a new query:\n")

query = "What programming languages are used in AI?"
query_embedding = model.encode([query])[0]

scores = []
for i, sentence in enumerate(sentences):
    score = cosine_similarity(query_embedding, embeddings[i])
    scores.append((score, sentence))

scores.sort(reverse=True)

print(f"Query: '{query}'\n")
for score, sentence in scores:
    bar = "█" * int(score * 30)
    print(f"  {score:.3f} {bar}")
    print(f"         {sentence}\n")
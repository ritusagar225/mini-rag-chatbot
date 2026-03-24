import os
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
import ollama
from pathlib import Path

# -----------------------------
# Load documents
# -----------------------------

data_path = Path("data")

documents = []

for file in data_path.glob("*.md"):
    with open(file, "r", encoding="utf-8") as f:
        documents.append({
            "text": f.read(),
            "source": file.name
        })

print("Loaded documents:", len(documents))


# -----------------------------
# Chunking
# -----------------------------

chunk_size = 500
overlap = 100

chunks = []

for doc in documents:
    text = doc["text"]
    source = doc["source"]

    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk_text = text[start:end]

        chunks.append({
            "text": chunk_text,
            "source": source
        })

        start += chunk_size - overlap

print("Total chunks:", len(chunks))


# -----------------------------
# Embeddings
# -----------------------------

model = SentenceTransformer("all-MiniLM-L6-v2")

chunk_texts = [c["text"] for c in chunks]

chunk_embeddings = model.encode(chunk_texts)

embeddings = np.array(chunk_embeddings)


# -----------------------------
# FAISS index
# -----------------------------

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)

index.add(embeddings)


# -----------------------------
# Retrieval
# -----------------------------

def retrieve_chunks(query, k=5):

    query_embedding = model.encode([query])

    query_embedding = np.array(query_embedding)

    distances, indices = index.search(query_embedding, k)

    results = []

    for i in indices[0]:
        results.append(chunks[i])

    return results


# -----------------------------
# Answer generation
# -----------------------------

def generate_answer(query):

    retrieved = retrieve_chunks(query)

    # Build context with source labels
    context = "\n\n".join(
        [f"(Source: {c['source']}) {c['text']}" for c in retrieved]
    )

    # Collect unique source documents
    sources = list(set([c["source"] for c in retrieved]))

    prompt = f"""
You are an AI assistant answering questions using ONLY the provided context.

Rules:
1. Use only the information from the context.
2. If the answer is not found, say: "Information not found in the documents."
3. Cite the source document when possible.

Context:
{context}

Question:
{query}

Answer:
"""

    response = ollama.chat(
        model="llama3",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    answer = response["message"]["content"]

    return context, answer, sources

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    answer = response["message"]["content"]

    return context, answer
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')
index = faiss.read_index("knowledge.index")

with open("chunks.txt") as f:
    chunks = [line.strip() for line in f.readlines()]

def retrieve(question, k=3):
    q_vector = model.encode([question]).astype("float32")
    distances, indices = index.search(q_vector, k)
    results = [chunks[i] for i in indices[0]]
    return results, distances[0]

if __name__ == "__main__":
    question = "How do I stop a container running as root?"
    results, distances = retrieve(question, k=3)
    print(f"Question: {question}\n")
    for r, d in zip(results, distances):
        print(f"(distance={d:.3f}) {r}")

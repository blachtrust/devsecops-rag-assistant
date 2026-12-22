import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from chunking import load_chunks

model = SentenceTransformer('all-MiniLM-L6-v2')
chunks = load_chunks("knowledge_base.txt")

embeddings = model.encode(chunks)
embeddings = np.array(embeddings).astype("float32")

dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

faiss.write_index(index, "knowledge.index")

with open("chunks.txt", "w") as f:
    for c in chunks:
        f.write(c.replace("\n", " ") + "\n")

print(f"Indexed {len(chunks)} chunks, each with {dimension} dimensions.")

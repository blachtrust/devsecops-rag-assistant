from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')

sentences = [
    "A dog ran in the park.",
    "A puppy played outside.",
    "The stock market closed higher today.",
]

vectors = model.encode(sentences)

def cosine(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

print("dog/puppy similarity :", cosine(vectors[0], vectors[1]))
print("dog/stocks similarity:", cosine(vectors[0], vectors[2]))

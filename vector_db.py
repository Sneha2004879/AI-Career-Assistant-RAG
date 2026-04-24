import faiss
import numpy as np

dim = 384
index = faiss.IndexFlatL2(dim)

texts = []

def add_vector(vec, text):
    global texts
    vec = np.array([vec]).astype("float32")
    index.add(vec)
    texts.append(text)

def search(vec, k=3):
    vec = np.array([vec]).astype("float32")
    _, idx = index.search(vec, k)

    return [texts[i] for i in idx[0] if i < len(texts)]
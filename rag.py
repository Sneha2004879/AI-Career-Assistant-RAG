from embedder import get_embedding
from vector_db import add_vector, search

def store_chunks(chunks):
    for c in chunks:
        emb = get_embedding(c)
        add_vector(emb, c)

def ask_ai(question):
    q_emb = get_embedding(question)
    results = search(q_emb)

    context = "\n".join(results)

    return f"""
AI CAREER ASSISTANT

Based on your resume:

{context}

👉 Suggestions:
- Improve weak skills
- Add more projects
- Focus on DSA + System Design
"""

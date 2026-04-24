from flask import Flask, request, jsonify
from flask_cors import CORS
import PyPDF2
import re

# 🤖 AI IMPORTS
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

app = Flask(__name__)
CORS(app)

# =========================
# 🏠 HOME ROUTE
# =========================afrom flask import Flask, request, jsonify
from flask_cors import CORS
import PyPDF2
import re

from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

app = Flask(__name__)
CORS(app)

# =========================
# 🏠 HOME
# =========================
@app.route("/")
def home():
    return "🚀 AI Career Assistant Running"


# =========================
# 🧠 EMBEDDING MODEL
# =========================
model = SentenceTransformer("all-MiniLM-L6-v2")

def get_embedding(text):
    return model.encode(text)


# =========================
# 🗄️ VECTOR DB (FAISS)
# =========================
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

    # 🚨 SAFE CHECK (IMPORTANT FIX)
    if len(texts) == 0:
        return []

    _, idx = index.search(vec, k)

    result = []
    for i in idx[0]:
        if 0 <= i < len(texts):
            result.append(texts[i])

    return result


# =========================
# 📄 PDF TEXT EXTRACTION
# =========================
def extract_text(file):
    reader = PyPDF2.PdfReader(file)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text

    return text.lower()


# =========================
# 🧹 CLEAN TEXT
# =========================
def clean_text(text):
    return re.sub(r'[^a-zA-Z0-9 ]', ' ', text)


# =========================
# 🧠 STORE RESUME IN VECTOR DB
# =========================
def store_resume(text):
    chunks = text.split("\n\n")

    for c in chunks:
        if c.strip():
            vec = get_embedding(c)
            add_vector(vec, c)


# =========================
# 📊 SKILL ANALYSIS
# =========================
def has_skill(text, variants):
    return any(skill in text for skill in variants)


def calculate_score(text, skills_dict):
    matched = 0
    total = len(skills_dict)

    for skill, variants in skills_dict.items():
        if has_skill(text, variants):
            matched += 1

    return int((matched / total) * 100)


roles = {
    "Frontend Developer": {
        "html": ["html"],
        "css": ["css"],
        "javascript": ["javascript", "js"],
        "react": ["react"]
    },
    "Backend Developer": {
        "java": ["java"],
        "python": ["python"],
        "node": ["node"],
        "sql": ["sql"]
    },
    "Python Developer": {
        "python": ["python"],
        "flask": ["flask"],
        "django": ["django"]
    },
    "Data Analyst": {
        "python": ["python"],
        "excel": ["excel"],
        "sql": ["sql"],
        "pandas": ["pandas"]
    }
}


# =========================
# 🚀 ANALYZE RESUME
# =========================
@app.route("/analyze", methods=["POST"])
def analyze():

    file = request.files.get("file")

    if file:
        text = extract_text(file)
    else:
        text = request.form.get("text", "").lower()

    text = clean_text(text)

    # 🧠 STORE IN VECTOR DB
    store_resume(text)

    # 📊 ROLE ANALYSIS
    scores = {}

    for role, skills in roles.items():
        scores[role] = calculate_score(text, skills)

    best_role = max(scores, key=scores.get)

    missing_skills = []

    for skill, variants in roles[best_role].items():
        if not has_skill(text, variants):
            missing_skills.append(skill)

    return jsonify({
        "scores": scores,
        "best_role": best_role,
        "missing_skills": missing_skills
    })


# =========================
# 🤖 CHATBOT (RAG SAFE)
# =========================
@app.route("/chat", methods=["GET"])
def chat():

    query = request.args.get("query")

    # 🚨 SAFETY CHECK (IMPORTANT FIX)
    if len(texts) == 0:
        return jsonify({
            "response": "❌ Please upload resume first before chatting."
        })

    q_vec = get_embedding(query)
    results = search(q_vec)

    if len(results) == 0:
        return jsonify({
            "response": "❌ No relevant data found in resume."
        })

    context = "\n".join(results)

    return jsonify({
        "response": f"""
AI RESPONSE:

Based on your resume:

{context}

👉 Suggestion:
Improve missing skills and add real projects.
"""
    })


# =========================
# 🚀 RUN SERVER
# =========================
if __name__ == "__main__":
    app.run(debug=True)
@app.route("/")
def home():
    return "🚀 AI Career Assistant Backend is Running"


# =========================
# 🧠 EMBEDDING MODEL
# =========================
model = SentenceTransformer("all-MiniLM-L6-v2")

def get_embedding(text):
    return model.encode(text)


# =========================
# 🗄️ VECTOR DATABASE (FAISS)
# =========================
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


# =========================
# 📄 PDF TEXT EXTRACTION
# =========================
def extract_text(file):
    reader = PyPDF2.PdfReader(file)
    text = ""

    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text()

    return text.lower()


# =========================
# 🧹 CLEAN TEXT
# =========================
def clean_text(text):
    return re.sub(r'[^a-zA-Z0-9 ]', ' ', text)


# =========================
# 🧠 STORE IN VECTOR DB
# =========================
def store_resume(text):
    chunks = text.split("\n\n")

    for c in chunks:
        vec = get_embedding(c)
        add_vector(vec, c)


# =========================
# 📊 OLD SKILL SYSTEM
# =========================
def has_skill(text, variants):
    return any(skill in text for skill in variants)

def calculate_score(text, skills_dict):
    matched = 0
    total = len(skills_dict)

    for skill, variants in skills_dict.items():
        if has_skill(text, variants):
            matched += 1

    return int((matched / total) * 100)


roles = {
    "Frontend Developer": {
        "html": ["html"],
        "css": ["css"],
        "javascript": ["javascript", "js"],
        "react": ["react"]
    },
    "Backend Developer": {
        "java": ["java"],
        "python": ["python"],
        "node": ["node"],
        "sql": ["sql"]
    },
    "Python Developer": {
        "python": ["python"],
        "flask": ["flask"],
        "django": ["django"]
    },
    "Data Analyst": {
        "python": ["python"],
        "excel": ["excel"],
        "sql": ["sql"],
        "pandas": ["pandas"]
    }
}


# =========================
# 🚀 1. ANALYZE RESUME
# =========================
@app.route("/analyze", methods=["POST"])
def analyze():

    file = request.files.get("file")

    if file:
        text = extract_text(file)
    else:
        text = request.form.get("text", "").lower()

    text = clean_text(text)

    # 🧠 VECTOR STORE (NEW)
    store_resume(text)

    # 📊 SKILL ANALYSIS (OLD)
    scores = {}

    for role, skills in roles.items():
        scores[role] = calculate_score(text, skills)

    best_role = max(scores, key=scores.get)

    missing_skills = []

    for skill, variants in roles[best_role].items():
        if not has_skill(text, variants):
            missing_skills.append(skill)

    return jsonify({
        "scores": scores,
        "best_role": best_role,
        "missing_skills": missing_skills
    })


# =========================
# 🤖 2. RAG CHATBOT
# =========================
@app.route("/chat", methods=["GET"])
def chat():

    query = request.args.get("query")

    q_vec = get_embedding(query)
    results = search(q_vec)

    context = "\n".join(results)

    return jsonify({
        "response": f"""
AI RESPONSE:

Based on your resume:

{context}

👉 Suggestion:
Improve missing skills and add real projects.
"""
    })


# =========================
# 🚀 RUN SERVER
# =========================
if __name__ == "__main__":
    app.run(debug=True)
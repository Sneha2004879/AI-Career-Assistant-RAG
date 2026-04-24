# 🚀 AI Career Assistant (RAG Based)

An AI-powered Career Assistant that analyzes resumes and provides career guidance using **RAG (Retrieval-Augmented Generation)**, **Semantic Search**, and **Vector Database**.

---

## 🔥 Features

* Resume Upload & Analysis
* Skill Extraction from Resume
* Role Prediction (Frontend, Backend, etc.)
* Missing Skills Suggestion
* AI Chatbot for Career Guidance
* Semantic Search using Vector Database

---

## 🧠 Tech Stack

* Python (Flask)
* FAISS (Vector Search)
* HTML, CSS, JavaScript
* RAG Pipeline
* NLP (Resume Parsing)

---

## ⚙️ How It Works

1. User uploads resume (PDF)
2. Resume text is extracted
3. Text is converted into embeddings
4. Stored in Vector Database (FAISS)
5. System performs semantic search
6. AI gives:

   * Best Role
   * Skill Score
   * Missing Skills

---

## 📂 Project Structure

AI-Career-Assistant-RAG/
│
├── backend/
│   ├── app.py
│   ├── rag.py
│   ├── embedder.py
│   ├── parser.py
│   └── vector_db.py
│
├── frontend/
│   ├── index.html
│   ├── dashboard.html
│   ├── upload.html
│   ├── result.html
│   ├── chatbot.html
│   └── chatbot.js
│
├── database/
├── vector_store/
├── requirements.txt
└── README.md

---

## ▶️ How to Run

Step 1: Create virtual environment
python -m venv venv

Step 2: Activate
venv\Scripts\activate

Step 3: Install dependencies
pip install -r requirements.txt

Step 4: Run server
python backend/app.py

Open in browser:
http://127.0.0.1:5000

---

## 📊 Sample Output

* Best Role: Frontend Developer
* Score: 75%
* Missing Skills: React

---

## 🚀 Future Improvements

* Add real AI model (LLM)
* Improve accuracy
* Add authentication system
* Deploy online

---
---

## ⭐ Note

This project is built as part of an AI Internship task using **RAG + Vector Database + Semantic Search**.

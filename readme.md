# 📚 RAG Examples (Retrieval-Augmented Generation)

This repository contains simple, beginner-friendly **RAG (Retrieval-Augmented Generation)** examples implemented in **Python**.  
It demonstrates how to build a basic RAG pipeline using **document embeddings**, **vector search**, and **LLM-based question answering**.

The project is ideal for learning:
- How RAG works end-to-end
- How to generate embeddings from documents
- How to store and query vectors using FAISS
- How to combine retrieval with LLMs for grounded answers

---

## 🧠 What is RAG?

Retrieval-Augmented Generation (RAG) improves LLM responses by:
1. Retrieving relevant information from a knowledge base
2. Injecting that information into the prompt
3. Generating answers grounded in your own data

This avoids hallucinations and allows LLMs to answer questions from **private or custom documents**.

---

### RAG Architecture (Simple & Clear)
```
🔹 High-Level Flow
User Question
     │
     ▼
FastAPI Endpoint (/ask)
     │
     ▼
Vector Retriever (FAISS)
     │
     ▼
Relevant Document Chunks
     │
     ▼
LLM (ChatGPT)
     │
     ▼
Final Answer (Grounded Response)
```
---

## 🗂️ Project Structure

```
rag-examples/
│
├── data/
│ ├── sample.txt
│ └── document.pdf
│
├── vectordb/
│ └── (auto-generated FAISS index files)
│
├── embeddings.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```
---

## 📄 File Overview

### `embeddings.py`
- Loads documents from the `data/` directory
- Splits text into chunks
- Generates vector embeddings
- Stores embeddings locally using **FAISS**

### `main.py`
- Loads the saved vector database
- Accepts user questions
- Retrieves relevant document chunks
- Generates answers using an LLM (RAG workflow)

### `data/`
- Store your **PDF or TXT** documents here
- These files become your knowledge base

### `vectordb/`
- Contains the FAISS vector index
- Auto-created when embeddings are generated

### `requirements.txt`
- Python dependencies required to run the project

---

## ⚙️ Installation

### 1️⃣ Clone the repository

git clone https://github.com/gauravs-sh/rag-examples.git
cd rag-examples

### 2️⃣ Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows


### 3️⃣ Install dependencies

pip install -r requirements.txt

---

### 🔐 Environment Variables

OPENAI_API_KEY=your_openai_api_key

Required if you are using OpenAI embeddings and Chat models.

---

### 🚀 How to Run

Step 1: Generate embeddings

python embeddings.py

- Read documents from data/
- Create embeddings
- Save the vector database in vectordb/

Step 2: Ask questions (RAG)

python main.py

---

🧩 Technologies Used

Python

LangChain

FAISS (Vector database)

OpenAI Embeddings

ChatGPT / GPT Models

dotenv

---

📌 Notes

This project is intentionally simple for learning purposes

You can extend it with:

FastAPI

Chat memory

MCP server

Ollama / HuggingFace models

RAG evaluation & citations

---

🛣️ Possible Extensions

🔥 Convert to FastAPI RAG API

🤖 Build MCP Server

🧠 Add Conversation Memory

⚡ Use Local LLM (Ollama)

📊 Add Answer Evaluation

---

📜 License

This repository is licensed under the MIT License. See LICENSE for details.

🙌 Author

Gaurav Sharma
GitHub: https://github.com/gauravs-sh
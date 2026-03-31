# 📚 Semantic Finder — FAISS-based Document Search (GenAI Project)

## 🚀 Overview

**Semantic Finder** is a Generative AI-powered application that enables users to search documents (PDFs / text files) using **semantic similarity instead of keyword matching**.

It uses **sentence embeddings + FAISS vector search** to retrieve the most relevant chunks of text along with similarity scores and metadata.

---

## 🎯 Key Features

* 🔍 Semantic search over documents (not keyword-based)
* 🧠 Embedding generation using transformer models
* ⚡ Fast similarity search using FAISS
* 📊 Returns Top-K results with scores
* 🏷️ Metadata support (source, chunk ID)
* 🌐 REST API using FastAPI
* 🖥️ Simple UI using Streamlit
* 🧪 Unit testing with pytest

---

## 🧱 Tech Stack

| Component   | Technology            |
| ----------- | --------------------- |
| Embeddings  | sentence-transformers |
| Vector DB   | FAISS                 |
| Backend API | FastAPI               |
| Frontend UI | Streamlit             |
| Testing     | pytest                |
| Language    | Python                |

---

## 📂 Project Structure

```
semantic-finder/
│
├── data/                  # Input files
│   └── sample.txt
│
├── src/
│   ├── ingest.py          # Load + chunk + index
│   ├── search.py          # Search logic
│   ├── utils.py           # Embeddings + FAISS
│
├── api/
│   └── app.py             # FastAPI app
│
├── ui/
│   └── app.py             # Streamlit UI
│
├── tests/
│   └── test_basic.py      # Unit tests
│
├── faiss.index            # Saved FAISS index
├── metadata.pkl           # Metadata store
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd semantic-finder
```

---

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

Or manually:

```bash
python -m pip install faiss-cpu sentence-transformers fastapi uvicorn streamlit pytest pypdf
```

---

## 📄 Sample Data

A sample dataset is provided in:

```
data/sample.txt
```

You can replace it with your own documents.

---

## 🏗️ Build the Index

Run the ingestion pipeline:

```bash
python -c "from src.ingest import build_index; build_index('data/sample.txt')"
```

This will:

* Chunk the text
* Generate embeddings
* Create FAISS index
* Save metadata

---

## 🌐 Run the API

```bash
uvicorn api.app:app --reload
```

Open Swagger UI:

```
http://localhost:8000/docs
```

---

## 🖥️ Run the UI

```bash
streamlit run ui/app.py
```

---

## 🔍 Example Query

```
What is machine learning?
```

### Sample Output

* Relevant text chunks
* Similarity scores
* Source metadata

---

## 🧪 Run Tests

```bash
python -m pytest
```

---

## 🧠 How It Works

1. Documents are loaded and split into chunks
2. Each chunk is converted into embeddings
3. Embeddings are stored in FAISS index
4. User query is embedded
5. Similar chunks are retrieved using vector similarity
6. Results are returned with scores and metadata

---

## 📊 Key Concepts Demonstrated

* Embeddings & semantic similarity
* Vector databases (FAISS)
* Chunking strategies with overlap
* Retrieval-based AI (RAG foundation)
* API + UI integration
* Testing in ML systems

---

## 🚀 Future Enhancements

* 🔥 Multi-PDF ingestion
* 🔥 Cosine similarity optimization
* 🔥 Hybrid search (keyword + vector)
* 🔥 LLM-based answer generation (RAG)
* 🔥 Query expansion
* 🔥 Re-ranking with cross-encoders
* 🔥 Authentication + deployment

---

## 💼 Resume Value

This project demonstrates:

* End-to-end GenAI system design
* Practical implementation of semantic search
* Experience with embeddings and vector databases
* API development and UI integration
* Testing and debugging skills

---

## 🤝 Contributing

Feel free to fork and improve the project.

---

## 📜 License

MIT License

---

## 👨‍💻 Author

**Your Name**

---

⭐ If you found this helpful, consider giving it a star!

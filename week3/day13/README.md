# Day 13 — Semantic Search RAG Pipeline

## 📌 Overview

Day 13 combines the concepts from Days 11 and 12 to build a complete **semantic RAG pipeline**.

Instead of searching the knowledge base using exact keywords, the system uses embeddings and cosine similarity to retrieve the most relevant document before sending it to an LLM.

## 🧠 Concepts Covered

* Retrieval-Augmented Generation
* Document embeddings
* Query embeddings
* Semantic search
* Cosine similarity
* Similarity-based retrieval
* Context injection
* LLM generation
* Hallucination prevention

## 🔄 Complete Architecture

```text
                 Knowledge Base
                       │
                       ↓
              Generate Embeddings
                       │
                       ↓
             Document Embeddings
                       │
                       │
User Query ──→ Query Embedding
                       │
                       ↓
              Cosine Similarity
                       │
                       ↓
            Most Relevant Document
                       │
                       ↓
                 Retrieved Context
                       │
                       ↓
                    Groq LLM
                       │
                       ↓
                  Final Answer
```

## 🛠️ Technologies Used

* Python
* NumPy
* Sentence Transformers
* `all-MiniLM-L6-v2`
* Groq API
* `openai/gpt-oss-120b`
* python-dotenv

## 📚 Knowledge Base

The example uses information about the **Institute of Engineering and Management (IEM)**.

The knowledge base contains information about:

* The institute
* Its location
* Academic programs
* Academic structure
* Facilities and student activities

## 🔢 Document Embeddings

Every document is converted into an embedding:

```python
document_embedding = model.encode(documents)
```

These embeddings allow the documents to be compared semantically.

## 🔍 Semantic Retrieval

The user's query is also converted into an embedding:

```python
qembedding = model.encode(query)
```

The system calculates cosine similarity between the query and each document:

```python
score = cosine_similarity(
    qembedding,
    document
)
```

The documents are then sorted according to their similarity scores, and the highest-scoring document is selected as the retrieved context.

## 🤖 LLM Generation

The retrieved document is passed to the Groq LLM as context.

The model is instructed to:

* Answer in one line.
* Use only the supplied context.
* Avoid hallucinating.

This produces the final grounded response.

## ▶️ Running the Project

Install dependencies:

```bash
pip install groq python-dotenv numpy sentence-transformers
```

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

Run:

```bash
python main.py
```

## 💡 Key Takeaway

Day 13 demonstrates the core workflow of a semantic RAG system:

> **Documents → Embeddings → Query Embedding → Similarity Search → Retrieved Context → LLM → Answer**

Compared with Day 11's keyword-based retrieval, this approach can retrieve information based on **semantic meaning rather than exact keyword matches**.

## 🚀 Possible Improvements

A production-ready RAG system could extend this implementation with:

* Vector databases
* Document chunking
* Top-K retrieval
* Metadata filtering
* Reranking
* Persistent embeddings
* Improved prompt engineering
* Retrieval evaluation
* Document ingestion pipelines

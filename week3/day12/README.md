# Day 12 — Text Embeddings & Cosine Similarity

## 📌 Overview

Day 12 introduces **text embeddings**, an important building block of modern RAG systems.

Instead of comparing text using exact keywords, sentences are converted into numerical vectors called **embeddings**. These vectors can then be compared using **cosine similarity** to determine their semantic relationship.

## 🧠 Concepts Covered

* Text embeddings
* Sentence Transformers
* Vector representations
* Semantic similarity
* Cosine similarity
* Vector mathematics
* `all-MiniLM-L6-v2`

## 🔄 Workflow

```text
Text 1 ──→ Embedding Vector ──┐
                              ├──→ Cosine Similarity
Text 2 ──→ Embedding Vector ──┘
```

## 🛠️ Technologies Used

* Python
* NumPy
* Sentence Transformers
* `all-MiniLM-L6-v2`

## 🤖 Embedding Model

The project uses:

```python
SentenceTransformer("all-MiniLM-L6-v2")
```

The model converts text into **384-dimensional vector representations**.

For example:

```python
t1 = "There are 24 paid leaves"
t2 = "I love SpiderMan"

v1 = model.encode(t1)
v2 = model.encode(t2)
```

## 📐 Cosine Similarity

Cosine similarity is implemented manually:

```python
def cosine_similarity(a, b):
    return np.dot(a, b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
    )
```

It measures the angle between two vectors.

Generally:

* **1** → highly similar
* **0** → little/no similarity
* **-1** → opposite direction

Since the example sentences are unrelated, their similarity score should be relatively low.

## ▶️ Running the Project

Install dependencies:

```bash
pip install numpy sentence-transformers
```

Run:

```bash
python main.py
```

## 💡 Key Takeaway

Keyword matching cannot reliably identify semantic relationships between sentences.

Embeddings solve this problem by representing text as vectors in a semantic space.

This concept forms the foundation of **semantic search and modern RAG systems**.

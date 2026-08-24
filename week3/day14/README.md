# Day 14 — RAG with Qdrant Vector Database

## 📌 Overview

Day 14 takes the RAG pipeline developed in the previous days and introduces **Qdrant**, a dedicated vector database for storing and searching embeddings.

Instead of keeping embeddings in memory and manually calculating similarity across documents, the system stores document vectors in Qdrant and performs **semantic similarity search** to retrieve relevant information.

The retrieved context is then passed to an LLM to generate a grounded answer.

---

## 🧠 Concepts Covered

* Vector databases
* Qdrant
* Text embeddings
* Semantic search
* Cosine similarity
* Document chunking
* Vector storage
* Similarity-based retrieval
* Retrieval-Augmented Generation (RAG)
* Context-aware LLM generation
* Grounded responses

---

## 🔄 RAG Architecture

```text
Knowledge Base
      ↓
Document Chunking
      ↓
Sentence Transformer
      ↓
384-Dimensional Embeddings
      ↓
Qdrant Vector Database
      ↓
Semantic Search
      ↓
Relevant Documents
      ↓
Retrieved Context
      ↓
LLM
      ↓
Final Answer
```

---

## 🛠️ Technologies Used

* Python
* Qdrant
* Sentence Transformers
* `all-MiniLM-L6-v2`
* NumPy
* Groq API
* Llama 3.3 70B Versatile
* Hugging Face

---

## 🤖 Embedding Model

The project uses:

```python
SentenceTransformer("all-MiniLM-L6-v2")
```

The model converts each text chunk into a **384-dimensional vector**.

For this implementation, the knowledge base generated:

```text
88 documents
88 embeddings
Embedding dimension: 384
```

---

## 🗄️ Qdrant Vector Database

Qdrant is used to store the generated embeddings and their associated document content.

The collection is configured with:

```text
Vector Size: 384
Distance: COSINE
```

The cosine distance allows Qdrant to identify documents that are semantically similar to the user's query.

---

## 📚 Knowledge Base

The project uses a text-based knowledge base containing information across several Computer Science and AI topics.

The knowledge is divided into smaller documents/chunks before generating embeddings.

Each chunk is stored in Qdrant along with its vector representation.

---

## 🔍 Semantic Search

When a user asks a question, the query is converted into the same embedding space as the stored documents.

```text
User Query
    ↓
Query Embedding
    ↓
Qdrant Similarity Search
    ↓
Top Matching Documents
```

Qdrant returns the most relevant documents along with similarity scores.

For example:

```text
Score: 0.110
Caching stores frequently accessed data temporarily...

Score: 0.103
...

Score: 0.103
...
```

The retrieved documents are then used as context for the LLM.

---

## 🤖 LLM Generation

The retrieved context is passed to the LLM using a grounded prompt.

The model is instructed to answer using only the supplied context.

If the required information is not present, it should respond:

```text
I don't know based on the provided information.
```

This helps reduce unsupported answers and hallucinations.

---

## ▶️ Running the Project

### 1. Install dependencies

```bash
pip install qdrant-client sentence-transformers groq python-dotenv numpy
```

### 2. Configure environment variables

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

### 3. Start Qdrant

If using a local Qdrant instance, make sure the Qdrant server is running before executing the Python script.

### 4. Run the program

```bash
python qdrant_14.py
```

---

## 📊 Example Output

```text
Connected to Qdrant Client

Created collection
Vector Size: 384
Distance: COSINE

Embedding model ready

Generated 88 embeddings
Embedding size: 384

Uploaded 88 documents to Qdrant

Search results:

Score: 0.110
Caching stores frequently accessed data temporarily...

Final Answer:

AI models can produce answers that sound correct yet are false
because they can hallucinate...
```

---

## 🔁 Day 13 vs Day 14

| Feature              | Day 13    | Day 14 |
| -------------------- | --------- | ------ |
| Embeddings           | ✅         | ✅      |
| Semantic Search      | ✅         | ✅      |
| Cosine Similarity    | Manual    | Qdrant |
| Vector Storage       | In Memory | Qdrant |
| Persistent Vector DB | ❌         | ✅      |
| Scalable Search      | Limited   | ✅      |
| LLM Generation       | ✅         | ✅      |

Day 13 demonstrated the **concept of semantic retrieval**, while Day 14 introduces a dedicated **vector database** to make that retrieval system more practical and scalable.

---

## 💡 Key Takeaway

Day 14 demonstrates how a vector database can become the retrieval layer of a RAG system.

The core workflow is:

> **Documents → Embeddings → Qdrant → Semantic Search → Context → LLM → Grounded Answer**

This is much closer to how production RAG architectures are built compared with performing similarity calculations manually over an in-memory list.

---

## 🚀 Possible Improvements

Future improvements could include:

* Top-K retrieval tuning
* Metadata filtering
* Better document chunking
* Removing empty chunks
* Reranking retrieved documents
* Persistent Qdrant storage
* Hybrid keyword + semantic search
* Retrieval evaluation
* Source/page citations
* Connecting the vector database to Project Vidya

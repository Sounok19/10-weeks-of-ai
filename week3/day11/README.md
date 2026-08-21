# Day 11 — Basic RAG with Keyword Retrieval

## 📌 Overview

Day 11 introduces the fundamentals of **Retrieval-Augmented Generation (RAG)** using Python and the Groq API.

The application first retrieves relevant information from a small local knowledge base and then provides that information to an LLM as context before generating an answer.

## 🧠 Concepts Covered

* Retrieval-Augmented Generation (RAG)
* Knowledge bases
* Information retrieval
* Context injection
* LLM prompting
* Groq API
* Environment variables
* Hallucination prevention

## 🔄 RAG Workflow

```text
User Question
      ↓
Retrieve Relevant Information
      ↓
Knowledge Base
      ↓
Add Retrieved Information as Context
      ↓
Groq LLM
      ↓
Final Answer
```

## 🛠️ Technologies Used

* Python
* Groq API
* Llama 3.3 70B
* python-dotenv

## 📚 Knowledge Base

The project uses a simple Python dictionary:

```python
knowledge_base = {
    "age": "The age of Sounok Ghosh is 41 years",
    "net worth": "The net worth of Sounok Ghosh is 600 million"
}
```

The `retrieve_info()` function searches the user's question for keywords such as `age` or `net worth`.

## ⚙️ How It Works

### 1. Load API credentials

The Groq API key is loaded from the `.env` file.

### 2. Create the knowledge base

A small dictionary stores factual information.

### 3. Retrieve information

The question is converted to lowercase and checked for relevant keywords.

### 4. Provide context to the LLM

The retrieved information is inserted into the system prompt.

### 5. Generate the answer

The Groq LLM generates an answer based on the retrieved context.

## ▶️ Running the Project

Install dependencies:

```bash
pip install groq python-dotenv
```

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

Run the program:

```bash
python main.py
```

## 💡 Key Takeaway

Day 11 demonstrates the basic RAG architecture:

> **Retrieve relevant information first, then provide it to the LLM as context.**

This implementation uses simple keyword-based retrieval and serves as the foundation for the semantic retrieval system developed in the following days.

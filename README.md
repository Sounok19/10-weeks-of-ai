# 🚀 10 Weeks of AI

Welcome to my **10 Weeks of AI** learning journey!

This repository documents my progress as I explore **Artificial Intelligence, Large Language Models (LLMs), prompt engineering, AI APIs, embeddings, vector databases, Retrieval-Augmented Generation (RAG), and AI agents** through hands-on coding and practical experiments.

Each week contains daily projects, notes, and experiments that progressively build my understanding of modern AI development.

---

## 📂 Repository Structure

```text
10-weeks-of-ai/
│
├── week1/
│   ├── day1/
│   ├── day2/
│   ├── day3/
│   └── day4/
│
├── week2/
│   ├── day5/
│   ├── day6/
│   ├── ...
│   └── day10/
│
├── week3/
│   ├── day11/
│   ├── day12/
│   ├── day13/
│   └── day14/
│
├── week4/
│   └── rag_eval/
│       ├── README.md
│       ├── knowledge.json
│       └── rag_evalu.py
│
├── week5/
│   ├── README.md
│   └── ai_agent/
│       └── claude_agent.py
│
├── ...
└── week10/
```

---

## 📖 Week 1 — LLM & API Fundamentals

The first week focused on the fundamentals of working with Large Language Models and AI APIs.

### Topics Covered

* Connecting to the Groq API
* Chat Completions API
* Prompt Engineering
* System Prompts
* Temperature and model behavior
* JSON responses from LLMs
* Structured output generation
* Pydantic for response validation
* Parsing and validating JSON responses
* Environment variable management with `python-dotenv`

---

## 📖 Week 2 — LLM Application Development

Week 2 focused on building applications around LLMs and understanding how AI-generated responses can be handled programmatically.

### Topics Covered

* LLM API integration
* Chat-based interactions
* Streaming LLM responses
* Handling streamed response chunks
* Incremental response generation
* Interactive AI applications
* Working with model responses programmatically

**Status:** ✅ Completed

---

## 📖 Week 3 — Retrieval-Augmented Generation (RAG)

Week 3 focuses on building RAG systems, starting with basic retrieval and gradually progressing toward semantic search and vector database-powered retrieval.

### Topics Covered

* RAG fundamentals
* Knowledge bases
* Keyword-based retrieval
* Text embeddings
* Sentence Transformers
* Vector representations
* Cosine similarity
* Semantic similarity
* Query embeddings
* Document embeddings
* Semantic search
* Context injection
* Grounded LLM generation
* Hallucination prevention
* Vector databases
* Qdrant
* Similarity search
* Top-K retrieval concepts

### RAG Progression

```text
Day 11
Basic RAG
Keyword Retrieval
      ↓
Day 12
Text Embeddings
+ Cosine Similarity
      ↓
Day 13
Semantic Retrieval
+ LLM Generation
      ↓
Day 14
Qdrant Vector Database
+ Semantic Search
      ↓
Production-Style RAG
```

**Status:** 🔄 In Progress

---

## 📖 Week 4 — Evaluating a RAG Pipeline

Can a model give the right answer even when the retriever brings back irrelevant documents? I tested this using eight sample workplace policies and three questions with reference answers.

For each question, Qdrant retrieves three passages. Groq generates an answer and then scores retrieval and answer quality separately. This makes it easier to see whether a poor result came from missing evidence or from how the model used it.

* **Retrieval** — context precision and context recall
* **Answer quality** — faithfulness, answer relevancy, and answer correctness

[Week 4 setup and scoring guide](week4/rag_eval/README.md) · [Evaluation script](week4/rag_eval/rag_evalu.py) · [Sample policies](week4/rag_eval/knowledge.json)

---

## 📖 Week 5 — AI Agents and Tool Calling

I built a Python command-line agent that can search the web with Tavily and calculate arithmetic expressions. Groq runs `openai/gpt-oss-120b` and chooses which tools to request using `tool_choice="auto"`.

For example, ask **“What is the current price of one bitcoin in USD, and how much would 0.25 BTC cost?”** The agent can look up the price, pass it to the calculator, and use both results in its answer. The terminal shows each iteration so you can check which tools actually ran.

[Week 5 setup and examples](week5/README.md) · [Python source](week5/ai_agent/claude_agent.py)

---

## 🛠️ Technologies

Throughout the course, I am working with technologies and concepts including:

* Python
* Groq API
* Tavily Search API
* Function calling and agent loops
* Large Language Models (LLMs)
* Prompt Engineering
* Pydantic
* JSON
* NumPy
* Sentence Transformers
* Text Embeddings
* Cosine Similarity
* Retrieval-Augmented Generation
* Semantic Search
* Qdrant
* Vector Databases
* python-dotenv
* uv
* Git & GitHub

---

## 🎯 Objectives

* Learn modern AI development from the ground up
* Understand how LLMs work with APIs
* Develop effective prompt engineering techniques
* Generate and validate structured AI outputs
* Understand embeddings and semantic similarity
* Learn how vector databases work
* Build and evaluate Retrieval-Augmented Generation systems
* Develop practical AI-powered applications
* Experiment with different AI development techniques
* Build a strong foundation for advanced AI projects

---

## 📌 Notes

Each week's folder contains individual daily projects along with their own documentation, source code, and experiments completed during the learning process.

The repository will continue to grow as I progress through the **10 Weeks of AI** course.

---

## 👨‍💻 Author

**Sounok Ghosh**

> Learning AI by building, experimenting, and shipping one day at a time. 🚀

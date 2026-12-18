# Week 4 — Evaluating a RAG pipeline

[Course overview](../../README.md) · [Evaluation script](rag_evalu.py) · [Sample policies](knowledge.json)

This experiment tests two parts of retrieval-augmented generation (RAG). Did the retriever find the evidence needed to answer a question? Did the model use that evidence correctly?

For example, the sample policy says employees in India receive **24 days of paid leave per year**. If only one of three retrieved passages mentions leave, the answer can still be correct even though context precision is just 1/3.

## Run the evaluation

> [!WARNING]
> Each run deletes and recreates the Qdrant collection named `rag_evaluation_demo`. Use a test instance or change `COLLECTION_NAME` in the script to an unused name before running it.

Use Python 3.11 or later, a Qdrant endpoint with an API key, and a Groq API key. From the repository root, run these commands in PowerShell.

```powershell
cd week4\rag_eval
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install groq python-dotenv qdrant-client sentence-transformers
```

The install command includes `qdrant-client` and `sentence-transformers`, which the script imports but the current `pyproject.toml` omits.

Create a local `.env` beside `rag_evalu.py` with your own values. Keep it out of Git.

```dotenv
QDRANT_URL=https://your-cluster-endpoint
QDRANT_API_KEY=your_qdrant_key
GROQ_API_KEY=your_groq_key
```

Run the script from `week4/rag_eval` so it can open `knowledge.json`.

```powershell
.\.venv\Scripts\python.exe rag_evalu.py
```

The first run may download the embedding model. The demo uploads the sample policies to Qdrant and sends retrieved text to Groq for generation and scoring.

## What the script does

1. Encodes eight policy documents with `all-MiniLM-L6-v2` and stores their vectors and text in Qdrant.
2. Searches by cosine similarity for the three closest passages to each question in `golden_dataset`. The questions cover paid leave, office days, and internet reimbursement.
3. Asks `openai/gpt-oss-120b` through Groq to answer using only the retrieved passages.
4. Uses the same model as a judge and prints the average for each metric under `FINAL RAG EVALUATION`.

## How to read the scores

All five metrics use a 0–1 scale. Higher scores are better.

| Metric | What the score measures |
| --- | --- |
| Context precision | The fraction of retrieved passages the judge considers useful. |
| Context recall | How much of the information needed for the reference answer appears in the retrieved text, according to the judge. |
| Faithfulness | Whether the retrieved text supports the claims in the generated answer. |
| Answer relevancy | How directly the answer addresses the question. |
| Answer correctness | How closely the answer agrees with the reference answer. |

If recall is low, inspect the retrieved passages first. If recall is high but faithfulness is low, compare the generated claims with the passages the model received.

These scores reflect one model’s judgments on three examples. To test a change, keep the questions and reference answers fixed, change one setting such as `top_k` in `evaluate_rag()`, and compare both the individual answers and the averages.

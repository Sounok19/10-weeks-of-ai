"""
RAG Evaluation Demo
-------------------

This project demonstrates how to evaluate a simple RAG pipeline.

Evaluation metrics:
1. Context Precision
2. Context Recall
3. Faithfulness
4. Answer Relevancy
5. Answer Correctness

Stack:
- Sentence Transformers
- Qdrant
- Groq
"""

import os
import json
from dotenv import load_dotenv

from groq import Groq
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from sentence_transformers import SentenceTransformer


# ============================================================
# CONFIG
# ============================================================

load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

COLLECTION_NAME = "rag_evaluation_demo"

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

qdrant = QdrantClient(
    url=QDRANT_URL,
    api_key=QDRANT_API_KEY
)

groq = Groq(api_key=GROQ_API_KEY)


# ============================================================
# LOAD KNOWLEDGE BASE
# ============================================================

with open("knowledge.json", "r", encoding="utf-8") as file:
    documents = json.load(file)


# ============================================================
# CREATE VECTOR DATABASE
# ============================================================

def build_vector_db():

    if qdrant.collection_exists(COLLECTION_NAME):
        qdrant.delete_collection(COLLECTION_NAME)

    qdrant.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
            size=384,
            distance=Distance.COSINE
        )
    )

    texts = [doc["text"] for doc in documents]

    embeddings = embedding_model.encode(texts)

    points = []

    for i, doc in enumerate(documents):

        points.append(
            PointStruct(
                id=i,
                vector=embeddings[i].tolist(),
                payload=doc
            )
        )

    qdrant.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    print(f"Uploaded {len(points)} documents to Qdrant.")


# ============================================================
# RETRIEVAL
# ============================================================

def retrieve(question, top_k=3):

    query_embedding = embedding_model.encode(
        question
    ).tolist()

    results = qdrant.query_points(
        collection_name=COLLECTION_NAME,
        query=query_embedding,
        limit=top_k,
        with_payload=True
    ).points

    return results


# ============================================================
# RAG GENERATION
# ============================================================

def generate_answer(question, context):

    prompt = f"""
You are a question answering assistant.

Answer using ONLY the supplied context.

If the context does not contain the answer, say:
"I don't know based on the provided context."

Context:
{context}

Question:
{question}
"""

    response = groq.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content


# ============================================================
# LLM AS A JUDGE
# ============================================================

def judge(prompt):

    response = groq.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        response_format={
            "type": "json_object"
        },
        temperature=0
    )

    return json.loads(
        response.choices[0].message.content
    )


# ============================================================
# METRIC 1 — CONTEXT PRECISION
# ============================================================

def context_precision(question, retrieved_docs):

    """
    Measures how many retrieved chunks are actually relevant.

    precision =
        relevant retrieved chunks
        --------------------------
        total retrieved chunks
    """

    relevant = 0

    for doc in retrieved_docs:

        chunk = doc.payload["text"]

        prompt = f"""
Question:
{question}

Retrieved chunk:
{chunk}

Is this chunk useful for answering the question?

Return JSON only:

{{
    "relevant": true
}}
"""

        result = judge(prompt)

        if result["relevant"]:
            relevant += 1

    if not retrieved_docs:
        return 0

    return relevant / len(retrieved_docs)


# ============================================================
# METRIC 2 — CONTEXT RECALL
# ============================================================

def context_recall(question, context, ground_truth):

    """
    Checks whether the retrieved context contains enough
    information to answer the question correctly.
    """

    prompt = f"""
You are evaluating a RAG retriever.

Question:
{question}

Ground truth:
{ground_truth}

Retrieved context:
{context}

Does the retrieved context contain the information required
to produce the ground truth answer?

Return JSON only:

{{
    "score": 0.0,
    "reason": "short explanation"
}}

Score from 0 to 1.
"""

    return judge(prompt)


# ============================================================
# METRIC 3 — FAITHFULNESS
# ============================================================

def faithfulness(context, answer):

    """
    Measures whether claims in the generated answer
    are supported by the retrieved context.
    """

    prompt = f"""
Retrieved context:
{context}

Generated answer:
{answer}

Is every claim in the answer supported by the context?

Return JSON only:

{{
    "score": 0.0,
    "reason": "short explanation"
}}

Score from 0 to 1.
"""

    return judge(prompt)


# ============================================================
# METRIC 4 — ANSWER RELEVANCY
# ============================================================

def answer_relevancy(question, answer):

    """
    Measures whether the generated answer actually
    addresses the user's question.
    """

    prompt = f"""
Question:
{question}

Generated answer:
{answer}

How relevant is the generated answer to the question?

Return JSON only:

{{
    "score": 0.0,
    "reason": "short explanation"
}}

Score from 0 to 1.
"""

    return judge(prompt)


# ============================================================
# METRIC 5 — ANSWER CORRECTNESS
# ============================================================

def answer_correctness(answer, ground_truth):

    """
    Compares the generated answer against a known correct answer.
    """

    prompt = f"""
Generated answer:
{answer}

Ground truth:
{ground_truth}

How factually correct is the generated answer?

Return JSON only:

{{
    "score": 0.0,
    "reason": "short explanation"
}}

Score from 0 to 1.
"""

    return judge(prompt)


# ============================================================
# GOLDEN EVALUATION DATASET
# ============================================================

golden_dataset = [

    {
        "question": "How many vacation days do employees get?",
        "ground_truth":
            "Employees receive 24 paid leave days every year."
    },

    {
        "question": "Which days do employees work from the office?",
        "ground_truth":
            "Employees work from the office Tuesday, Wednesday and Thursday."
    },

    {
        "question": "How much internet reimbursement is provided?",
        "ground_truth":
            "Employees receive Rs 2000 per month for internet reimbursement."
    }

]


# ============================================================
# COMPLETE RAG EVALUATION
# ============================================================

def evaluate_rag():

    scores = {
        "context_precision": [],
        "context_recall": [],
        "faithfulness": [],
        "answer_relevancy": [],
        "answer_correctness": []
    }

    for sample in golden_dataset:

        question = sample["question"]
        ground_truth = sample["ground_truth"]

        print("\n" + "=" * 70)
        print("QUESTION:", question)
        print("=" * 70)

        # ---------------------------
        # Retrieve
        # ---------------------------

        retrieved_docs = retrieve(
            question,
            top_k=3
        )

        context = "\n".join(
            doc.payload["text"]
            for doc in retrieved_docs
        )

        print("\nRetrieved Context:")
        print(context)

        # ---------------------------
        # Generate
        # ---------------------------

        answer = generate_answer(
            question,
            context
        )

        print("\nGenerated Answer:")
        print(answer)

        print("\nGround Truth:")
        print(ground_truth)

        # ---------------------------
        # Evaluate retrieval
        # ---------------------------

        precision = context_precision(
            question,
            retrieved_docs
        )

        recall_result = context_recall(
            question,
            context,
            ground_truth
        )

        # ---------------------------
        # Evaluate generation
        # ---------------------------

        faithfulness_result = faithfulness(
            context,
            answer
        )

        relevancy_result = answer_relevancy(
            question,
            answer
        )

        correctness_result = answer_correctness(
            answer,
            ground_truth
        )

        recall = float(recall_result["score"])
        faith = float(faithfulness_result["score"])
        relevancy = float(relevancy_result["score"])
        correctness = float(correctness_result["score"])

        # ---------------------------
        # Store results
        # ---------------------------

        scores["context_precision"].append(precision)
        scores["context_recall"].append(recall)
        scores["faithfulness"].append(faith)
        scores["answer_relevancy"].append(relevancy)
        scores["answer_correctness"].append(correctness)

        # ---------------------------
        # Display
        # ---------------------------

        print("\nEvaluation Scores")
        print("-" * 40)

        print(f"Context Precision : {precision:.2f}")
        print(f"Context Recall    : {recall:.2f}")
        print(f"Faithfulness      : {faith:.2f}")
        print(f"Answer Relevancy  : {relevancy:.2f}")
        print(f"Answer Correctness: {correctness:.2f}")

        print("\nWhy?")

        print("Recall      :", recall_result["reason"])
        print("Faithfulness:", faithfulness_result["reason"])
        print("Relevancy   :", relevancy_result["reason"])
        print("Correctness :", correctness_result["reason"])

    # ========================================================
    # FINAL AVERAGES
    # ========================================================

    print("\n")
    print("=" * 70)
    print("FINAL RAG EVALUATION")
    print("=" * 70)

    for metric, values in scores.items():

        average = sum(values) / len(values)

        print(
            f"{metric.replace('_', ' ').title():22}: "
            f"{average:.2f}"
        )


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    build_vector_db()

    evaluate_rag()
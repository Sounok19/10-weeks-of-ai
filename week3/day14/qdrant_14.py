import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
import numpy as np
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import Distance,VectorParams,PointStruct

load_dotenv()

QDRANT_URL=os.getenv("QUADRANT_URL")
QDRANT_API_KEY=os.getenv("QUADRANT_API_KEY")
GROQ_API_KEY=os.getenv("GROQ_API_KEY")

#Connect to Qdrant
client=QdrantClient(
    url=QDRANT_URL,
    api_key=QDRANT_API_KEY
)
print("Connected to Qdrant Client")

#Create QDrant Collection
COLLECTION_NAME="knowledge"
EMBEDDING_SIZE=384

#Delete collection if it already exists
if client.collection_exists(COLLECTION_NAME):
    print("Deleting existing collection:{COLLECTION_NAME}")
    client.delete_collection(COLLECTION_NAME)

#Create collection
client.create_collection(
    collection_name=COLLECTION_NAME,
    vectors_config=VectorParams(
        size=EMBEDDING_SIZE,
        distance=Distance.COSINE,
    ),
)

print("Created collection:{COLLECTION_NAME}")
print("Vector Size:{EMBEDDING_SIZE}")
print("Distance: COSINE")

with open("knowledge.txt","r",encoding="utf-8") as f:
    documents=[
        line.strip()
        for line in f
        if line.strip()
    ]
#["line 1","line2",...]
print(f"Loaded{len(documents)}")

#Create Embedding
print("Loading embedding model..")

model=SentenceTransformer("all-MiniLM-L6-v2")

print("Embedding model ready")

embedding=model.encode(documents)
print(f"Generated{len(embedding)}embeddings")
print(f"Embedding size:{len(embedding[0])}")

#CREATE QDRANT POINTS
points=[]
for i,embedding in enumerate(embedding):
    point=PointStruct(
        id=i+1,
        vector=embedding.tolist(),
        payload={
            "text":documents[i]
        }
    )
    points.append(point)

#Upload to Qdrant
client.upsert(    #upload+insert
    collection_name=COLLECTION_NAME,
    points=points
)

print(f"Uploaded {len(points)} documents to Qdrant")

#Search Qdrant
def search(query,top_k=3):
    #Convert the question into an embedding
    query_vector=model.encode(query).tolist()
    #Search Qdrant for similar vectors
    results=client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=top_k,
        with_payload=True,
    ).points

    return results

#Test Search
query = "How many vacation days do I get?"

results = search(query, top_k=3)

print("\nSearch results:")

for result in results:
    print(f"Score: {result.score:.3f}")
    print(result.payload["text"])
    print()

#Connect to Groq
groq_client = Groq(
    api_key=GROQ_API_KEY
)

#Ask the llm
def ask_llm(question, context):

    prompt = f"""
Answer the question using only the information provided below.

Context:
{context}

Question:
{question}

If the answer is not present in the context, say:
"I don't know based on the provided information."
"""

    response = groq_client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content

#complete rag pipeline
question = "Why can an AI model give answers that sound correct but are actually false?"

results = search(question, top_k=3)


# Extract text from the search results
context = "\n".join(
    result.payload["text"]
    for result in results
)


answer = ask_llm(question, context)


print("\nFinal Answer:")
print(answer)

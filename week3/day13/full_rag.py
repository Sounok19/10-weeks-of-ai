import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
import numpy as np
from sentence_transformers import SentenceTransformer

model=SentenceTransformer("all-MiniLM-L6-v2")
groq_model="openai/gpt-oss-120b"
load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API Error")

client=Groq(api_key=my_api_key)

#Knowledge Base
documents=[
"Institute of Engineering and Management (IEM).",

"Institute of Engineering and Management is an engineering and management institute located in Kolkata, West Bengal, India.",

"The institute offers undergraduate and postgraduate programs in engineering, technology, computer science, management, and related disciplines.",

"The academic year is divided into semesters. Students attend lectures, laboratories, examinations, assignments, projects, and other academic activities.",

"The institute provides facilities including classrooms, laboratories, libraries, computer centers, student clubs, placement support, and extracurricular activities."
]

#embeddings of all documents
document_embedding=model.encode(documents)

def cosine_similarity(a,b):
    return np.dot(a,b)/(
        np.linalg.norm(a)*np.linalg.norm(b)
    )


def retrieve(qembedding):
    scores=[]
    for i ,document in enumerate(document_embedding):
        score=cosine_similarity(qembedding,document)
        scores.append((score,documents[i]))
    scores.sort(reverse=True)
    return scores[0]


def ask_llm(question,context):
    

    sys_prompt=f"""answer in one line only. Answer only based on this context.Do not hallucinate.Context:{context}"""
    system_message={
        "role":"system",
        "content":sys_prompt
    }
    message={
        "role":"user",
        "content":question
    }
    messages=[system_message,message]
    response=client.chat.completions.create(model=groq_model,messages=messages)
    answer=response.choices[0].message.content
    return answer

query="What facilities and academic programs does the Institute of Engineering and Management provide?"
qembedding=model.encode(query)

score,context=retrieve(qembedding)
answer=ask_llm(query,context)
print(answer)
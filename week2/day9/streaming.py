import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API Error")

client=Groq(api_key=my_api_key)

model="llama-3.3-70b-versatile"
prompt="Explain the extinction of Dinosaurs"
message={
    "role":"user",
    "content":prompt
}
messages=[message]
#response1=client.chat.completions.create(model=model,messages=messages)
#answer=response1.choices[0].message.content
#print(answer)

stream=client.chat.completions.create(model=model,messages=messages,stream=True)
for chunk in stream:
    content=chunk.choices[0].delta.content
    if content:
        print(content,end="",flush=True)   #flush=true means print instantly when it arrives
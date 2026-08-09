import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from time import sleep

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API Error")

client=Groq(api_key=my_api_key)
model="llama-3.3-70b-versatile"

JD="""
We are looking for a Java Backend Developer to build and maintain reliable backend applications and APIs.

Requirements:

-Good knowledge of Java and OOP.
-Familiarity with Spring Boot and REST APIs.
-Basic knowledge of SQL and databases.
-Understanding of Git/GitHub.
-Good problem-solving and debugging skills.
-Knowledge of data structures and algorithms is a plus.
"""

RESUME="""
# Rahul Sharma

**Java Backend Developer**

📧 [rahul.sharma@email.com](mailto:rahul.sharma@email.com)
📱 +91 98765 43210
🔗 linkedin.com/in/rahulsharma
🔗 github.com/rahulsharma

## Summary

Backend Developer with experience in Java and Spring Boot, focused on building REST APIs and database-driven applications. Familiar with backend development, SQL, Git, debugging, and software development best practices.

## Skills

* **Languages:** Java, SQL
* **Backend:** Spring Boot, REST APIs
* **Databases:** MySQL, PostgreSQL
* **Tools:** Git, GitHub, Postman
* **Concepts:** OOP, Data Structures, Algorithms, API Development

## Projects

### E-Commerce Backend API

**Java | Spring Boot | MySQL**

* Developed REST APIs for user registration, authentication, products, and orders.
* Implemented CRUD operations using Spring Boot.
* Connected the application with MySQL for persistent data storage.
* Tested APIs using Postman.

### Task Management System

**Java | Spring Boot | PostgreSQL**

* Built backend APIs for creating, updating, deleting, and managing tasks.
* Designed database tables for users and tasks.
* Implemented basic error handling and input validation.
* Used Git for version control.

## Education

**Bachelor of Technology in Computer Science and Engineering**
XYZ Institute of Technology
2024 – 2028

## Certifications

* Java Programming Fundamentals
* Spring Boot and REST API Development

## Strengths

* Problem-solving
* Backend development
* Debugging
* Team collaboration
* Quick learner

"""

def ask_llm(system_prompt,user_prompt):
    sys_msg={
        "role":"system",
        "content":system_prompt
    }
    user_msg={
        "role":"user",
        "content":user_prompt
    }
    messages=[sys_msg,user_msg]
    response=client.chat.completions.create(model=model,messages=messages)
    answer=response.choices[0].message.content
    return answer

def step1_res_extract():
    #extract skills from resume
    system_prompt="""
    You are a professional HR assistant.Extract the skills from the candidate resume provided.
    Only return the skills and no other information provided in the resume.
    Output Format:
            Skills should be seperated by commas.Just return comma seperated skills do not return any filler information.
    """
    user_prompt=f"""
    Extract the skills from the resume:
    {RESUME}
    """
    return ask_llm(system_prompt,user_prompt)
def step2_JD_extract():
    #extract skills from JD
        system_prompt="""
        You are a professional HR assistant.Extract the skills from the Job description provided.
        Only return the skills and no other information provided in the job description.
        Output Format:
        Skills should be seperated by commas.Just return comma seperated skills do not return any filler information.
        """
        user_prompt=f"""
        Extract the skills from this JD:
        {JD}
        """
        return ask_llm(system_prompt,user_prompt)
def step3_match(candidate,jd):
     system_prompt="""
    You are a professional HR assistant.Compare the skills of candidate and the skills required in the JD and produce a final score between 1 and 100.Also provide a short verdict if the candidate a good fit for the profile or not
    """
     user_prompt=f"""
    Compare and match the skills
    JD:
    {jd}
    Candidate:
    {candidate}
    """
     return ask_llm(system_prompt,user_prompt)
candidate=step1_res_extract()
print("Candidate Skills: ")
print(candidate)
sleep(2)

jd=step2_JD_extract()
print("\nJD Skills:")
print(jd)
sleep(2)

score=step3_match(candidate,jd)
print("\nFinal Match Result:")
print(score)
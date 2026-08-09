# Day 7 — ReAct Agent

A simple **ReAct (Reasoning + Acting) agent** built with Python and the Groq LLM API.

The agent can decide when to use a tool, execute that tool, observe the result, and then continue reasoning until it reaches a final answer.

## What is ReAct?

ReAct stands for **Reasoning + Acting**.

Instead of directly answering a question, the LLM follows a loop:

```text
User Question
      ↓
    Thought
      ↓
    Action
      ↓
     Tool
      ↓
 Observation
      ↓
    Thought
      ↓
    Action
      ↓
   ...
      ↓
 Final Answer
```

The important idea is that the model does **not invent tool results**. It receives the actual result from the Python tool and uses that result for the next step.

## Tools Used

This project contains two simple tools:

### 1. Product Price Tool

```python
get_product_price(product)
```

Returns the price of supported products.

Example:

```text
Action: get_product_price("iPhone 17")
Observation: 1000
```

### 2. Calculator Tool

```python
calculator(expression)
```

Evaluates a mathematical expression.

Example:

```text
Action: calculator("5000-1000")
Observation: 4000
```

## Example

Input:

```text
I have 5000 rupees. What is the price of an iPhone 17?
and how much money will I have left?
```

The agent performs:

```text
STEP 1

Thought: I need to find the price of the iPhone 17.

Action: get_product_price("iPhone 17")

Observation: 1000
```

Then:

```text
STEP 2

Thought: The iPhone 17 costs 1000 rupees. I need to calculate the remaining amount.

Action: calculator("5000-1000")

Observation: 4000
```

Finally:

```text
Final Answer:
The iPhone 17 costs 1000 rupees, so you will have 4000 rupees left.
```

## Project Structure

```text
day7/
│
├── react_chain.py
└── README.md
```

## Technologies

* Python
* Groq API
* Llama 3.3 70B
* python-dotenv
* Regular Expressions
* ReAct Agent Pattern

## How It Works

The Python program maintains a `messages` list containing the conversation history.

For every step:

1. Send the conversation to the LLM.
2. Receive the LLM's response.
3. Check whether it contains `Final Answer`.
4. If not, extract the `Action` using a regular expression.
5. Find the corresponding Python tool.
6. Execute the tool.
7. Add the tool result as an `Observation`.
8. Send the updated conversation back to the LLM.
9. Repeat until the agent produces a final answer or reaches the maximum number of steps.

## Environment Setup

Install the dependencies:

```bash
pip install groq python-dotenv
```

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Then run:

```bash
python react_chain.py
```

## Key Learning

This project demonstrates how an agent can be built **from scratch** without using an agent framework.

The main concept learned is:

```text
LLM → Action → Tool → Observation → LLM
```

This is the foundation behind more advanced AI agents that can interact with APIs, databases, search engines, calculators, and other external tools.

## Limitations

This is a learning implementation and has some limitations:

* Only two tools are available.
* Tool arguments are extracted using a regular expression.
* The calculator uses Python `eval()`, which should **not** be used with untrusted input in production.
* The agent has a maximum of 5 reasoning steps.
* Product information is hardcoded.
* The tool-calling format depends on the LLM following the prompt correctly.

## Learning Outcome

By completing this project, I learned how to:

* Understand the ReAct architecture.
* Build an agent loop manually.
* Connect an LLM to Python functions.
* Parse tool calls from LLM output.
* Maintain conversation/tool history.
* Feed tool results back to the LLM.
* Separate **reasoning, action, and observation** in an agent workflow.

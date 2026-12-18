# Week 5 — Building a Python AI agent

[Back to the course](../README.md) · [View the agent](ai_agent/claude_agent.py)

This week I built a command-line agent that takes a question in plain English. Groq runs `openai/gpt-oss-120b` to decide whether to answer directly or ask Python to run one or more tools.

| Python function | What it does | Example input |
| --- | --- | --- |
| `web_search(query)` | Uses Tavily to retrieve an answer and supporting search results. | `"current UFC lightweight champion site:ufc.com"` |
| `calculate(expression)` | Parses arithmetic with Python’s `ast` module and evaluates allowed operators. | `"(250 * 15) / 100"` |

## Run it locally

You need Python 3.11 or later, a [Groq API key](https://console.groq.com/keys), and a [Tavily API key](https://app.tavily.com/).

From the repository root, run these commands in PowerShell.

```powershell
cd week5\ai_agent
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install groq tavily-python python-dotenv
```

Create a file named `.env` beside `claude_agent.py` and replace both placeholders with your keys. Keep this file and the virtual environment out of Git.

```dotenv
GROQ_API_KEY=your_groq_key
TAVILY_API_KEY=your_tavily_key
```

Start the agent from the same directory.

```powershell
.\.venv\Scripts\python.exe claude_agent.py
```

Enter a question at the prompt. Each question starts a fresh conversation. Type `exit` or `quit` to stop.

## Try these prompts

| Prompt | What to look for in the terminal |
| --- | --- |
| Explain what a Python list is. | A direct answer can finish in one iteration. |
| What is 15% of 250? | The calculator should return 37.5. |
| Who is the current UFC lightweight champion? | Look for `Tool selected: web_search` and check the source in the answer. |
| Find the current USD price of bitcoin and calculate the cost of 0.25 BTC. | Compare the price in the search results with the number passed to the calculator. |

## How the iteration loop works

One iteration is one call to the model. The default limit is 10 calls per question, including the final answer.

1. Python sends the question, current date, and tool definitions to Groq.
2. The model can answer directly or request tools by name with JSON arguments.
3. Python looks up each function in `available_tools`, runs it, and adds its result to the conversation using the matching tool call ID.
4. The next model call sees those results and can request another tool or give the final answer.

For the bitcoin example, the first iteration might request a price, the second might request multiplication, and the third might return the answer. Multiple tool requests can also occur in a single iteration.

**Checking current information.** With `tool_choice="auto"`, the model can skip search even when the prompt asks for current facts. The date in the system prompt alone cannot verify a claim. Check that search ran successfully and that the cited source supports the answer.

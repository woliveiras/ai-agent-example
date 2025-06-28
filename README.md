# Deconstructing AI Agents: Example Code

This repository accompanies the article [Deconstructing AI Agents: A Practical Guide for Understanding it](https://woliveiras.github.io/posts/deconstructing-ai-agents-a-practical-guide-for-understanding-it/), published on my blog. The goal is to demonstrate, in practice, how the anatomy and execution cycle of a modern AI Agent works.

---

## About the Project

An **AI Agent** is an autonomous software capable of perceiving the environment, planning actions, and executing tasks to achieve a goal, using reasoning, memory, and external tools. Unlike a traditional microservice, the agent can adapt its behavior as new information arises.

In this example, you will see:

- How to structure the Perceive → Plan → Act cycle of an agent.
- How to integrate external tools (e.g., web search via DuckDuckGo).
- How to use a local LLM (via Ollama) for reasoning and decision-making.
- How to handle short-term memory (conversation context).

---

## Original Article

To understand the concept, architecture, and details of how AI Agents work, read the full article:

👉 [Deconstructing AI Agents: A Practical Guide for Understanding it](https://woliveiras.github.io/posts/deconstructing-ai-agents-a-practical-guide-for-understanding-it/)

---

## Requirements

- Python 3.8+
- [Ollama](https://ollama.com/) installed and running
- Ollama models compatible with tools/function calling (example used: `qwen3:0.6b`)

> **Attention:** Not all Ollama models support the use of tools. I recommend `qwen3:0.6b` for this example. See more models at: [ollama/search?c=tools](https://ollama.com/library?c=tools)

---

## Setup

1. **Clone this repository**

```sh
git clone <repo-url>
cd ai-agent-example
```

2. **Download the required model**

```sh
ollama pull llama3
ollama pull qwen3:0.6b
```

3. **Create and activate a virtual environment**

```sh
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

4. **Install the dependencies**

```sh
pip install -r requirements.txt
```

---

## How to Run

Edit the `ai-agent.py` file to define the agent's goal or use the default example. Then, run:

```sh
python ai-agent.py
```

You will see in the terminal the agent's reasoning cycle, use of the search tool, and the final answer.

---

## Code Structure

- `ai-agent.py`: Agent implementation, search tool, and execution cycle.
- `requirements.txt`: Python dependencies.

---

## Example Goals

- "How much are companies like Google, Microsoft, and Amazon investing in AI in 2025?"
- "What is the role of a vector database in an AI Agent?"

---

## Tips

- To force the use of the search tool, ask questions about recent facts (e.g., events in 2025).
- To observe direct model responses, ask about widely known topics.

---

## References

- [Ollama](https://ollama.com/)
- [duckduckgo-search](https://pypi.org/project/duckduckgo-search/)
- [Original article on the blog](https://woliveiras.github.io/posts/deconstructing-ai-agents-a-practical-guide-for-understanding-it/)

---

Feel free to open issues or suggest improvements!

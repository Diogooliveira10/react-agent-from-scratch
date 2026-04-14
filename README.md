# 🤖 ReAct Agent from Scratch – Building Intelligent Agents with Pure Python

![Python](https://img.shields.io/badge/Python-3.11%2B-blue?style=flat-square&logo=python)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-412991?style=flat-square&logo=openai)
![Architecture](https://img.shields.io/badge/Architecture-ReAct_Pattern-orange?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-blue?style=flat-square)

---

## 🧠 Overview

This project implements a **ReAct (Reasoning + Acting) agent from scratch**, without relying on orchestration frameworks like LangChain or LlamaIndex. The goal is to build a deep understanding of how intelligent agents work under the hood — combining chain-of-thought reasoning with dynamic tool use within a structured execution loop.

The agent operates on a **Thought → Action → PAUSE → Observation** cycle, deciding which tool to invoke based on the question at hand, executing it, and incorporating the result into its reasoning before delivering a final answer.

- Custom `Agent` class with full conversation memory management
- Structured ReAct prompt entirely in Portuguese, validating multilingual agent behavior
- Dynamic tool registry supporting arithmetic evaluation, menu pricing, age calculation, and currency conversion
- Regex-based action parser that extracts tool calls from free-form model output
- Multi-turn execution loop with configurable turn limit

> 💡 While developed in an academic context, this project reflects a production-oriented mindset — every architectural decision is made consciously, not just to make the demo run, but to understand _why_ each piece exists and how it would behave at scale.

---

## 🚀 Objective

Implement the ReAct pattern from first principles to understand how autonomous agents:

- Decompose a natural language question into discrete reasoning steps
- Select and invoke the right tool at the right moment
- Incorporate tool output as new context for continued reasoning
- Terminate gracefully when a final answer is reached

---

## 🎯 Key Features

### 🔄 ReAct Execution Loop

- Structured **Thought → Action → PAUSE → Observation** cycle
- Configurable `max_turns` guard to prevent infinite reasoning loops
- Clean separation between the agent's reasoning (LLM) and its execution (Python functions)

### 🛠️ Dynamic Tool Registry

| Tool              | Description                                              |
| ----------------- | -------------------------------------------------------- |
| `calcular`        | Evaluates mathematical expressions using Python's `eval` |
| `preco_prato`     | Looks up dish prices from a mock restaurant menu         |
| `calcular_idade`  | Computes a person's current age from birth year          |
| `converter_moeda` | Converts USD to BRL at a fixed exchange rate             |

### 🧩 Custom Agent Class

- Stateful conversation history managed as a list of role-tagged messages
- System prompt injected at instantiation, persisted across the full session
- `__call__` interface for clean, idiomatic usage

### 📐 Regex-Based Action Parser

- Extracts `Ação: tool_name: input` patterns from raw model output
- Validates tool availability before execution, raising on unknown actions
- Observation formatted and injected back into the conversation as the next prompt

---

## 🏗️ Architecture

```text
User Question (natural language)
        ↓
Agent.__call__(question)
        ↓
OpenAI gpt-4o-mini (Thought + Action generation)
        ↓
action_re.match() — extract tool name and input
        ↓
known_actions[action](input) — execute Python function
        ↓
Observation injected as next prompt
        ↓
Loop repeats until no action is detected → Final Answer
```

---

## 🛠️ Tech Stack

| Layer      | Technology              | Role in the project                            |
| ---------- | ----------------------- | ---------------------------------------------- |
| Language   | Python 3.11+            | Application foundation                         |
| LLM        | OpenAI `gpt-4o-mini`    | Reasoning and action decision                  |
| API Client | `openai` Python SDK     | Completion requests with conversation history  |
| Parsing    | `re` (standard library) | Structured action extraction from model output |
| Config     | `python-dotenv`         | Secure environment variable management         |

---

## ⚙️ How It Works

1. A ReAct system prompt is defined in Portuguese, establishing the Thought/Action/Observation structure and listing available tools with usage examples
2. An `Agent` instance is created with this prompt, initializing an empty message history
3. The user's question is passed to the agent, which calls `gpt-4o-mini` and returns a response containing reasoning and a proposed action
4. A regex parser scans the response for an `Ação:` line, extracts the tool name and input, and dispatches to the correct Python function
5. The function's return value is formatted as an `Observação:` and fed back into the agent as the next user message
6. The loop continues until the model produces a response with no action — signaling it has reached a final answer

---

## 🚀 Getting Started

### Prerequisites

- Python 3.11+
- pip
- OpenAI API key

### 1. Clone and set up the environment

```bash
git clone https://github.com/Diogooliveira10/react-agent-from-scratch
cd react-agent-from-scratch

python -m venv .venv

# Windows PowerShell
.\.venv\Scripts\Activate.ps1

# macOS/Linux
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install openai python-dotenv httpx
```

### 3. Configure environment variables

```bash
cp .env.example .env
# Add your OpenAI API key to .env
```

### 4. Run the agent

```bash
python app.py
```

---

## 🧪 Test Scenarios

The script ships with three ready-made queries that exercise different tools and reasoning paths:

```
Q: "Tenho 2 pratos, um Feijoada e uma Picanha. Qual é o custo total dos dois pratos?"
→ Invokes preco_prato twice, then calcular to sum the results

Q: "Quantos anos tem alguém que nasceu em 1995?"
→ Invokes calcular_idade with the extracted birth year

Q: "Quanto é 10 dólares em reais, considerando que 1 USD = 5,00 BRL?"
→ Invokes converter_moeda with the extracted USD amount
```

---

## 📂 Project Structure

```
.
├── app.py           # Agent class, tool registry, ReAct loop, and test scenarios
├── .env.example     # Environment variable template
├── .env             # Your local credentials (not committed)
├── .gitignore
└── README.md
```

---

## 🎓 Academic Context

This project was developed as part of the:

- 🎓 **Formação em Inteligência Artificial**
- 📍 Offered by **Instituto ECOA PUC-Rio** in partnership with **Serratec**

It corresponds to a hands-on activity from:

- 📌 **Módulo 1 – Construindo Agentes Inteligentes com IA**
- 🧪 **Aula 3 – Construindo seu primeiro agente ReAct**

---

## 👨‍💻 Author

Developed by **Diogo Oliveira**

💼 Full Stack Developer | AI & LLM Enthusiast

Building intelligent systems with LLMs, agent architectures, and modern AI frameworks.

🔗 [LinkedIn](https://www.linkedin.com/in/diiogo-oliveira-dev/) |
💻 [GitHub](https://github.com/Diogooliveira10)

---

## 🧠 Final Notes

This project demonstrates:

- Deep understanding of the ReAct pattern at the implementation level, not just the usage level
- Ability to build agent infrastructure without framework abstractions — making the architecture explicit and inspectable
- Practical experience combining LLM reasoning with deterministic Python tool execution
- Clean, readable code that reflects production habits: separation of concerns, configurable limits, and explicit error handling

> 🚀 Implementing an agent from scratch — rather than wiring together pre-built components — is one of the best ways to truly understand how LLM-powered systems think and act. That was the intent here, and it shows in every line.

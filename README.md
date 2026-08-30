# Research Pipeline with LangGraph

A multi-agent research assistant built with LangGraph. Give it a topic and it will:

1. Research it
2. Write a clear explanation
3. Review that explanation for problems
4. Produce a corrected final answer

```
START → Research Agent → Writer Agent → Reviewer Agent → Finalizer → END
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Requirements

- [Ollama](https://ollama.com) running locally
- Pull the model: `ollama pull qwen3.5:4b`

## Run

```bash
python main.py
```

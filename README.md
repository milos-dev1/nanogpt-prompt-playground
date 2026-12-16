# NanoGPT Prompt Engineering Playground

A small, hands-on project for learning how to communicate with Large Language Models (LLMs) through prompts.

The project uses **NanoGPT** as its model provider. It is designed for education: each feature introduces one concept and keeps the implementation easy to read.

## What you will learn

- System and user messages
- Prompt structure and reusable templates
- Temperature and output length
- Zero-shot, one-shot, and few-shot prompting
- Asking for structured JSON output
- Comparing prompt variations
- Basic prompt evaluation

## Planned application

A simple web playground will let you edit a system prompt and user prompt, choose model settings, run the model, and compare outputs.

## Technology

- Python 3.11+
- NanoGPT chat-completions API
- FastAPI
- Plain HTML, CSS, and JavaScript
- Pytest

We use the OpenAI-compatible API format only as an HTTP interface. Requests go to NanoGPT's API endpoint; this project does not require an OpenAI account.

## Quick start

```bash
git clone https://github.com/milos-dev1/nanogpt-prompt-playground.git
cd nanogpt-prompt-playground
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Add your NanoGPT API key and a model ID available in your NanoGPT account to `.env`.

Run the application:

```bash
uvicorn app.main:app --reload
```

Open http://localhost:8000.

## Learning-first design

We intentionally avoid databases, background workers, vector stores, and complex deployment infrastructure. The goal is to understand prompts and model behavior, not to build a production platform.

Read the textbook: [Chapter 1 — Concepts](docs/chapter-1-concepts.md) and [Chapter 2 — Build it step by step, with GitHub commits](docs/chapter-2-build-guide.md).

## Safety

Never commit your `.env` file or API key. Treat model output as untrusted text; do not execute generated code.

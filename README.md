# NanoGPT Prompt Engineering Playground

A small, hands-on project for learning how to communicate with Large Language Models (LLMs) through prompts.

The project uses **NanoGPT** as its model provider. It is designed for education: each feature introduces one concept and keeps the implementation easy to read.

## What you will learn

- System and user messages
- Prompt structure and reusable templates
- Zero-shot, one-shot, and few-shot prompting
- Temperature and output length
- Comparing two prompt versions with the same model settings
- Basic repeatable prompt evaluation using keyword coverage
- Why a simple score is not the same as factual correctness

## Features

1. **Prompt playground:** edit system/user messages and generation settings.
2. **Prompt examples:** choose zero-shot, one-shot, or few-shot and see examples inserted as user/assistant message pairs.
3. **Side-by-side comparison:** run two system prompts against the same question and settings.
4. **Evaluation exercise:** run three repeatable questions and inspect expected-keyword coverage.

The evaluation score is intentionally simple and transparent. It checks whether expected words appear in the response. It does not measure truth, reasoning, or overall answer quality; review the answers yourself.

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

Run tests:

```bash
pytest -q
```

## API endpoints

- `GET /` — web interface
- `GET /health` — health check
- `POST /api/complete` — one prompt completion, with optional examples
- `POST /api/compare` — compare two prompt versions
- `POST /api/evaluate` — run a small keyword-coverage evaluation set

## Learning-first design

We intentionally avoid databases, background workers, vector stores, and complex deployment infrastructure. The goal is to understand prompts and model behavior, not to build a production platform.

Read the textbook: [Chapter 1 — Concepts](docs/chapter-1-concepts.md) and [Chapter 2 — Build it step by step, with GitHub commits](docs/chapter-2-build-guide.md).

## Safety

Never commit your `.env` file or API key. Treat model output as untrusted text; do not execute generated code.

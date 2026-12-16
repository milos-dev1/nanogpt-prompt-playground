# Chapter 2 — Build the NanoGPT Prompt Playground

This chapter follows the repository's implementation in commit-sized steps. Each commit introduces one idea. Open the linked commit to inspect the exact code change.

Repository: https://github.com/milos-dev1/nanogpt-prompt-playground

## Step 1 — Define the learning project

Commit: [4ec30fc](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/4ec30fc248fabb35d9e377262d22f1f045d226a6)

The README describes the goal: a small playground where learners can change prompts and observe model behavior. The project intentionally avoids databases, background jobs, and agent frameworks.

## Step 2 — Keep generated and secret files out of Git

Commit: [0a12db1](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/0a12db1c171b6bb841ac5b79cdda2df31cee0e53)

The .gitignore excludes virtual environments, caches, and .env. API keys must never be committed.

## Step 3 — Add provider configuration

Commit: [077c46f](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/077c46f177acd838a6c599556cc469d573f5e8cc)

.env.example documents the NanoGPT key, API base URL, and model ID. Copy it to .env locally and fill in your own credentials.

## Step 4 — Add dependencies

Commit: [2f1a3d4](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/2f1a3d4c6201b6eb5d0144013ba2e85f3d4b9ff4)

FastAPI serves HTTP endpoints, Uvicorn runs the server, HTTPX sends asynchronous requests, Pydantic Settings reads configuration, and Pytest runs tests.

## Step 5 — Draw the architecture

Commit: [82dcccb](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/82dcccb82c8073f600dbd98b2a978d7096d2bc85)

The browser talks to FastAPI. FastAPI calls a prompt builder and NanoGPT client. Separating responsibilities makes each part easier to understand and test.

## Step 6 — Create the Python package and settings

Commits:
- [1936ed7](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/1936ed7f409d4aada04118a7cae25b4bb74acb8d)
- [2461999](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/24619994d01b70c6badc7e28aedb6a83fbc3a04e)

The app package makes imports consistent. Settings are read from environment variables, so secrets stay outside source code.

## Step 7 — Define the API contract

Commit: [d435cba](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/d435cba678628a2774b3c465e4b3fcdd16c7e1ac)

Pydantic models validate incoming prompts and constrain temperature and maximum output tokens. This protects the endpoint from unreasonable values.

## Step 8 — Build chat messages

Commit: [2e74544](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/2e745449c7a2c0ad0b3fcfee8698b2a96e54e01f)

The prompt builder creates the ordered system and user messages. Notice that it contains no HTTP code and can be tested independently.

## Step 9 — Connect to NanoGPT

Commit: [e64e77e](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/e64e77eb29358daff956f1b5f667d1ba6f38c060)

The client sends a chat-completions request to the configured NanoGPT base URL. The API key is sent in the Authorization header. The model ID is configurable because available model names can change.

The project uses the OpenAI-compatible request format, but the configured host is NanoGPT.

## Step 10 — Create the FastAPI application

Commit: [ee673ef](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/ee673ef5a6594c7fb5ad718662115c2b72f40bb0)

The root route serves the page, /health checks that the app is running, and /api/complete validates the request and calls NanoGPT.

## Step 11 — Build the browser interface

Commits:
- [5790958](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/5790958403590f4d56802671b148080745566799)
- [e482cea](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/e482cea7ca1c49d9b1ac108f06ca1a0439d2193b)
- [a11ac8a](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/a11ac8a00b6b2a2a09b1c5431f7b93777703df30)

HTML defines the controls, CSS styles the page, and JavaScript sends a fetch request and displays the response. The API key remains on the server.

## Step 12 — Add tests

Commits:
- [dfcfe19](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/dfcfe194e940107cb56ba717a2e89771194a7db8)
- [0a42ae4](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/0a42ae48933e9c0dd69aca2aeb17524397163547)
- [c708b1b](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/c708b1b3aa6fbb378a828c1db971c739438a1163)
- [schema tests](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/REPLACE_SCHEMA_COMMIT)
- [API tests](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/REPLACE_API_COMMIT)

Tests cover prompt construction, input validation, the health route, and page delivery. They do not require a live NanoGPT API key.

## Run the application

```bash
git clone https://github.com/milos-dev1/nanogpt-prompt-playground.git
cd nanogpt-prompt-playground
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Edit .env with your NanoGPT API key and a model ID enabled in your account. Then run:

```bash
uvicorn app.main:app --reload
```

Open http://localhost:8000. Check http://localhost:8000/health for the health response.

Run tests with:

```bash
pytest -q
```

## Experiment ideas

- Keep the question fixed and vary the system prompt.
- Keep prompts fixed and vary temperature.
- Ask for a short answer, then a detailed answer.
- Add one example, then two examples, and compare.
- Request JSON and validate it with Python's json module.

## What this project does not teach yet

This first project does not implement retrieval, memory, tool calling, or autonomous agents. Those are natural next lessons, but should be introduced as separate projects so each concept remains clear.

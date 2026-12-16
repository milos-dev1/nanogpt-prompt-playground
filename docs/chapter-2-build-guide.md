# Chapter 2 — Build the NanoGPT Prompt Playground

This chapter follows the repository's implementation in commit-sized steps. Each commit introduces one idea. Open the linked commit to inspect the exact code change.

Repository: https://github.com/milos-dev1/nanogpt-prompt-playground

## Part A — Build the original playground

The original steps created the FastAPI application, NanoGPT client, browser interface, and initial tests. See the earlier commits in the repository history:

- [Project goals](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/4ec30fc248fabb35d9e377262d22f1f045d226a6)
- [Provider configuration](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/077c46f177acd838a6c599556cc469d573f5e8cc)
- [Architecture](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/82dcccb82c8073f600dbd98b2a978d7096d2bc85)
- [Prompt schemas](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/d435cba678628a2774b3c465e4b3fcdd16c7e1ac)
- [Prompt builder](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/2e745449c7a2c0ad0b3fcfee8698b2a96e54e01f)
- [NanoGPT client](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/e64e77eb29358daff956f1b5f667d1ba6f38c060)
- [FastAPI application](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/ee673ef5a6594c7fb5ad718662115c2b72f40bb0)
- [Browser interface](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/a11ac8a00b6b2a2a09b1c5431f7b93777703df30)
- [Initial tests](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/09043a6)

## Part B — Add zero-shot, one-shot, and few-shot examples

### Step 1 — Represent examples as data

Commit: [51ada66](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/51ada66a86d62b10be21c4681f9add5c1f1c2f15)

An `ExamplePair` contains an input and its expected output. The request schema accepts a small list of examples and validates their size. A limit keeps the learning demo simple and avoids accidentally sending a very large prompt.

### Step 2 — Turn examples into chat messages

Commit: [52fea10](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/52fea1078ea8e9959c1e46de183a6d99c0018eb5)

The prompt builder inserts each example as a user message followed by an assistant message. The current question is added last. This is the central idea behind one-shot and few-shot prompting.

### Step 3 — Test the message order

Commit: [ee89ea9](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/ee89ea91fc4a5494e5ad51c54321c455bd5b6b8b)

The test checks that the example appears before the current question and that the roles are in the correct order.

## Part C — Compare two prompts

### Step 4 — Add comparison request and response models

Commit: [13b819f](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/13b819f07424d5ae6768f885e83f8ebf981cc351)

The comparison schema stores two system prompts and one shared question, plus shared generation settings.

### Step 5 — Create the comparison endpoint

Commit: [5c59fc8](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/5c59fc8aa6e305ba28ef1c3068d3f53015504fd0)

The endpoint sends two requests sequentially using the same model, temperature, and maximum output length. Sequential calls are easier to understand than adding concurrency. The two responses are returned separately.

### Step 6 — Add comparison controls to the page

Commit: [09eca52](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/09eca526e433f57b2613de0b4659eaa560bd100d)

The page now has an alternative system prompt field and two response panels.

### Step 7 — Connect the browser controls

Commit: [853bdb9](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/853bdb90ec48152fd6ff2f7ab2b31a1cefe4c766)

JavaScript sends the shared question and settings to the comparison endpoint, then displays both answers and usage information.

### Step 8 — Style the new panels

Commit: [c01f1e9](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/c01f1e9abbec72e3279e842a4b5612f3fe24284d)

The comparison panels use a responsive layout that becomes one column on smaller screens.

## Part D — Add a simple evaluation exercise

### Step 9 — Define evaluation data

Commit: [13b819f](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/13b819f07424d5ae6768f885e83f8ebf981cc351)

Evaluation cases contain a question and a short list of expected keywords. The API returns the answer, matched words, missing words, and a score for each case.

### Step 10 — Run the evaluation set

Commit: [5c59fc8](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/5c59fc8aa6e305ba28ef1c3068d3f53015504fd0)

The endpoint runs each case with the same model and generation settings. The score is the fraction of expected keywords found in the answer.

Important: keyword coverage is not factual evaluation. A wrong answer may contain the expected words, so learners should read and assess the answer themselves.

### Step 11 — Add the evaluation dashboard

Commit: [853bdb9](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/853bdb90ec48152fd6ff2f7ab2b31a1cefe4c766)

The browser sends three fixed science questions and displays the average keyword coverage, each answer, and the matched/missing keywords.

## Part E — Test and document the finished project

### Step 12 — Test the new endpoints

Commit: [ecac1ba](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/ecac1ba1203c42127f4dc5b521f4cad49cce8491)

The API tests replace the real NanoGPT client with a small fake client. This verifies the comparison and evaluation logic without requiring an API key or spending API credits.

### Step 13 — Test example validation

Commit: [9c4a3a4](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/9c4a3a4343071b686e4d4017e07908c94ca64d78)

The schema tests verify that examples are accepted and that too many examples are rejected.

### Step 14 — Update project documentation

Commits:
- [README feature overview](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/98f50c7193f1be2319067244a5fb0ec79ac64d9c)
- [Architecture update](https://github.com/milos-dev1/nanogpt-prompt-playground/commit/35e094fb5828196dbda1570b03d9bce785967032)

## Run the application

```bash
git clone https://github.com/milos-dev1/nanogpt-prompt-playground.git
cd nanogpt-prompt-playground
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` with your NanoGPT API key and a model ID enabled in your account. Then run:

```bash
uvicorn app.main:app --reload
```

Open http://localhost:8000. Run tests with:

```bash
pytest -q
```

## Suggested experiments

1. Compare zero-shot and few-shot answers to the same classification question.
2. Compare a detailed system prompt with a concise one.
3. Change temperature while keeping the prompt fixed.
4. Run the evaluation set with two different system prompts.
5. Read the answers and identify cases where keyword coverage gives a misleading score.

## What comes next?

The next separate project is a simple NanoGPT tool-calling assistant. It will teach how an LLM can request a tool, how Python executes that tool, and how the result is returned to the model.

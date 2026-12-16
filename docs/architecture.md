# Project Architecture

The playground uses a small request-response design. Each feature is a separate endpoint so the learning flow remains visible.

```text
Browser interface
  |-- /api/complete --> build messages --> NanoGPT
  |-- /api/compare --> prompt A --> NanoGPT
  |                    prompt B --> NanoGPT
  |-- /api/evaluate --> repeatable questions --> NanoGPT
  |
  v
Display answers, usage, and keyword coverage
```

## Main responsibilities

- **Browser UI:** collects prompts, examples, settings, and displays results.
- **FastAPI:** validates requests and exposes the three learning endpoints.
- **Prompt builder:** converts system instructions, examples, and the current question into ordered chat messages.
- **NanoGPT client:** sends HTTP requests and normalizes provider responses.

## Prompt techniques

- Zero-shot sends no examples.
- One-shot sends one user/assistant example pair before the current question.
- Few-shot sends multiple example pairs before the current question.

## Comparison

The comparison endpoint sends two requests sequentially using the same selected model, temperature, and output limit. The system prompt is the variable being tested. Sequential requests keep the example easy to follow and avoid introducing concurrency concepts.

## Evaluation

The evaluation endpoint runs a small list of questions. It checks whether expected keywords appear in each answer and reports the fraction found. This is a teaching exercise, not a reliable measure of correctness. A response can include all keywords and still be wrong.

## Deliberate limitations

No database, login, conversation memory, agent loop, tool execution, or automatic factual judge is included. Those topics belong in separate projects.

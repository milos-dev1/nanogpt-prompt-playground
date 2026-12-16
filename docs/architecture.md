# Project Architecture

The first version follows a deliberately small request-response design.

```text
Browser
  |
  | HTTP
  v
FastAPI route
  |
  v
Prompt service
  |
  | messages + model settings
  v
NanoGPT API
  |
  | assistant response + usage metadata
  v
FastAPI JSON response
  |
  v
Browser displays result
```

## Main responsibilities

- **Browser UI:** lets a learner edit messages and model parameters.
- **FastAPI:** validates requests and serves the page/API.
- **Prompt service:** converts the learner's inputs into chat-completion messages.
- **NanoGPT client:** sends an HTTP request to NanoGPT and normalizes the response.

## Why separate these pieces?

The route should handle HTTP, not know the details of the provider API. The provider client should handle HTTP communication, while the prompt service should contain the educational concepts.

## Deliberate limitations

The first version has no login, database, conversation memory, agent loop, or tool execution. These topics can be added as separate lessons later.

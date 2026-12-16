"""Minimal asynchronous client for NanoGPT's chat-completions API."""

import httpx


class NanoGPTError(RuntimeError):
    """Raised when NanoGPT cannot complete a request."""


class NanoGPTClient:
    def __init__(self, api_key: str, base_url: str, timeout: float = 60.0):
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    async def complete(
        self,
        *,
        model: str,
        messages: list[dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int = 500,
    ) -> dict:
        if not self.api_key:
            raise NanoGPTError("NANOGPT_API_KEY is missing. Add it to your .env file.")
        if not model:
            raise NanoGPTError("No model selected. Set NANOGPT_MODEL in your .env file.")

        url = f"{self.base_url}/chat/completions"
        headers = {"Authorization": f"Bearer {self.api_key}"}
        payload = {
            "model": model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.post(url, headers=headers, json=payload)
                response.raise_for_status()
                data = response.json()
        except httpx.HTTPStatusError as exc:
            raise NanoGPTError(f"NanoGPT returned HTTP {exc.response.status_code}.") from exc
        except httpx.RequestError as exc:
            raise NanoGPTError("Could not connect to NanoGPT. Check your network and API URL.") from exc
        except ValueError as exc:
            raise NanoGPTError("NanoGPT returned an invalid JSON response.") from exc

        try:
            choice = data["choices"][0]
            answer = choice["message"]["content"]
        except (KeyError, IndexError, TypeError) as exc:
            raise NanoGPTError("NanoGPT response did not contain a chat completion.") from exc

        usage = data.get("usage") or {}
        return {
            "model": data.get("model", model),
            "answer": answer if isinstance(answer, str) else str(answer),
            "prompt_tokens": usage.get("prompt_tokens"),
            "completion_tokens": usage.get("completion_tokens"),
        }

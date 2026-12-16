"""FastAPI entry point for the learning playground."""

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from app.clients.nanogpt import NanoGPTClient, NanoGPTError
from app.config import get_settings
from app.schemas import PromptRequest, PromptResponse
from app.services.prompt_builder import build_messages

BASE_DIR = Path(__file__).resolve().parent
app = FastAPI(title="NanoGPT Prompt Engineering Playground")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


@app.get("/", response_class=HTMLResponse)
async def home():
    return (BASE_DIR / "templates" / "index.html").read_text(encoding="utf-8")


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/api/complete", response_model=PromptResponse)
async def complete_prompt(request: PromptRequest):
    settings = get_settings()
    client = NanoGPTClient(settings.nanogpt_api_key, settings.nanogpt_base_url)
    model = request.model or settings.nanogpt_model
    messages = build_messages(request.system_prompt, request.user_prompt)
    try:
        result = await client.complete(
            model=model,
            messages=messages,
            temperature=request.temperature,
            max_tokens=request.max_tokens,
        )
    except NanoGPTError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    return PromptResponse(**result)

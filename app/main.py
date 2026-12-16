"""FastAPI entry point for the learning playground."""

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from app.clients.nanogpt import NanoGPTClient, NanoGPTError
from app.config import get_settings
from app.schemas import (
    ComparisonRequest, ComparisonResponse, EvaluationRequest, EvaluationResponse,
    EvaluationResult, PromptRequest, PromptResponse,
)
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


def make_client():
    settings = get_settings()
    return settings, NanoGPTClient(settings.nanogpt_api_key, settings.nanogpt_base_url)


@app.post("/api/complete", response_model=PromptResponse)
async def complete_prompt(request: PromptRequest):
    settings, client = make_client()
    model = request.model or settings.nanogpt_model
    try:
        result = await client.complete(
            model=model,
            messages=build_messages(request.system_prompt, request.user_prompt, request.examples),
            temperature=request.temperature,
            max_tokens=request.max_tokens,
        )
    except NanoGPTError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    return PromptResponse(**result)


@app.post("/api/compare", response_model=ComparisonResponse)
async def compare_prompts(request: ComparisonRequest):
    """Run two prompt versions with the same model settings."""
    settings, client = make_client()
    model = request.model or settings.nanogpt_model
    second_user_prompt = request.alternative_user_prompt or request.user_prompt
    try:
        first = await client.complete(
            model=model,
            messages=build_messages(request.system_prompt, request.user_prompt),
            temperature=request.temperature,
            max_tokens=request.max_tokens,
        )
        second = await client.complete(
            model=model,
            messages=build_messages(request.alternative_system_prompt, second_user_prompt),
            temperature=request.temperature,
            max_tokens=request.max_tokens,
        )
    except NanoGPTError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    return ComparisonResponse(
        model=model, first=PromptResponse(**first), second=PromptResponse(**second)
    )


@app.post("/api/evaluate", response_model=EvaluationResponse)
async def evaluate_prompts(request: EvaluationRequest):
    """Run a small repeatable keyword-coverage exercise (not a truth checker)."""
    settings, client = make_client()
    model = request.model or settings.nanogpt_model
    results = []
    try:
        for case in request.cases:
            answer_data = await client.complete(
                model=model,
                messages=build_messages(request.system_prompt, case.question),
                temperature=request.temperature,
                max_tokens=request.max_tokens,
            )
            answer = answer_data["answer"]
            lowered = answer.casefold()
            matched = [word for word in case.expected_keywords if word.casefold() in lowered]
            missing = [word for word in case.expected_keywords if word.casefold() not in lowered]
            score = len(matched) / len(case.expected_keywords)
            results.append(EvaluationResult(
                question=case.question, answer=answer, matched_keywords=matched,
                missing_keywords=missing, score=score,
            ))
    except NanoGPTError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    average = sum(item.score for item in results) / len(results)
    return EvaluationResponse(model=model, results=results, average_score=average)

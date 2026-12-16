"""Request and response models for the playground API."""

from pydantic import BaseModel, Field


class PromptRequest(BaseModel):
    system_prompt: str = Field(default="You are a helpful assistant.", max_length=8000)
    user_prompt: str = Field(min_length=1, max_length=12000)
    temperature: float = Field(default=0.7, ge=0, le=2)
    max_tokens: int = Field(default=500, ge=1, le=4000)
    model: str | None = None


class PromptResponse(BaseModel):
    model: str
    answer: str
    prompt_tokens: int | None = None
    completion_tokens: int | None = None

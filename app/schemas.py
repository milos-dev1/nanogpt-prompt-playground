"""Request and response models for the learning playground."""

from pydantic import BaseModel, Field, field_validator


class ExamplePair(BaseModel):
    input: str = Field(min_length=1, max_length=2000)
    output: str = Field(min_length=1, max_length=2000)


class PromptRequest(BaseModel):
    system_prompt: str = Field(default="You are a helpful assistant.", max_length=8000)
    user_prompt: str = Field(min_length=1, max_length=12000)
    temperature: float = Field(default=0.7, ge=0, le=2)
    max_tokens: int = Field(default=500, ge=1, le=4000)
    model: str | None = None
    examples: list[ExamplePair] = Field(default_factory=list, max_length=5)

    @field_validator("user_prompt")
    @classmethod
    def user_prompt_must_contain_text(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("User prompt cannot be blank.")
        return value


class PromptResponse(BaseModel):
    model: str
    answer: str
    prompt_tokens: int | None = None
    completion_tokens: int | None = None


class ComparisonRequest(BaseModel):
    system_prompt: str = Field(default="You are a helpful assistant.", max_length=8000)
    user_prompt: str = Field(min_length=1, max_length=12000)
    alternative_system_prompt: str = Field(default="You are a concise assistant.", max_length=8000)
    alternative_user_prompt: str | None = Field(default=None, max_length=12000)
    temperature: float = Field(default=0.7, ge=0, le=2)
    max_tokens: int = Field(default=500, ge=1, le=4000)
    model: str | None = None

    @field_validator("user_prompt")
    @classmethod
    def prompt_must_contain_text(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("User prompt cannot be blank.")
        return value

    @field_validator("alternative_user_prompt")
    @classmethod
    def alternative_prompt_must_contain_text(cls, value: str | None) -> str | None:
        if value is not None and not value.strip():
            raise ValueError("Alternative prompt cannot be blank.")
        return value


class ComparisonResponse(BaseModel):
    model: str
    first: PromptResponse
    second: PromptResponse


class EvaluationCase(BaseModel):
    question: str = Field(min_length=1, max_length=2000)
    expected_keywords: list[str] = Field(min_length=1, max_length=10)


class EvaluationRequest(BaseModel):
    system_prompt: str = Field(default="You are a helpful assistant.", max_length=8000)
    temperature: float = Field(default=0.2, ge=0, le=2)
    max_tokens: int = Field(default=300, ge=1, le=2000)
    model: str | None = None
    cases: list[EvaluationCase] = Field(min_length=1, max_length=10)


class EvaluationResult(BaseModel):
    question: str
    answer: str
    matched_keywords: list[str]
    missing_keywords: list[str]
    score: float


class EvaluationResponse(BaseModel):
    model: str
    results: list[EvaluationResult]
    average_score: float

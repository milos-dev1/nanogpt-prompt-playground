import pytest
from pydantic import ValidationError

from app.schemas import ExamplePair, PromptRequest


def test_accepts_valid_prompt_settings():
    request = PromptRequest(user_prompt="Explain tokens", temperature=0.4, max_tokens=250)
    assert request.temperature == 0.4
    assert request.max_tokens == 250


@pytest.mark.parametrize("temperature", [-0.1, 2.1])
def test_rejects_temperature_outside_supported_range(temperature):
    with pytest.raises(ValidationError):
        PromptRequest(user_prompt="Hello", temperature=temperature)


def test_rejects_empty_user_prompt():
    with pytest.raises(ValidationError):
        PromptRequest(user_prompt=" ")


def test_accepts_one_shot_example():
    request = PromptRequest(
        user_prompt="Classify this",
        examples=[ExamplePair(input="Great!", output="positive")],
    )
    assert len(request.examples) == 1


def test_rejects_more_than_five_examples():
    examples = [ExamplePair(input=f"input {i}", output=f"output {i}") for i in range(6)]
    with pytest.raises(ValidationError):
        PromptRequest(user_prompt="Classify this", examples=examples)

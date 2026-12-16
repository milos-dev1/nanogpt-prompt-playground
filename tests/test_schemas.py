import pytest
from pydantic import ValidationError

from app.schemas import PromptRequest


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

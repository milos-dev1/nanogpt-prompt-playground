from app.schemas import ExamplePair
from app.services.prompt_builder import build_messages


def test_builds_system_and_user_messages_in_order():
    assert build_messages(" Be helpful ", " Explain AI ") == [
        {"role": "system", "content": "Be helpful"},
        {"role": "user", "content": "Explain AI"},
    ]


def test_omits_empty_system_prompt():
    assert build_messages("  ", "Hello") == [{"role": "user", "content": "Hello"}]


def test_adds_one_shot_example_before_current_question():
    messages = build_messages(
        "Classify sentiment.",
        "This is wonderful.",
        [ExamplePair(input="I hate this.", output="negative")],
    )
    assert messages == [
        {"role": "system", "content": "Classify sentiment."},
        {"role": "user", "content": "I hate this."},
        {"role": "assistant", "content": "negative"},
        {"role": "user", "content": "This is wonderful."},
    ]

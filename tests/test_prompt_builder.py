from app.services.prompt_builder import build_messages


def test_builds_system_and_user_messages_in_order():
    assert build_messages(" Be helpful ", " Explain AI ") == [
        {"role": "system", "content": "Be helpful"},
        {"role": "user", "content": "Explain AI"},
    ]


def test_omits_empty_system_prompt():
    assert build_messages("  ", "Hello") == [{"role": "user", "content": "Hello"}]

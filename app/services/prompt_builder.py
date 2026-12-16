"""Build chat messages from prompt fields and optional examples."""

from app.schemas import ExamplePair


def build_messages(
    system_prompt: str, user_prompt: str, examples: list[ExamplePair] | None = None
) -> list[dict[str, str]]:
    """Build system, example, and current-user messages in chat order."""
    messages: list[dict[str, str]] = []
    if system_prompt.strip():
        messages.append({"role": "system", "content": system_prompt.strip()})
    for example in examples or []:
        messages.append({"role": "user", "content": example.input.strip()})
        messages.append({"role": "assistant", "content": example.output.strip()})
    messages.append({"role": "user", "content": user_prompt.strip()})
    return messages

"""Build chat messages from the learner's prompt fields."""


def build_messages(system_prompt: str, user_prompt: str) -> list[dict[str, str]]:
    """Return the two standard chat roles in the order expected by an LLM."""
    messages = []
    if system_prompt.strip():
        messages.append({"role": "system", "content": system_prompt.strip()})
    messages.append({"role": "user", "content": user_prompt.strip()})
    return messages

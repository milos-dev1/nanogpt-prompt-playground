from fastapi.testclient import TestClient

import app.main as main_module
from app.main import app

client = TestClient(app)


class FakeNanoGPTClient:
    async def complete(self, *, model, messages, temperature, max_tokens):
        last_message = messages[-1]["content"]
        return {
            "model": model,
            "answer": "A helpful answer about water vapor, gravity, Earth, sunlight and water. " + last_message,
            "prompt_tokens": 12,
            "completion_tokens": 18,
        }


def fake_provider(monkeypatch):
    class Settings:
        nanogpt_model = "test-model"
    monkeypatch.setattr(
        main_module, "make_client", lambda: (Settings(), FakeNanoGPTClient())
    )


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_homepage_is_available():
    response = client.get("/")
    assert response.status_code == 200
    assert "NanoGPT Prompt Engineering Playground" in response.text


def test_compare_endpoint_uses_same_model_settings(monkeypatch):
    fake_provider(monkeypatch)
    response = client.post("/api/compare", json={
        "user_prompt": "Explain gravity",
        "system_prompt": "Be detailed",
        "alternative_system_prompt": "Be concise",
        "temperature": 0.3,
        "max_tokens": 200,
    })
    assert response.status_code == 200
    data = response.json()
    assert data["model"] == "test-model"
    assert data["first"]["answer"]
    assert data["second"]["answer"]


def test_evaluation_endpoint_returns_keyword_coverage(monkeypatch):
    fake_provider(monkeypatch)
    response = client.post("/api/evaluate", json={
        "cases": [
            {"question": "What is evaporation?", "expected_keywords": ["water", "vapor"]},
            {"question": "What pulls objects down?", "expected_keywords": ["gravity", "Earth"]},
        ]
    })
    assert response.status_code == 200
    data = response.json()
    assert len(data["results"]) == 2
    assert data["average_score"] == 1.0

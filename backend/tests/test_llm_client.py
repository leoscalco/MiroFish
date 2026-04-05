import pytest

from app.utils.llm_client import LLMClient


def test_chat_json_repairs_non_json_output(monkeypatch):
    client = object.__new__(LLMClient)
    responses = iter(
        [
            "## Entidades\n\n1. Governo\n2. Empresa",
            '{"entity_types":[{"name":"Government","description":"State actor","attributes":[],"examples":["Brasil"]}],"edge_types":[],"analysis_summary":"ok"}',
        ]
    )

    def fake_chat(self, messages, temperature=0.3, max_tokens=4096, response_format=None):
        return next(responses)

    monkeypatch.setattr(LLMClient, "chat", fake_chat)

    payload = client.chat_json(
        messages=[{"role": "user", "content": "return json"}],
        temperature=0.3,
        max_tokens=512,
    )

    assert payload["analysis_summary"] == "ok"
    assert payload["entity_types"][0]["name"] == "Government"


def test_chat_json_raises_after_failed_repair(monkeypatch):
    client = object.__new__(LLMClient)
    responses = iter(
        [
            "not json",
            "still not json",
        ]
    )

    def fake_chat(self, messages, temperature=0.3, max_tokens=4096, response_format=None):
        return next(responses)

    monkeypatch.setattr(LLMClient, "chat", fake_chat)

    with pytest.raises(ValueError):
        client.chat_json(
            messages=[{"role": "user", "content": "return json"}],
            temperature=0.3,
            max_tokens=512,
        )

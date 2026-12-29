import pytest
from fastapi.testclient import TestClient

import main
from llm import parse_reply, verify_quotes

client = TestClient(main.app)


@pytest.fixture(autouse=True)
def no_key(monkeypatch):
    monkeypatch.delenv("LLM_API_KEY", raising=False)


def test_health():
    assert client.get("/health").json() == {"status": "ok", "ai_configured": False}


def test_rules_mode():
    r = client.post("/analyse", json={"request": "I need a modern website for students."})
    assert r.status_code == 200 and r.headers["X-Analysis-Mode"] == "rules"
    data = r.json()
    assert {i["title"] for i in data["confirmed"]} == {"Target users", "Platform"}
    assert data["unclear"] and data["questions"]


def test_blank_rejected():
    assert client.post("/analyse", json={"request": "    "}).status_code == 422


def test_ai_failure_falls_back(monkeypatch):
    async def boom(_):
        raise RuntimeError("provider down")
    monkeypatch.setenv("LLM_API_KEY", "test")
    monkeypatch.setattr(main, "analyse_with_llm", boom)
    r = client.post("/analyse", json={"request": "Build a booking app"})
    assert r.status_code == 200 and r.headers["X-Analysis-Mode"] == "rules"


def test_invented_quote_is_not_confirmed():
    brief = parse_reply('{"confirmed":[{"title":"Payments","detail":"UPI","quote":"add UPI"}],'
                        '"unclear":[],"missing":[],"questions":[]}')
    brief = verify_quotes(brief, "Build a shop website")
    assert not brief.confirmed and brief.unclear[0].title == "Payments"

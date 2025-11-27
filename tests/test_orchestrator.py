from orchestrator import agentic_planner
from subagents import llm_agent as llm


def test_orchestrator_singapore(monkeypatch):
    monkeypatch.setattr(llm, "is_available", lambda: True)
    monkeypatch.setattr(llm, "llm_agent", lambda prompt: "Your Singapore travel plan: Shopping & Clothes - Orchard Road")
    reply = agentic_planner("I want to travel to Singapore")
    assert "Singapore travel plan" in reply or "Shopping & Clothes" in reply


def test_orchestrator_no_llm(monkeypatch):
    monkeypatch.setattr(llm, "is_available", lambda: False)
    # When LLM not available, orchestrator returns a helpful message
    reply = agentic_planner("I want to travel to Tokyo")
    assert "enable the LLM" in reply or "LLM unavailable" in reply

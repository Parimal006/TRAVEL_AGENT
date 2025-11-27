from subagents.shopping import shopping_agent
from subagents.food import food_agent
from subagents.restaurants import restaurant_agent
from subagents.attractions import attractions_agent
from subagents import llm_agent as llm


def test_shopping_singapore(monkeypatch):
    monkeypatch.setattr(llm, "is_available", lambda: True)
    monkeypatch.setattr(llm, "llm_agent", lambda prompt: "Top places to buy clothing: Orchard Road, Covent Garden")
    r = shopping_agent("singapore")
    assert isinstance(r, dict)
    assert "Orchard" in r["text"]


def test_shopping_tokyo(monkeypatch):
    monkeypatch.setattr(llm, "is_available", lambda: True)
    monkeypatch.setattr(llm, "llm_agent", lambda prompt: "Top shopping: Shibuya, Harajuku")
    r = shopping_agent("tokyo")
    assert isinstance(r, dict)
    assert "Shibuya" in r["text"]


def test_food_singapore(monkeypatch):
    monkeypatch.setattr(llm, "is_available", lambda: True)
    monkeypatch.setattr(llm, "llm_agent", lambda prompt: "Famous food spots: Maxwell Food Centre, Lau Pa Sat")
    r = food_agent("singapore")
    assert "Maxwell" in r["text"]


def test_restaurants_singapore(monkeypatch):
    monkeypatch.setattr(llm, "is_available", lambda: True)
    monkeypatch.setattr(llm, "llm_agent", lambda prompt: "Top restaurants: Din Tai Fung, Jumbo Seafood")
    r = restaurant_agent("singapore")
    assert "Din Tai Fung" in r["text"]


def test_attractions_singapore(monkeypatch):
    monkeypatch.setattr(llm, "is_available", lambda: True)
    monkeypatch.setattr(llm, "llm_agent", lambda prompt: "Famous attractions: Marina Bay Sands, Gardens by the Bay")
    r = attractions_agent("singapore")
    assert "Marina Bay Sands" in r["text"]

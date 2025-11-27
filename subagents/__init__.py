"""Subagents package for the multi-agent travel planner.

Each module implements a function that returns structured results or a string description.
"""

from .shopping import shopping_agent
from .food import food_agent
from .restaurants import restaurant_agent
from .attractions import attractions_agent
from . import llm_agent

__all__ = [
    "shopping_agent",
    "food_agent",
    "restaurant_agent",
    "attractions_agent",
    "llm_agent",
]

"""Compatibility wrapper: top-level agent entrypoint.

This file keeps the public API `agentic_planner(query)` which delegates to the
new `orchestrator` module that coordinates smaller agents (detector, shopping,
food, restaurants, attractions, llm_agent).
"""

from orchestrator import agentic_planner

__all__ = ["agentic_planner"]

from subagents.llm_agent import llm_agent, is_available


def shopping_agent(destination: str):
    """Ask the LLM for shopping/clothing recommendations for `destination`.

    This subagent depends exclusively on the LLM and no longer uses curated
    lists stored in code.
    """
    prompt = (
        f"You are a travel assistant. Provide the top places to buy clothing "
        f"in {destination}. Return a one-line title and a short bullet list of "
        f"places."
    )
    if not is_available():
        return {
            "title": "Shopping",
            "items": [],
            "text": "LLM unavailable — enable GROQ_API_KEY to generate recommendations.",
        }
    reply = llm_agent(prompt)
    return {"title": "Shopping & Clothes", "items": [], "text": reply}

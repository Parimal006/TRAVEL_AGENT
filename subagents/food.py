from subagents.llm_agent import llm_agent, is_available


def food_agent(destination: str):
    """Query the LLM for food recommendations in `destination`.

    No curated data is used — the LLM is the single source of truth.
    """
    prompt = (
        f"You are a travel assistant. Provide a short titled list of famous "
        f"food spots and street-food areas in {destination}. Return a brief "
        f"plain-text answer with a title and bullet list."
    )
    if not is_available():
        return {
            "title": "Food",
            "items": [],
            "text": "LLM unavailable — enable GROQ_API_KEY to generate recommendations.",
        }
    reply = llm_agent(prompt)
    return {"title": "Famous Food Spots", "items": [], "text": reply}

from subagents.llm_agent import llm_agent, is_available


def restaurant_agent(destination: str):
    """Ask the LLM for top restaurants in `destination`.

    Relies solely on the LLM; when not available returns an explanatory message.
    """
    prompt = (
        f"You are a travel assistant. List the top restaurants in {destination}. "
        f"Return a short title and a bullet list of restaurant names."
    )
    if not is_available():
        return {
            "title": "Restaurants",
            "items": [],
            "text": "LLM unavailable — enable GROQ_API_KEY to generate recommendations.",
        }
    reply = llm_agent(prompt)
    return {"title": "Top Restaurants", "items": [], "text": reply}

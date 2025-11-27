from subagents.llm_agent import llm_agent, is_available


def attractions_agent(destination: str):
    """Query the LLM for attractions in `destination` and return the reply.

    This subagent no longer uses curated/hardcoded data and relies on the
    LLM. If the LLM isn't available, returns a short explanatory message.
    """
    prompt = (
        f"You are a travel assistant. Provide a short titled list of the top 5 "
        f"attractions in {destination}. Return a brief plain-text answer, with a "
        f"one-line title followed by a bullet list of attractions."
    )
    if not is_available():
        return {
            "title": "Attractions",
            "items": [],
            "text": "LLM unavailable — enable GROQ_API_KEY to generate recommendations.",
        }
    reply = llm_agent(prompt)
    return {"title": "Attractions", "items": [], "text": reply}

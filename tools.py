def get_recommendations_structured(destination: str):
    """Deprecated: structured/hardcoded recommendations are removed.

    This project now uses the LLM as the single source for recommendations.
    Keep this function for backward compatibility; it returns None so callers
    cannot rely on curated data in code.
    """
    return None


def get_singapore_recommendations():
    """Deprecated helper retained for compatibility; returns None."""
    return None


def get_generic_recommendations(destination: str) -> str:
    """Deprecated. Use the LLM (set `GROQ_API_KEY`) to generate personalized plans."""
    return "LLM unavailable — enable GROQ_API_KEY to generate a tailored itinerary."

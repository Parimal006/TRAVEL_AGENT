def build_trip_prompt(destination: str, user_query: str) -> str:
    """Construct a clear trip-planning prompt for the LLM.

    The prompt requests a concise, well-structured travel plan including:
    - One-line summary
    - Top shopping places (where to buy clothes)
    - Famous food spots and local dishes
    - Top restaurants
    - Key attractions
    - A 2-3 day sample itinerary
    - Practical tips (transport, safety, best time to visit)

    destination: the detected destination (may be empty)
    user_query: original user query to preserve context
    """
    dest = destination.title() if destination else "the destination you mentioned"
    # Request machine-readable JSON output to make downstream processing reliable.
    schema = {
        "summary": "one-line summary string",
        "shopping": ["list of 3-6 strings"],
        "food_spots": ["list of 3-6 strings"],
        "restaurants": ["list of 3-6 strings"],
        "attractions": ["list of 5 strings"],
        "itinerary": [{"day": "Day 1", "items": ["morning: ...", "afternoon: ..."]}],
        "tips": "short practical tips string"
    }

    return (
        f"You are an expert trip planner. A user asked: '{user_query}'. "
        f"Please produce a clear, practical travel plan focused on {dest}.\n\n"
        "Output requirements:\n"
        "- Return ONLY a single JSON object (no extra text) that matches this schema:\n"
        f"  {schema}\n"
        "- If you cannot provide a field, return an empty string or empty array for that field.\n"
        "- Keep arrays short and focused (3-6 items).\n"
        "- Be concise and practical so the JSON is easy to display in an app.\n\n"
        "If you must include any explanatory text, put it in the 'tips' field."
    )

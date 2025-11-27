from typing import Optional


def detect_destination(user_query: str) -> Optional[str]:
    """Very small detection function that returns the destination string if detected.

    Currently implemented with simple substring checks; can be replaced with an LLM or regex-based extractor later.
    """
    if not user_query:
        return ""
    q = user_query.lower()
    # Detect any known destination from our curated list
    for dest in ("singapore", "tokyo", "london", "new york", "paris", "mahabaleshwar", "india", "pune"):
        if dest in q:
            return dest
    # no simple detector matched
    # if a specific city name isn't present, but LLM could handle it, return None to signal unknown
    return ""

import os
import logging

_LOG = logging.getLogger(__name__)


def _get_client():
    """Lazily import groq and initialize the client if GROQ_API_KEY is present.

    Returns a client object or None.
    """
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return None
    # Do not treat placeholder values or obvious examples as a valid key in tests/dev
    lowered = api_key.lower()
    if "your" in lowered or "example" in lowered or api_key.strip() in ("<your-key>", "your_groq_key_here", "sk_live_your_real_key_here"):
        return None
    try:
        from groq import Groq
    except Exception as exc:
        _LOG.debug("Failed to import groq: %s", exc)
        return None
    try:
        return Groq(api_key=api_key)
    except Exception as exc:
        # Do not log the API key; log the exception type/message for debugging
        _LOG.warning("Groq client initialization failed: %s", exc)
        return None


def is_available() -> bool:
    return _get_client() is not None


def llm_agent(query: str) -> str:
    """Use Groq LLM to create a textual reply for the user's query.

    If Groq is not available or GROQ_API_KEY isn't set, returns None.
    """
    client = _get_client()
    if client is None:
        return None
    try:
        response = client.chat.completions.create(
            model=os.getenv("GROQ_MODEL", "groq/compound-mini"),
            messages=[{"role": "user", "content": query}],
        )

        # Response objects from different groq versions may be dict-like or
        # object-based. Handle both safely.
        try:
            choice = response.choices[0]
        except Exception:
            return None

        # message may be a dict or an object with attributes
        msg = None
        if hasattr(choice, "message"):
            msg = getattr(choice, "message")
        else:
            try:
                msg = choice["message"]
            except Exception:
                msg = None

        # extract content from dict-style or object-style message
        if isinstance(msg, dict):
            return msg.get("content") or msg.get("text")
        if msg is not None:
            # object-style: try attribute access
            content = getattr(msg, "content", None)
            if content:
                return content

        # fall back to choice.text or str(response)
        text = getattr(choice, "text", None)
        if text:
            return text
        return str(response)
    except Exception as exc:
        # Log a sanitized error for debugging without exposing sensitive data.
        _LOG.warning("LLM request failed: %s", exc)
        return None

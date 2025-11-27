import json
import re


def extract_json_object(text: str):
    """Extract the first JSON object from a text string and return parsed JSON.

    Attempts to find a balanced JSON object starting at the first '{' and parse it.
    Returns Python object on success, or None on failure.
    """
    if not text:
        return None

    # Find the first '{'
    start = text.find('{')
    if start == -1:
        return None

    # Walk the string to find matching closing '}'
    stack = []
    for i in range(start, len(text)):
        ch = text[i]
        if ch == '{':
            stack.append(i)
        elif ch == '}':
            stack.pop()
            if not stack:
                candidate = text[start:i+1]
                # Clean common markdown fences
                candidate = re.sub(r'```json\n?', '', candidate)
                candidate = re.sub(r'```', '', candidate)
                try:
                    return json.loads(candidate)
                except Exception:
                    # try a relaxed approach: replace single quotes with double
                    try:
                        candidate2 = candidate.replace("'", '"')
                        return json.loads(candidate2)
                    except Exception:
                        return None
    return None

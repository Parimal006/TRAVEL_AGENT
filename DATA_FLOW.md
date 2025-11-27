# Travel_agent — Data Flow Documentation

This document describes the end-to-end data flow for the Travel_agent project, including the components, inputs/outputs, formats, error paths, and an ASCII diagram of the pipeline. Use this as a reference for development, testing, and extending the system.

---

## High-level overview

- Entry points: `run_planner.py`, `app.py` (Streamlit) or direct import of `orchestrator.agentic_planner()`.
- Coordinator: `orchestrator.py` (detects destination, builds prompt, calls LLM, parses reply, formats result).
- Detector: `detector.py` (extracts destination string from user query).
- Subagents: `subagents/shopping.py`, `subagents/food.py`, `subagents/restaurants.py`, `subagents/attractions.py` — specialist prompts and optional category calls.
- LLM adapter: `subagents/llm_agent.py` — initializes Groq client and sends prompts.
- Prompt templates: `subagents/prompt_templates.py` — centralized builder for trip prompts (requests JSON schema).
- JSON parsing: `subagents/llm_parse.py` — extracts JSON objects from LLM replies.

---

## Files / Responsibilities

- `run_planner.py` — small runner used for CLI testing (`load_dotenv(); agentic_planner(query)`).
- `app.py` — Streamlit UI (calls orchestrator and renders output).
- `orchestrator.py` — main coordinator. Receives user query, uses `detector`, builds prompt, calls `llm_agent`, extracts JSON, formats results, falls back to generic guide.
- `detector.py` — simple rule-based destination detector.
- `subagents/llm_agent.py` — Groq adapter (reads `GROQ_API_KEY`, `GROQ_MODEL` from env); `_get_client()`, `is_available()`, `llm_agent()`.
- `subagents/prompt_templates.py` — `build_trip_prompt(destination, query)` — now requests JSON with a defined schema.
- `subagents/llm_parse.py` — `extract_json_object(text)` — safe balanced-Brace JSON extraction and parsing.
- `subagents/*.py` (shopping/food/restaurants/attractions) — build category prompts and call `llm_agent` when used.
- `tools.py` — deprecated curated data helpers; currently returns None for structured lookups.

---

## Data flow (step-by-step)

1. User enters a free-text query (UI or CLI): `query` (string).
2. Runner (`run_planner.py` or `app.py`) loads `.env` and calls `orchestrator.agentic_planner(query)`.
3. Orchestrator calls `detect_destination(query)` → `destination` (string or empty).
4. Orchestrator checks LLM availability via `subagents.llm_agent.is_available()`.
   - If LLM is available:
     - Build a structured JSON prompt: `prompt = build_trip_prompt(destination, query)`.
     - Call `subagents.llm_agent.llm_agent(prompt)` → `llm_reply` (string).
     - Parse JSON: `parsed = extract_json_object(llm_reply)`.
       - If `parsed` is a dict: format `summary`, `shopping[]`, `food_spots[]`, `restaurants[]`, `attractions[]`, `itinerary[]`, `tips` into a readable string and return.
       - If parsing fails but `llm_reply` exists: return raw `llm_reply`.
   - If LLM not available or returns None: return `_generic_starter_guide(destination)` — a helpful plain-text guide.
5. UI receives formatted text and displays to the user.

---

## Data formats and contracts

- Prompts: plain text (built by `prompt_templates.build_trip_prompt`) requesting a JSON object with keys: `summary`, `shopping`, `food_spots`, `restaurants`, `attractions`, `itinerary`, `tips`.
- LLM reply (ideal): a single JSON object matching the schema. The orchestrator extracts and validates (lightweight) before formatting.
- LLM reply (fallback): plain text, which is displayed as-is if JSON extraction fails.

---

## Environment & Dependencies

- `.env` (project root) — read by `python-dotenv`. Must contain `GROQ_API_KEY` and optionally `GROQ_MODEL`.
- `requirements.txt` includes `groq`, `python-dotenv`, `streamlit`, `pytest`.
- Use the project's venv: `./.venv/Scripts/python.exe` on Windows.

---

## Error handling & fallbacks

- Groq import failure or missing API key: `_get_client()` returns `None` → `is_available()` False → orchestrator returns generic guide.
- Groq authentication error (401): logged via `llm_agent`, orchestrator falls back to generic guide.
- LLM returns non-JSON or malformed JSON: `llm_parse.extract_json_object()` attempts to find a balanced JSON object; if parsing fails, orchestrator uses raw LLM text.

---

## ASCII Diagram — End-to-End Pipeline

Note: read arrows left-to-right. Boxes are components; parentheses are formats.

User
  |
  v
[UI / CLI] (query string)
  |
  v
[Runner: run_planner.py / app.py]
  |
  v
[Orchestrator.agentic_planner(query)]
  |---> detect_destination(query) -> destination (string)
  |
  +---> if llm available? -----------------------------+
  |       |                                          |
  |       v                                          |
  |   build_trip_prompt(destination, query)           |
  |       |                                          |
  |       v                                          |
  |   [LLM Adapter: subagents/llm_agent.llm_agent]     |
  |       | (prompt string)                           |
  |       v                                          |
  |   [Groq API]                                      |
  |       | (reply string / JSON)                     |
  |       v                                          |
  |   llm_reply (string)                              |
  |       |                                          |
  |       v                                          |
  |   parsed = extract_json_object(llm_reply)        |
  |       |                                          |
  |   +--- if parsed -> format structured output      |
  |   |      (summary, shopping, food_spots, ...)     |
  |   +--- else -> return raw llm_reply               |
  |                                                  |
  +---> else (no LLM) -------------------------------+
           |
           v
    _generic_starter_guide(destination) (plaintext)

  |
  v
[UI receives formatted text]

---

## Extensions & improvement ideas

- Parallel multi-agent orchestration: run `shopping`, `food`, `restaurants`, `attractions` subagents in parallel and merge JSON outputs.
- Request strict JSON with a small schema and add `jsonschema` validation.
- Cache LLM responses per (query, destination) to reduce costs.
- Add telemetry (sanitized) for LLM latency, success/failure, and parsing rates.
- Improve prompts with few-shot examples to increase consistency.

---

## Quick commands (Windows PowerShell)

Set key for session and run planner (temporary):

```
$env:GROQ_API_KEY = "<your_key_here>"
& 'C:/Users/woods/Desktop/vccode parimal/Travel_agent/.venv/Scripts/python.exe' run_planner.py
```

Run diagnostics that test Groq client and an example call:

```
& 'C:/Users/woods/Desktop/vccode parimal/Travel_agent/.venv/Scripts/python.exe' check_groq_full.py
```

---

If you want, I can also generate a PNG diagram (requires external tools) or add a Mermaid diagram to the README. Which visual format do you prefer for the diagram? (ASCII / Mermaid / PNG)

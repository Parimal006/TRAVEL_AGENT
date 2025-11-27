# AI Travel Agent — Agentic Travel Planner

✈️ Agentic AI Travel Planner is a small Streamlit web app that demonstrates a simple 'agentic' design: the app inspects the user's travel request and either returns a curated, deterministic plan (for Singapore) or falls back to an LLM-based completion via the Groq client.

This project is intended as a learning/demo project and includes:
- streamlit UI (`app.py`) for a quick interactive experience
- agent flow + Groq usage (`agents.py`) for LLM fallback
- helper data and curated recommendations (`tools.py`)
- environment configuration (`.env.example`), dependency list (`requirements.txt`)

---

## Table of contents
- Quick start (Windows)
- Project structure
- Environment variables & secrets
- How it works (short)
- Running locally & debugging tips
- Extending the project
- Security & good practices
- Troubleshooting

---

## Quick start (Windows / cmd.exe or PowerShell)

1. Open a command prompt in the project folder:

```cmd
cd "C:\Users\woods\Desktop\vccode parimal\Travel_agent"
```

2. (Recommended) Create and activate a virtual environment

cmd.exe
```cmd
C:\Users\woods\AppData\Local\Programs\Python\Python312\python.exe -m venv .venv
.venv\Scripts\activate
```

PowerShell
```powershell
C:\Users\woods\AppData\Local\Programs\Python\Python312\python.exe -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies

```cmd
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

4. Configure secret values (Groq API key)

- Copy `.env.example` -> `.env` and set your real key:

```text
GROQ_API_KEY=sk_live_your_real_key_here
```

Alternatively you can set the environment variable directly in the shell (cmd.exe):

```cmd
set GROQ_API_KEY=sk_live_your_real_key_here
```

5. Launch the app

```cmd
streamlit run app.py
```

Open the provided URL in your browser (Streamlit usually prints a Local URL, e.g. http://localhost:8501).

---

## Project structure

- app.py — Streamlit app entrypoint and UI. Reads .env then imports the agent.
- agents.py — The 'agent' logic. Detects Singapore and returns curated recommendations; otherwise calls Groq LLM for a fallback completion. Expects `GROQ_API_KEY` in environment.
- tools.py — Small helper with a prebuilt Singapore recommendations string.
- requirements.txt — Python dependencies used by the project.
- .env.example — Example environment variables (no secrets).
- .gitignore — Recommended ignores for local files (.env, .venv, __pycache__, etc.)

---

## How it works (short)

1. User types a destination into the Streamlit UI.
2. `app.py` passes the request to `agents.agentic_planner()`.
3. `agentic_planner()` checks if the destination contains "singapore" — if so, it uses `tools.get_singapore_recommendations()` and returns a curated response (places to buy clothes, food, and restaurants).
4. If the destination is not detected as Singapore, the code uses the Groq client (LLM) to produce a fallback response. Groq usage requires a valid API key.

Note: This repository was refactored into a multi-agent design. A small `detector` extracts the destination; specialized subagents (shopping, food, restaurants, attractions) handle known destinations and the `orchestrator` composes their answers. The app now supports curated data for several major global cities (Singapore, Tokyo, London, New York, Paris). For other worldwide destinations the orchestrator will return a helpful generic travel guide — and when `GROQ_API_KEY` is configured it will attempt an LLM-generated detailed plan.

Example input → output (simplified):

Input: "I want to travel to Singapore"
Output: "Here is your curated Singapore travel plan: \n\n🏖️ ... Best Places to Buy Clothes ... Famous Food Spots ... Top Restaurants ..."

---

## Environment variables & secrets

- Required: GROQ_API_KEY — your Groq API key used by `agents.py` to talk to the Groq API.
- The project uses `python-dotenv` to load `.env` values when the app starts.
- DO NOT commit private API keys to git. Use `.env` locally (already included in `.gitignore`).

Create a `.env` file from `.env.example` and edit as needed.

---

## Running, testing and development tips

- Recommended run command (Streamlit keeps the web server running):

```cmd
streamlit run app.py
```

- If you edit `agents.py` or `tools.py`, Streamlit will usually detect changes and reload automatically.
- If you get ModuleNotFoundError, confirm you installed packages in the same Python you're using to run Streamlit (use `python -m pip show <package>` to check).

### Running the automated tests

We provide a small pytest suite that checks the detector, subagents and orchestrator's basic behavior. To run tests:

```cmd
python -m pip install -r requirements.txt
pytest -q
```

Quick environment checks:

```cmd
python -c "import streamlit, groq, dotenv; print('ok')"
```

---

## Troubleshooting

- "ModuleNotFoundError: No module named 'streamlit'" — install packages into the active Python environment: `python -m pip install -r requirements.txt`.
- "ModuleNotFoundError: No module named 'groq'" — same as above; ensure `groq` is installed in the environment used by Streamlit.
- "Missing GROQ_API_KEY environment variable" — copy `.env.example` to `.env` and add the `GROQ_API_KEY` or set it for your shell session.

If Streamlit starts but the app crashes, check the terminal logs printed by the `streamlit run` command — they often contain the exact error and a stack trace.

---

## Extending this project

- Replace or extend `tools.get_singapore_recommendations()` to provide richer curated content, add more destinations, or connect a small database to store personalized user preferences.
- Replace the Groq fallback with another LLM or add a wrapper that chooses between model providers.
- Add tests: a small pytest suite that validates `agentic_planner('I want to travel to Singapore')` returns the expected curated content.

Example test idea (pytest): assert `get_singapore_recommendations()` contains "Orchard Road" and `agentic_planner('I want to travel to Singapore')` calls that helper path.

---

## Security & good practices

- Never commit real secret keys. Store them in `.env` or store them securely in a secrets manager and set env vars in production.
- Keep `requirements.txt` pinned (optional) for reproducible installs. Consider adding a `requirements-dev.txt` file for dev/test tooling.

---

## Example run / smoke test (manual)

1. Activate venv & install deps
2. Create `.env` with `GROQ_API_KEY`
3. Run `streamlit run app.py`
4. Open the browser URL and type: `I want to travel to Singapore` → you should see the curated Singapore recommendations in the app.

---

If you'd like, I can add a small unit test and a pinned `requirements.txt` to make this repo easier to develop or turn this into a small pip-installable package. Let me know which next improvement you'd prefer.

---

© 2025 — Travel Agent demo


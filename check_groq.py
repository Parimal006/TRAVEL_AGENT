from dotenv import load_dotenv
load_dotenv()
import os
from subagents import llm_agent

print("GROQ_API_KEY present in env:", bool(os.getenv("GROQ_API_KEY")))

try:
    client = llm_agent._get_client()
    print("Groq client initialized:", client is not None)
except Exception as e:
    print("Groq client init raised exception:", repr(e))

try:
    import groq
    print("groq import OK")
except Exception as e:
    print("groq import failed:", repr(e))

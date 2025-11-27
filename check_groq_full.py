from dotenv import load_dotenv
load_dotenv()
import os

print("GROQ_API_KEY present:", bool(os.getenv('GROQ_API_KEY')))
model = os.getenv('GROQ_MODEL', 'groq/compound-mini')
print("Using model:", model)

# Import and initialize client via the project's llm_agent helper
try:
    from subagents import llm_agent
except Exception as e:
    print('Failed to import llm_agent module:', repr(e))
    raise SystemExit(1)

try:
    client = llm_agent._get_client()
    print('Client created:', client is not None)
except Exception as e:
    print('Client initialization raised:', repr(e))
    client = None

# If client present, try a minimal API call (catch and print any error)
if client:
    try:
        resp = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": "Say hello in one sentence."}],
            max_tokens=32,
        )
        # sanely report success without dumping sensitive content
        print('API call succeeded: response length:', len(str(resp)))
    except Exception as e:
        print('API call failed:', repr(e))
else:
    print('Skipping API call because client is not available')

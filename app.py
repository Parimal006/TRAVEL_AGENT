try:
    import streamlit as st
except ModuleNotFoundError:
    import sys

    print("\nError: Streamlit is not installed in this Python environment.")
    print(f"Install it with:\n  {sys.executable} -m pip install -r requirements.txt\n")
    print("Then run the app using:\n  streamlit run app.py\n")
    sys.exit(1)
from dotenv import load_dotenv

# Load environment variables before importing agents so GROQ_API_KEY (from .env) is available
load_dotenv()

from agents import agentic_planner
st.set_page_config(page_title="AI Travel Agent", page_icon="✈️")
st.title("✈️ Agentic AI Travel Planner")
st.write("Try: **I want to travel**")

user_query = st.text_input("Where do you want to travel?")

if st.button("Plan My Trip"):
    if user_query.strip():
        with st.spinner("Planning your travel…"):
            reply = agentic_planner(user_query)
            st.success("Your travel plan is ready!")
            st.write(reply)
    else:
        st.warning("Please enter a destination!")

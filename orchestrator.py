from detector import detect_destination
from subagents.shopping import shopping_agent
from subagents.food import food_agent
from subagents.restaurants import restaurant_agent
from subagents.attractions import attractions_agent
from subagents.llm_agent import llm_agent, is_available as llm_available
from subagents.prompt_templates import build_trip_prompt
from subagents.llm_parse import extract_json_object
import json


def _generic_starter_guide(destination: str) -> str:
    dest_display = destination.title() if destination else "this destination"
    return (
        f"Here is a quick starter guide for {dest_display}:\n\n"
        "• Shopping: look for central shopping districts, main malls or local markets for bargains and clothes.\n"
        "• Food and street food: visit the local food markets, night markets, and high-traffic food streets in tourist areas.\n"
        "• Restaurants: try local specialties and ask locals for their favorite small restaurants; look for busy places with lots of locals.\n"
        "• Attractions: check the city center, major landmarks, museums and parks; consider a hop-on-hop-off tour for a quick overview.\n\n"
        "To enable a full LLM-generated plan, set the GROQ_API_KEY environment variable and ensure the 'groq' package is installed."
    )


def agentic_planner(query: str) -> str:
    """Orchestrator: route query to the right subagents and combine results.

    - For detected destinations we collect specialized responses (shopping, food, restaurants, attractions).
    - Otherwise we try the LLM subagent if available, otherwise return helpful message.
    """
    if llm_available():
        # Build a focused trip planning prompt that includes the detected destination
        dest = detect_destination(query) or ""
        prompt = build_trip_prompt(dest, query)
        llm_reply = llm_agent(prompt)
        if llm_reply:
            # Try to parse a JSON object from the reply for structured data
            parsed = extract_json_object(llm_reply)
            if parsed:
                # Format a friendly, readable response from parsed JSON
                    parts = []
                    summary = parsed.get("summary", "")
                    if summary:
                        parts.append(summary + "\n")

                    def format_list(title, items):
                        if not items:
                            return None
                        out = [f"{title}"]
                        for it in items:
                            out.append(f"- {it}")
                        return "\n".join(out)

                    shopping = format_list("Top Shopping (Clothes):", parsed.get("shopping", []))
                    food = format_list("Famous Food Spots & Dishes:", parsed.get("food_spots", []))
                    restaurants = format_list("Top Restaurants:", parsed.get("restaurants", []))
                    attractions = format_list("Key Attractions:", parsed.get("attractions", []))

                    if shopping:
                        parts.append(shopping)
                    if food:
                        parts.append(food)
                    if restaurants:
                        parts.append(restaurants)
                    if attractions:
                        parts.append(attractions)

                    itinerary = parsed.get("itinerary", [])
                    if itinerary:
                        parts.append("Sample Itinerary:")
                        for day in itinerary:
                            day_title = day.get("day", "")
                            parts.append(f"{day_title}:")
                            for it in day.get("items", []):
                                parts.append(f"- {it}")

                    tips = parsed.get("tips", "")
                    if tips:
                        parts.append("Practical Tips:\n" + tips)

                    return "\n\n".join(parts)

            # If parsing failed, return the raw reply
            return llm_reply

    # No LLM reply available — return a generic starter guide for the detected destination
    dest = detect_destination(query) or ""
    return _generic_starter_guide(dest)

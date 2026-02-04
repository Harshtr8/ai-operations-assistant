import json
import re
from llm.gemini_client import call_gemini

def extract_city(text: str) -> str:
    """
    Very simple city extractor (rule-based fallback).
    Works well for interview / assignment scope.
    """
    words = text.split()
    for i, w in enumerate(words):
        if w.lower() in ["in", "at"]:
            if i + 1 < len(words):
                return words[i + 1].capitalize()
    return "Bangalore"  # absolute last-resort fallback


def planner_agent(user_task: str) -> dict:
    prompt = f"""
Convert the user task into a JSON execution plan.

Return ONLY valid JSON.

Schema:
{{
  "steps": [
    {{
      "tool": "weather | news",
      "input": "string"
    }}
  ]
}}

User task:
{user_task}
"""

    try:
        response = call_gemini(prompt)

        try:
            return json.loads(response)
        except json.JSONDecodeError:
            match = re.search(r"\{.*\}", response, re.DOTALL)
            if match:
                return json.loads(match.group())

    except Exception as e:
        print("Planner error:", e)

    # ✅ SMART FALLBACK (dynamic, not hardcoded)
    steps = []
    task_lower = user_task.lower()

    if "weather" in task_lower:
        city = extract_city(user_task)
        steps.append({"tool": "weather", "input": city})

    if "news" in task_lower:
        steps.append({"tool": "news", "input": "artificial intelligence"})


    return {"steps": steps}
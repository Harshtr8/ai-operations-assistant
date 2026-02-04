from tools.weather_tool import get_weather
from tools.news_tool import get_news

def executor_agent(plan: dict) -> list:
    results = []

    for step in plan["steps"]:
        tool = step["tool"]
        tool_input = step["input"]

        if tool == "weather":
            results.append(get_weather(tool_input))

        elif tool == "news":
            results.append(get_news(tool_input))

    return results

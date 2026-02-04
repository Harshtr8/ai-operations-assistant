from tools.weather_tool import get_weather
from tools.news_tool import get_news

def verifier_agent(results: list) -> dict:
    verified_results = []

    for item in results:
        # Weather retry logic
        if "city" in item:
            if item.get("temperature") is None:
                retry = get_weather(item["city"])
                item = retry if retry.get("temperature") else item

        # News retry logic
        if "articles" in item:
            if not item["articles"]:
                retry = get_news(item.get("query", "technology"))
                item = retry if retry.get("articles") else item

        verified_results.append(item)

    return {
        "status": "success",
        "results": verified_results
    }
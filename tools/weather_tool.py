import requests
import os

def get_weather(city: str) -> dict:
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": os.getenv("OPENWEATHER_API_KEY"),
        "units": "metric"
    }

    response = requests.get(url, params=params, timeout=10)
    data = response.json()

    return {
        "city": city,
        "temperature": data.get("main", {}).get("temp"),
        "condition": data.get("weather", [{}])[0].get("description")
    }
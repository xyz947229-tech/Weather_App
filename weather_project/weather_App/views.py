import os
import datetime
from pathlib import Path

import requests
from django.shortcuts import render
from dotenv import load_dotenv

# Look for .env in the project folder (next to manage.py)
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
UNSPLASH_ACCESS_KEY = os.getenv("UNSPLASH_ACCESS_KEY")




def get_city_image(city):
    """Return a landscape photo URL for the city, or None."""
    try:
        response = requests.get(
            "https://api.unsplash.com/search/photos",
            params={
                "query": f"{city} India",
                "client_id": UNSPLASH_ACCESS_KEY,
                "per_page": 5,
                "orientation": "landscape",
            },
            timeout=10,
        )
        response.raise_for_status()
        results = response.json().get("results", [])
        if results:
            return results[0]["urls"]["regular"]
    except (requests.RequestException, KeyError, ValueError) as e:
        print("Image Error:", e)
    return None


def home(request):
    city = request.POST.get("city", "").strip() or "indore"

    try:
        response = requests.get(
            "https://api.openweathermap.org/data/2.5/weather",
            params={"q": city, "appid": WEATHER_API_KEY, "units": "metric"},
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()

        return render(request, "weather_App/index.html", {
            "description": data["weather"][0]["description"],
            "icon": data["weather"][0]["icon"],
            "temp": data["main"]["temp"],
            "day": datetime.date.today(),
            "city": city,
            "city_image": get_city_image(city),
            "exception_occurred": False,
        })

    except (requests.RequestException, KeyError, ValueError) as e:
        print("Weather Error:", e)

        return render(request, "weather_App/index.html", {
            "description": "clear sky",
            "icon": "01d",
            "temp": 25,
            "day": datetime.date.today(),
            "city": "indore",
            "city_image": get_city_image("indore"),
            "exception_occurred": True,
        })
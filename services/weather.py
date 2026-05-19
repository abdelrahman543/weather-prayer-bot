import requests
import os
from datetime import datetime

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "YOUR_API_KEY_HERE")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

WEATHER_EMOJIS = {
    "clear sky": "☀️",
    "few clouds": "🌤️",
    "scattered clouds": "⛅",
    "broken clouds": "🌥️",
    "overcast clouds": "☁️",
    "shower rain": "🌦️",
    "rain": "🌧️",
    "light rain": "🌧️",
    "moderate rain": "🌧️",
    "thunderstorm": "⛈️",
    "snow": "❄️",
    "mist": "🌫️",
    "haze": "🌫️",
    "fog": "🌫️",
    "dust": "🌪️",
    "sand": "🌪️",
}


def get_emoji(description: str) -> str:
    desc = description.lower()
    for key, emoji in WEATHER_EMOJIS.items():
        if key in desc:
            return emoji
    return "🌡️"


def get_weather(city: str) -> str:
    try:
        params = {
            "q": city,
            "appid": OPENWEATHER_API_KEY,
            "units": "metric",  # Celsius
        }
        res = requests.get(BASE_URL, params=params, timeout=5)

        if res.status_code == 404:
            return f"❌ City *{city}* not found. Please check the spelling and try again."
        if res.status_code == 401:
            return "❌ Invalid API key. Please check your OpenWeatherMap API key."

        res.raise_for_status()
        data = res.json()

        name = data["name"]
        country = data["sys"]["country"]
        description = data["weather"][0]["description"].capitalize()
        temp = round(data["main"]["temp"])
        feels_like = round(data["main"]["feels_like"])
        humidity = data["main"]["humidity"]
        wind_speed = round(data["wind"]["speed"] * 3.6)  # m/s to km/h
        visibility = round(data.get("visibility", 0) / 1000, 1)  # m to km

        # Sunrise/sunset
        sunrise = datetime.fromtimestamp(data["sys"]["sunrise"]).strftime("%I:%M %p")
        sunset = datetime.fromtimestamp(data["sys"]["sunset"]).strftime("%I:%M %p")

        emoji = get_emoji(description)

        return (
            f"{emoji} *Weather in {name}, {country}*\n"
            f"━━━━━━━━━━━━━━━━\n"
            f"🌡️ Temperature: *{temp}°C*\n"
            f"🤔 Feels like: {feels_like}°C\n"
            f"☁️ Condition: {description}\n"
            f"💧 Humidity: {humidity}%\n"
            f"💨 Wind: {wind_speed} km/h\n"
            f"👁️ Visibility: {visibility} km\n"
            f"━━━━━━━━━━━━━━━━\n"
            f"🌅 Sunrise: {sunrise}\n"
            f"🌇 Sunset: {sunset}"
        )

    except requests.exceptions.ConnectionError:
        return "❌ Could not connect to weather service. Please try again later."
    except requests.exceptions.Timeout:
        return "⏱️ Request timed out. Please try again."
    except Exception as e:
        return f"❌ Error fetching weather: {str(e)}"

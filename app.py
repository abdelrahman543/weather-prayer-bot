import os
from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
from services.weather import get_weather
from services.prayer import get_prayer_times
from services.location import parse_city

app = Flask(__name__)

HELP_MSG = """🤖 *WhatsApp Bot Commands*

🌤 *Weather:*
  `weather Cairo`
  `weather in Alexandria`

🕌 *Prayer Times:*
  `prayer Cairo`
  `salah Giza`
  `prayers in Luxor`

❓ *Help:*
  `help`

Just send a city name and I'll figure out what you need!"""


def handle_message(msg: str) -> str:
    msg = msg.strip()
    lower = msg.lower()

    if lower in ("hi", "hello", "hey", "start", "help"):
        return HELP_MSG

    # Weather intent
    if any(lower.startswith(k) for k in ("weather", "forecast", "temperature", "temp")):
        city = parse_city(msg, keywords=["weather", "forecast", "temperature", "temp", "in"])
        if not city:
            return "📍 Please provide a city name.\nExample: `weather Cairo`"
        return get_weather(city)

    # Prayer intent
    if any(lower.startswith(k) for k in ("prayer", "prayers", "salah", "salat", "athan", "adhan")):
        city = parse_city(msg, keywords=["prayer", "prayers", "salah", "salat", "athan", "adhan", "times", "in"])
        if not city:
            return "📍 Please provide a city name.\nExample: `prayer Cairo`"
        return get_prayer_times(city)

    # Fallback: try to detect intent from keywords anywhere in message
    if any(w in lower for w in ["weather", "forecast", "temperature", "rain", "sunny", "cloud"]):
        city = parse_city(msg, keywords=["weather", "forecast", "temperature", "rain", "sunny", "in"])
        return get_weather(city or msg)

    if any(w in lower for w in ["prayer", "salah", "salat", "fajr", "dhuhr", "asr", "maghrib", "isha"]):
        city = parse_city(msg, keywords=["prayer", "salah", "salat", "fajr", "dhuhr", "asr", "maghrib", "isha", "in"])
        return get_prayer_times(city or msg)

    return f"🤔 I didn't understand that.\n\nType *help* to see what I can do!"


@app.route("/webhook", methods=["POST"])
def webhook():
    incoming = request.form.get("Body", "").strip()
    resp = MessagingResponse()
    reply = handle_message(incoming)
    resp.message(reply)
    return str(resp)


@app.route("/", methods=["GET"])
def index():
    return "✅ WhatsApp Bot is running!", 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

import requests
from datetime import datetime

ALADHAN_BASE = "https://api.aladhan.com/v1/timingsByCity"

PRAYER_EMOJIS = {
    "Fajr":    "🌙",
    "Sunrise": "🌅",
    "Dhuhr":  "☀️",
    "Asr":    "🌤️",
    "Maghrib": "🌇",
    "Isha":   "🌃",
}

SHOWN_PRAYERS = ["Fajr", "Sunrise", "Dhuhr", "Asr", "Maghrib", "Isha"]


def format_time(time_str: str) -> str:
    """Convert 24h time string to 12h format."""
    try:
        t = datetime.strptime(time_str, "%H:%M")
        return t.strftime("%I:%M %p")
    except Exception:
        return time_str


def get_next_prayer(timings: dict) -> str | None:
    """Determine the next upcoming prayer."""
    now = datetime.now().strftime("%H:%M")
    for prayer in SHOWN_PRAYERS:
        if prayer == "Sunrise":
            continue  # Skip sunrise for "next prayer" logic
        time_str = timings.get(prayer, "")
        if time_str and time_str > now:
            return prayer
    return None


def get_prayer_times(city: str, country: str = "EG") -> str:
    """Fetch and format prayer times for a given city."""
    try:
        today = datetime.now()
        params = {
            "city": city,
            "country": country,
            "method": 5,  # Egyptian General Authority of Survey
            "date": today.strftime("%d-%m-%Y"),
        }
        res = requests.get(ALADHAN_BASE, params=params, timeout=5)

        if res.status_code == 400:
            # Try without country code (for non-Egyptian cities)
            params.pop("country")
            res = requests.get(ALADHAN_BASE, params=params, timeout=5)

        res.raise_for_status()
        data = res.json()

        if data.get("code") != 200:
            return f"❌ Could not find prayer times for *{city}*. Please check the city name."

        timings = data["data"]["timings"]
        date_info = data["data"]["date"]["readable"]
        hijri = data["data"]["date"]["hijri"]
        hijri_date = f"{hijri['day']} {hijri['month']['en']} {hijri['year']}"

        next_prayer = get_next_prayer(timings)

        lines = [
            f"🕌 *Prayer Times — {city.title()}*",
            f"━━━━━━━━━━━━━━━━",
            f"📅 {date_info}",
            f"🗓️ {hijri_date} (Hijri)",
            f"━━━━━━━━━━━━━━━━",
        ]

        for prayer in SHOWN_PRAYERS:
            time_str = timings.get(prayer, "N/A")
            formatted = format_time(time_str)
            emoji = PRAYER_EMOJIS.get(prayer, "🕐")
            marker = " ◀ *Next*" if prayer == next_prayer else ""
            lines.append(f"{emoji} {prayer}: *{formatted}*{marker}")

        lines.append("━━━━━━━━━━━━━━━━")
        lines.append("🤲 May Allah accept your prayers")

        return "\n".join(lines)

    except requests.exceptions.ConnectionError:
        return "❌ Could not connect to prayer times service. Please try again."
    except requests.exceptions.Timeout:
        return "⏱️ Request timed out. Please try again."
    except Exception as e:
        return f"❌ Error fetching prayer times: {str(e)}"

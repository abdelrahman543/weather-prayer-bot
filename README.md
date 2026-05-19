# 🤖 WhatsApp Weather & Prayer Times Bot

A Python WhatsApp bot that replies with **real-time weather** and **Islamic prayer times** for any city — built with Flask & Twilio.

---

## ✨ Features

- 🌤️ **Live Weather** — temperature, humidity, wind speed, sunrise & sunset
- 🕌 **Prayer Times** — Fajr to Isha with Hijri date and next prayer highlighted
- 🌍 **Any City Worldwide** — just type the city name
- ⚡ **Instant Replies** — responds directly on WhatsApp

---

## 💬 How to Use

Just send a message to the bot on WhatsApp:

| Message | Response |
|---|---|
| `weather Cairo` | Current weather for Cairo |
| `prayer Cairo` | Today's prayer times for Cairo |
| `salah Giza` | Prayer times for Giza |
| `hello` / `help` | Welcome message & commands |

---

## 📱 Example Replies

**Weather:**
```
☀️ Weather in Cairo, EG
━━━━━━━━━━━━━━━━
🌡️ Temperature: 34°C
🤔 Feels like: 37°C
☁️ Condition: Clear sky
💧 Humidity: 28%
💨 Wind: 18 km/h
👁️ Visibility: 10.0 km
━━━━━━━━━━━━━━━━
🌅 Sunrise: 05:47 AM
🌇 Sunset: 07:23 PM
```

**Prayer Times:**
```
🕌 Prayer Times — Cairo
━━━━━━━━━━━━━━━━
📅 19 May 2026
🗓️ 21 Dhul-Qidah 1447 (Hijri)
━━━━━━━━━━━━━━━━
🌙 Fajr:    03:48 AM
🌅 Sunrise: 05:11 AM
☀️ Dhuhr:  12:02 PM
🌤️ Asr:    03:30 PM
🌇 Maghrib: 06:53 PM ◀ Next
🌃 Isha:   08:20 PM
━━━━━━━━━━━━━━━━
🤲 May Allah accept your prayers
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python + Flask | Web server & webhook |
| Twilio | WhatsApp messaging API |
| OpenWeatherMap API | Weather data |
| Aladhan API | Prayer times (free, no key needed) |
| Railway | Hosting |

---

## ⚙️ Setup & Installation

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/whatsapp-bot.git
cd whatsapp-bot
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Get API keys

| Service | Link | Cost |
|---|---|---|
| Twilio | https://console.twilio.com | Free sandbox |
| OpenWeatherMap | https://openweathermap.org/api | Free (1000 calls/day) |
| Aladhan | https://aladhan.com/prayer-times-api | Free, no key needed |

### 4. Configure environment
```bash
cp .env.example .env
```
Fill in your keys in `.env`:
```
TWILIO_ACCOUNT_SID=your_sid
TWILIO_AUTH_TOKEN=your_token
OPENWEATHER_API_KEY=your_key
```

### 5. Run locally
```bash
python app.py
```

### 6. Expose with ngrok (for testing)
```bash
ngrok http 5000
```
Paste the ngrok URL + `/webhook` into your Twilio sandbox settings.

---

## 📁 Project Structure

```
whatsapp-bot/
├── app.py              # Main Flask app & message router
├── services/
│   ├── __init__.py
│   ├── weather.py      # OpenWeatherMap integration
│   ├── prayer.py       # Aladhan API integration
│   └── location.py     # City name parser
├── Procfile            # For Railway deployment
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🚀 Deploy to Railway

1. Push this repo to GitHub
2. Go to [railway.app](https://railway.app) → **New Project** → **Deploy from GitHub**
3. Select your repo
4. Go to **Settings → Networking → Generate Domain**
5. Update your Twilio webhook to: `https://yourapp.railway.app/webhook`

---

## 🙏 Credits

- Prayer times powered by [Aladhan API](https://aladhan.com)
- Weather powered by [OpenWeatherMap](https://openweathermap.org)
- WhatsApp messaging via [Twilio](https://twilio.com)

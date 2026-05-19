import re


def parse_city(message: str, keywords: list[str]) -> str:
    """
    Extract city name from a message by removing known command keywords.
    
    Examples:
        "weather in Cairo"     -> "Cairo"
        "prayer times Giza"    -> "Giza"
        "salah Alexandria"     -> "Alexandria"
    """
    text = message.strip()

    # Remove keywords (case-insensitive) from the message
    for kw in sorted(keywords, key=len, reverse=True):  # longest first to avoid partial removal
        pattern = re.compile(re.escape(kw), re.IGNORECASE)
        text = pattern.sub("", text)

    # Clean up extra spaces/punctuation
    text = re.sub(r"[^\w\s\-]", "", text)
    text = " ".join(text.split())

    return text.strip() if text.strip() else ""

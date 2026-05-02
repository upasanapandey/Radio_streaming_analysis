"""
config.py — Central configuration for Radio Streaming Analysis
All secrets are loaded from environment variables or a .env file.
Never hardcode API keys here.
"""

import os
from dotenv import load_dotenv

load_dotenv()  # loads from .env file if present

# ──────────────────────────────────────────────
# API Keys (set these in your .env file)
# ──────────────────────────────────────────────
AZURE_SPEECH_KEY = os.environ.get("AZURE_SPEECH_KEY", "")
AZURE_SPEECH_REGION = os.environ.get("AZURE_SPEECH_REGION", "eastus")
HERE_API_KEY = os.environ.get("HERE_API_KEY", "")

# ──────────────────────────────────────────────
# Radio Garden Stations
# Stream URL pattern: https://radio.garden/api/ara/content/listen/<CHANNEL_ID>/channel.mp3
# ──────────────────────────────────────────────
STATIONS = {
    "WNYC_AM820_NewYork": {
        "channel_id": "xdwC-TvT",
        "garden_url": "https://radio.garden/listen/wnyc-am-820/xdwC-TvT",
        "city": "New York, NY",
        "description": "WNYC AM 820 – Public radio news/talk",
    },
    "WNYC_FM939_NewYork": {
        "channel_id": "38SmGFvr",
        "garden_url": "https://radio.garden/listen/wnyc-93-9-fm/38SmGFvr",
        "city": "New York, NY",
        "description": "WNYC FM 93.9 – Public radio",
    },
    "NPR_24hr_Washington": {
        "channel_id": "LpZn0LbR",
        "garden_url": "https://radio.garden/listen/npr-24-hour-program-stream/LpZn0LbR",
        "city": "Washington, DC",
        "description": "NPR 24-Hour Program Stream",
    },
    "NPR_Illinois_WUIS": {
        "channel_id": "EywGt5oU",
        "garden_url": "https://radio.garden/listen/npr-illinois-wuis/EywGt5oU",
        "city": "Springfield, IL",
        "description": "NPR Illinois – WUIS",
    },
    "BBC_WorldService": {
        "channel_id": "FXyhz9Xk",
        "garden_url": "https://radio.garden/listen/bbc-world-service/FXyhz9Xk",
        "city": "London, UK",
        "description": "BBC World Service – Global news",
    },
    "FortWayne_IN": {
        "channel_id": "HZfA6Jht",
        "garden_url": "https://radio.garden/visit/fort-wayne-in/HZfA6Jht",
        "city": "Fort Wayne, IN",
        "description": "Fort Wayne Indiana local radio",
    },
}


def get_stream_url(station_key: str) -> str:
    """Return the Radio Garden MP3 stream URL for a given station key."""
    if station_key not in STATIONS:
        raise ValueError(
            f"Unknown station '{station_key}'. "
            f"Available: {list(STATIONS.keys())}"
        )
    channel_id = STATIONS[station_key]["channel_id"]
    return f"https://radio.garden/api/ara/content/listen/{channel_id}/channel.mp3"


def list_stations() -> None:
    """Print all available stations."""
    print("\nAvailable stations:")
    print("-" * 60)
    for key, info in STATIONS.items():
        print(f"  {key}")
        print(f"    {info['description']} | {info['city']}")
    print()
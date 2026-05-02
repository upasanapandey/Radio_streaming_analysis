"""
Geo_location.py — Fetch geo-location data for a radio station via Radio Garden and HERE API.

Requires environment variable (set in .env):
    HERE_API_KEY — Your HERE Geocoding API key (developer.here.com)
"""

import json
import os

import requests
from bs4 import BeautifulSoup

from config import HERE_API_KEY


def geo_location(garden_url: str, output_dir: str) -> None:
    """
    Scrape a Radio Garden station page to find its location,
    then geocode that location using the HERE API and save the result.

    Args:
        garden_url : Full Radio Garden URL for the station
                     e.g. "https://radio.garden/listen/wnyc-am-820/xdwC-TvT"
        output_dir : Directory where the geo-location .txt file will be saved.
    """
    os.makedirs(output_dir, exist_ok=True)

    try:
        response = requests.get(garden_url, timeout=15)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"      ⚠ Could not fetch Radio Garden page: {e}")
        return

    soup = BeautifulSoup(response.content, "html.parser")

    station_name = None
    location_str = None

    for tag in soup.find_all("meta"):
        attrs = tag.attrs
        if attrs.get("name") in ("description", "og:description", "name"):
            content = attrs.get("content", "")
            # Remove boilerplate phrases used by Radio Garden
            for phrase in ["Listen to ", " from ", " live on Radio Garden", " - "]:
                content = content.replace(phrase, " ")
            location_str = content.strip()
            station_name = location_str.replace(" ", "_")[:50]
            break

    if not location_str:
        print("      ⚠ Could not parse station/location from page meta tags.")
        return

    print(f"      Station/Location: {location_str}")

    geo_data = _geocode(location_str)

    output_file = os.path.join(output_dir, f"{station_name}.txt")
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(json.dumps(geo_data, indent=2))

    print(f"      ✓ Geo-location saved: {output_file}")


def _geocode(query: str) -> dict:
    """
    Call the HERE Geocoding API for a location string.

    Args:
        query : A free-text location string.

    Returns:
        Parsed JSON response from HERE as a dict.
    """
    if not HERE_API_KEY:
        print("      ⚠ HERE_API_KEY not set — skipping geocoding.")
        return {"error": "HERE_API_KEY not configured"}

    url = "https://geocode.search.hereapi.com/v1/geocode"
    params = {
        "apikey": HERE_API_KEY,
        "q": query.replace("\xa0", " "),  # replace non-breaking spaces
    }

    try:
        r = requests.get(url, params=params, timeout=15)
        r.raise_for_status()
        return r.json()
    except requests.RequestException as e:
        print(f"      ⚠ HERE API error: {e}")
        return {"error": str(e)}
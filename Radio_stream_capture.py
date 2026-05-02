"""
Radio_stream_capture.py — Capture a live radio stream and run the full analysis pipeline.
Author: Upasana Pandey

Usage:
    python Radio_stream_capture.py --station NPR_24hr_Washington --minutes 2
    python Radio_stream_capture.py --station BBC_WorldService --minutes 5 --output ./output
"""

import argparse
import os
import time
from datetime import datetime

import requests

from config import get_stream_url, list_stations, STATIONS
from Mp3_to_wav_conversion import mp3_to_wav
from speech_recognition_module import speech_to_text
from spectrogram_analysis import spectrogram
from Geo_location import geo_location


def timestamp() -> str:
    """Return a filesystem-safe timestamp string."""
    return datetime.now().strftime("ymd_%Y_%m_%d_hms_%H_%M_%S")


def ensure_dir(path: str) -> str:
    """Create directory if it doesn't exist and return the path."""
    os.makedirs(path, exist_ok=True)
    return path


def capture_stream(station_key: str, output_dir: str, minutes: float) -> str:
    """
    Capture a radio stream for `minutes` minutes.
    Returns the path to the saved MP3 file.
    """
    stream_url = get_stream_url(station_key)
    station_info = STATIONS[station_key]

    mp3_dir = ensure_dir(os.path.join(output_dir, "mp3_files"))
    ts = timestamp()
    mp3_path = os.path.join(mp3_dir, f"{station_key}_{ts}.mp3")

    print(f"\n[1/5] Recording: {station_info['description']}")
    print(f"      Stream URL : {stream_url}")
    print(f"      Duration   : {minutes} minute(s)")
    print(f"      Output     : {mp3_path}")

    response = requests.get(stream_url, stream=True, timeout=30)
    response.raise_for_status()

    start = time.time()
    with open(mp3_path, "wb") as f:
        for block in response.iter_content(chunk_size=1024):
            f.write(block)
            if (time.time() - start) / 60 >= minutes:
                break

    print(f"      ✓ Saved {os.path.getsize(mp3_path) // 1024} KB")
    return mp3_path


def run_pipeline(station_key: str, output_dir: str, minutes: float) -> None:
    """Run the full capture → convert → transcribe → analyse pipeline."""
    station_dir = ensure_dir(os.path.join(output_dir, station_key))

    # 1. Capture
    mp3_path = capture_stream(station_key, station_dir, minutes)
    ts = os.path.splitext(os.path.basename(mp3_path))[0].split("_", 1)[1]

    # 2. Convert MP3 → WAV
    print("\n[2/5] Converting MP3 → WAV …")
    wav_dir = ensure_dir(os.path.join(station_dir, "wav_files"))
    wav_path = os.path.join(wav_dir, f"{station_key}_{ts}.wav")
    mp3_to_wav(mp3_path, wav_path)
    print(f"      ✓ {wav_path}")

    # 3. Speech-to-text
    print("\n[3/5] Running speech recognition …")
    text_dir = ensure_dir(os.path.join(station_dir, "transcripts"))
    text_path = os.path.join(text_dir, f"transcript_{ts}.txt")
    speech_to_text(wav_path, text_path)
    print(f"      ✓ {text_path}")

    # 4. Spectrogram
    print("\n[4/5] Generating spectrogram …")
    spec_dir = ensure_dir(os.path.join(station_dir, "spectrograms"))
    spec_path = os.path.join(spec_dir, f"spectrogram_{ts}")
    spectrogram(wav_path, spec_path)
    print(f"      ✓ {spec_path}.png")

    # 5. Geo-location
    print("\n[5/5] Fetching geo-location data …")
    geo_dir = ensure_dir(os.path.join(station_dir, "geo_location"))
    garden_url = STATIONS[station_key]["garden_url"]
    geo_location(garden_url, geo_dir)
    print(f"      ✓ Saved to {geo_dir}")

    print(f"\n✅ Pipeline complete. All output in: {station_dir}\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Capture and analyse a Radio Garden stream."
    )
    parser.add_argument(
        "--station",
        type=str,
        default="NPR_24hr_Washington",
        help="Station key from config.py (use --list to see all options)",
    )
    parser.add_argument(
        "--minutes",
        type=float,
        default=2.0,
        help="Duration to record in minutes (default: 2)",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="./output",
        help="Root output directory (default: ./output)",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List all available stations and exit",
    )
    args = parser.parse_args()

    if args.list:
        list_stations()
    else:
        run_pipeline(args.station, args.output, args.minutes)
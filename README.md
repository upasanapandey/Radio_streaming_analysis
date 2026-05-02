# Radio Streaming Analysis

An end-to-end pipeline to **capture**, **transcribe**, and **analyse** live radio streams from [Radio Garden](https://radio.garden).

## What it does

```
Live Radio Stream
      │
      ▼
[1] Capture MP3          — Radio_stream_capture.py
      │
      ▼
[2] Convert MP3 → WAV    — Mp3_to_wav_conversion.py
      │
      ▼
[3] Speech-to-Text       — speech_recognition_module.py  (Azure Cognitive Services)
      │
      ├──▶ [4a] Spectrogram + Waveform   — spectrogram_analysis.py
      │
      ├──▶ [4b] POS Tagging + NLP        — Pos_tagging.py
      │           ├── Word Cloud          — Word_cloud.py
      │           └── Word Histogram      — Histogram_word_count.py
      │
      └──▶ [4c] Geo-location             — Geo_location.py
```

## Supported Stations

| Key | Station | City |
|-----|---------|------|
| `WNYC_AM820_NewYork` | WNYC AM 820 | New York, NY |
| `WNYC_FM939_NewYork` | WNYC FM 93.9 | New York, NY |
| `NPR_24hr_Washington` | NPR 24-Hour Stream | Washington, DC |
| `NPR_Illinois_WUIS` | NPR Illinois – WUIS | Springfield, IL |
| `BBC_WorldService` | BBC World Service | London, UK |
| `FortWayne_IN` | Fort Wayne Local | Fort Wayne, IN |

Add more stations by editing the `STATIONS` dict in `config.py`.

## Setup

### 1. System dependencies

```bash
# macOS
brew install ffmpeg

# Ubuntu / Debian
sudo apt install ffmpeg

# Windows — download from https://ffmpeg.org/download.html
```

### 2. Python dependencies

```bash
pip install -r requirements.txt
```

### 3. API keys

```bash
cp .env.example .env
# Edit .env and fill in your keys
```

| Key | Where to get it |
|-----|-----------------|
| `AZURE_SPEECH_KEY` | [Azure Portal → Cognitive Services → Speech](https://portal.azure.com) |
| `AZURE_SPEECH_REGION` | Your Azure region, e.g. `eastus` |
| `HERE_API_KEY` | [developer.here.com](https://developer.here.com) |

## Usage

```bash
# List all available stations
python Radio_stream_capture.py --list

# Record NPR for 2 minutes (default)
python Radio_stream_capture.py --station NPR_24hr_Washington

# Record BBC World Service for 5 minutes
python Radio_stream_capture.py --station BBC_WorldService --minutes 5

# Custom output directory
python Radio_stream_capture.py --station WNYC_AM820_NewYork --minutes 3 --output ./my_recordings
```

## Output structure

```
output/
└── <STATION_KEY>/
    ├── mp3_files/          # Raw MP3 recordings
    ├── wav_files/          # Converted WAV files
    ├── transcripts/        # Speech-to-text .txt files
    │   └── pos_analysis/
    │       ├── NN.txt      # Words grouped by POS tag
    │       ├── histogram/  # Bar charts per tag
    │       └── wordcloud/  # Word cloud images per tag
    ├── spectrograms/       # Waveform + spectrogram PNGs
    └── geo_location/       # JSON files with station geo-data
```

## File overview

| File | Purpose |
|------|---------|
| `config.py` | Station list, API keys via env vars |
| `Radio_stream_capture.py` | Main entry point — orchestrates the pipeline |
| `Mp3_to_wav_conversion.py` | MP3 → WAV using pydub/ffmpeg |
| `speech_recognition_module.py` | WAV → transcript via Azure Speech SDK |
| `spectrogram_analysis.py` | Waveform + spectrogram plots |
| `Pos_tagging.py` | NLTK POS tagging + NLP analysis |
| `Histogram_word_count.py` | Word frequency bar charts |
| `Word_cloud.py` | Word cloud image generation |
| `Geo_location.py` | Station geo-location via HERE API |

## Security notes

- API keys are loaded from environment variables, never hardcoded
- The `.env` file is listed in `.gitignore` — never commit it
- Use `.env.example` as a template for collaborators
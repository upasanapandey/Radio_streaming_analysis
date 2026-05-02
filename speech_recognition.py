"""
speech_recognition_module.py — Speech-to-text using Microsoft Azure Cognitive Services.

Requires environment variables (set in .env):
    AZURE_SPEECH_KEY    — Your Azure subscription key
    AZURE_SPEECH_REGION — Azure region, e.g. "eastus"

After transcription the text file is passed to the NLP pipeline (POS tagging,
word cloud, histogram).
"""

import os
import time

import azure.cognitiveservices.speech as speechsdk

from config import AZURE_SPEECH_KEY, AZURE_SPEECH_REGION
from Pos_tagging import pos_tagging


def speech_to_text(wav_path: str, output_txt_path: str) -> str:
    """
    Transcribe a WAV file to text using Azure Cognitive Services.

    Args:
        wav_path        : Path to the source .wav audio file.
        output_txt_path : Path where the transcript .txt will be saved
                          (without extension — .txt is appended automatically).

    Returns:
        The full transcript as a string.
    """
    if not AZURE_SPEECH_KEY:
        raise EnvironmentError(
            "AZURE_SPEECH_KEY is not set. "
            "Add it to your .env file or environment variables."
        )

    speech_config = speechsdk.SpeechConfig(
        subscription=AZURE_SPEECH_KEY,
        region=AZURE_SPEECH_REGION,
    )
    speech_config.speech_recognition_language = "en-US"
    speech_config.request_word_level_timestamps()
    speech_config.enable_dictation()
    speech_config.output_format = speechsdk.OutputFormat(1)

    audio_input = speechsdk.audio.AudioConfig(filename=wav_path)
    recognizer = speechsdk.SpeechRecognizer(
        speech_config=speech_config, audio_config=audio_input
    )

    results: list[str] = []
    done = False

    def on_recognized(evt):
        if evt.result.reason == speechsdk.ResultReason.RecognizedSpeech:
            results.append(evt.result.text)

    def on_stop(evt):
        nonlocal done
        print(f"      Session ended: {evt}")
        recognizer.stop_continuous_recognition()
        done = True

    recognizer.recognized.connect(on_recognized)
    recognizer.recognizing.connect(lambda e: print(f"      Recognizing: {e.result.text}"))
    recognizer.session_stopped.connect(on_stop)
    recognizer.canceled.connect(on_stop)

    recognizer.start_continuous_recognition()
    while not done:
        time.sleep(0.5)

    transcript = " ".join(results)

    # Ensure the output path ends with .txt
    if not output_txt_path.endswith(".txt"):
        output_txt_path += ".txt"

    with open(output_txt_path, "w", encoding="utf-8") as f:
        f.write(transcript)

    # Run NLP pipeline on the transcript
    pos_dir = os.path.join(os.path.dirname(output_txt_path), "pos_analysis")
    os.makedirs(pos_dir, exist_ok=True)
    pos_tagging(output_txt_path, pos_dir + os.sep)

    return transcript
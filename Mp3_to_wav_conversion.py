"""
Mp3_to_wav_conversion.py — Convert MP3 files to WAV format using pydub.

Requires ffmpeg to be installed on the system:
    macOS  : brew install ffmpeg
    Ubuntu : sudo apt install ffmpeg
    Windows: https://ffmpeg.org/download.html
"""

from pydub import AudioSegment


def mp3_to_wav(mp3_path: str, wav_path: str) -> None:
    """
    Convert an MP3 file to WAV format.

    Args:
        mp3_path : Full path to the source .mp3 file.
        wav_path : Full path where the .wav file should be saved
                   (including the .wav extension).
    """
    audio = AudioSegment.from_file(mp3_path, format="mp3")
    audio.export(wav_path, format="wav")
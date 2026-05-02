"""
spectrogram_analysis.py — Generate waveform + spectrogram plots from a WAV file.

The spectrogram shows frequency content over time.
Brighter regions = higher energy at that frequency.
Supports both mono (1-channel) and stereo (2-channel) WAV files.
"""

import wave

import matplotlib.pyplot as plt
import numpy as np
from scipy.io import wavfile


def spectrogram(wav_path: str, output_path: str) -> None:
    """
    Generate and save a waveform + spectrogram plot for a WAV file.

    Args:
        wav_path    : Path to the source .wav file.
        output_path : Destination path for the saved image (without extension).
                      A .png file will be created at this path.
    """
    # Read WAV metadata
    with wave.open(wav_path, "r") as obj:
        channels = obj.getnchannels()
        frame_rate = obj.getframerate()
        n_frames = obj.getnframes()

    print(f"      Channels  : {channels}")
    print(f"      Frame rate: {frame_rate} Hz")
    print(f"      Frames    : {n_frames}")

    sampling_freq, signal_data = wavfile.read(wav_path)

    # For stereo, use the left channel for analysis
    if channels == 2:
        signal_data = signal_data[:, 0]

    # Convert to float for plotting
    signal_float = signal_data.astype(np.float32)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
    fig.suptitle(f"Audio Analysis — {wav_path.split('/')[-1]}", fontsize=14)

    # Waveform
    time_axis = np.linspace(0, len(signal_float) / sampling_freq, num=len(signal_float))
    ax1.plot(time_axis, signal_float, linewidth=0.5, color="steelblue")
    ax1.set_title("Waveform")
    ax1.set_xlabel("Time (seconds)")
    ax1.set_ylabel("Amplitude")
    ax1.grid(True, alpha=0.3)

    # Spectrogram
    ax2.specgram(signal_float, Fs=sampling_freq, cmap="inferno")
    ax2.set_title("Spectrogram")
    ax2.set_xlabel("Time (seconds)")
    ax2.set_ylabel("Frequency (Hz)")

    plt.tight_layout()

    save_path = output_path if output_path.endswith(".png") else output_path + ".png"
    plt.savefig(save_path, bbox_inches="tight", dpi=150)
    plt.close(fig)
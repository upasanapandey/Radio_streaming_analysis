"""
Histogram_word_count.py — Build and save a word-frequency bar chart.

Reads a text file and plots the top N most frequent words as a histogram.
"""

from collections import Counter

import matplotlib.pyplot as plt


def histogram(txt_path: str, output_path: str, top_n: int = 20) -> None:
    """
    Build a word-frequency histogram from a text file and save it as a PNG.

    Args:
        txt_path    : Path to the input .txt file.
        output_path : Destination path for the image (without extension).
                      A .png file will be created at this path.
        top_n       : Number of top words to display (default: 20).
    """
    counts = _word_count(txt_path)

    if not counts:
        print(f"      ⚠ No words found in {txt_path} — skipping histogram.")
        return

    # Limit to top_n words
    most_common = dict(counts.most_common(top_n))
    labels = list(most_common.keys())
    values = list(most_common.values())

    fig, ax = plt.subplots(figsize=(12, 5))
    ax.bar(labels, values, color="steelblue", edgecolor="white")
    ax.set_xlabel("Word", fontsize=12)
    ax.set_ylabel("Count", fontsize=12)
    ax.set_title(f"Top {top_n} Word Frequencies — {txt_path.split('/')[-1]}", fontsize=13)
    plt.xticks(rotation=45, ha="right", fontsize=9)
    plt.tight_layout()

    save_path = output_path if output_path.endswith(".png") else output_path + ".png"
    plt.savefig(save_path, bbox_inches="tight", dpi=150)
    plt.close(fig)


def _word_count(txt_path: str) -> Counter:
    """Return a Counter of word frequencies from a text file."""
    with open(txt_path, "r", encoding="utf-8") as f:
        return Counter(f.read().lower().split())
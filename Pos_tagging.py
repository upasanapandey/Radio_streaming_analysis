"""
Pos_tagging.py — Text cleaning, POS tagging, and NLP analysis pipeline.

Reads a transcript text file, removes stopwords and digits,
applies NLTK POS tagging, then saves:
  - One .txt file per POS tag with words grouped by tag
  - A histogram chart per tag (via Histogram_word_count.py)
  - A word cloud per tag (via Word_cloud.py)
"""

import os
import re
import string

import nltk
from nltk import pos_tag, word_tokenize
from nltk.corpus import stopwords

from Histogram_word_count import histogram
from Word_cloud import wordcloud

# Download required NLTK data on first run
nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)
nltk.download("averaged_perceptron_tagger", quiet=True)
nltk.download("averaged_perceptron_tagger_eng", quiet=True)
nltk.download("stopwords", quiet=True)


def pos_tagging(transcript_path: str, output_dir: str) -> None:
    """
    Perform POS tagging on a transcript and generate per-tag word lists,
    histograms, and word clouds.

    Args:
        transcript_path : Path to the input .txt transcript file.
        output_dir      : Directory where per-tag output files will be saved.
                          Sub-folders 'histogram/' and 'wordcloud/' are created
                          automatically inside this directory.
    """
    os.makedirs(output_dir, exist_ok=True)
    hist_dir = os.path.join(output_dir, "histogram")
    wc_dir = os.path.join(output_dir, "wordcloud")
    os.makedirs(hist_dir, exist_ok=True)
    os.makedirs(wc_dir, exist_ok=True)

    stop_words = set(stopwords.words("english")) | set(string.punctuation) | {"'s", "n't"}

    with open(transcript_path, "r", encoding="utf-8") as f:
        raw = f.read()

    # Remove tokens that contain digits
    raw = re.sub(r"\w*\d\w*", "", raw)

    tokens = word_tokenize(raw)

    # Remove stopwords and punctuation
    filtered = [
        w for w in tokens
        if w.lower() not in stop_words and not w.startswith("'")
    ]

    if not filtered:
        print("      ⚠ No tokens remaining after filtering — skipping POS analysis.")
        return

    word_tag_pairs = pos_tag(filtered)

    # Collect unique POS tags (ignore punctuation tags)
    unique_tags = list(dict.fromkeys(
        tag for _, tag in word_tag_pairs
        if tag not in (".", ",", ":", "``", "''", "-LRB-", "-RRB-")
    ))

    # Write one file per tag
    for word, tag in word_tag_pairs:
        tag_file = os.path.join(output_dir, f"{tag}.txt")
        with open(tag_file, "a", encoding="utf-8") as f:
            f.write(word + " ")

    # Generate histogram and word cloud per tag
    for tag in unique_tags:
        tag_file = os.path.join(output_dir, f"{tag}.txt")
        if not os.path.exists(tag_file):
            continue
        try:
            histogram(tag_file, os.path.join(hist_dir, f"{tag}_hist"))
            wordcloud(tag_file, os.path.join(wc_dir, f"{tag}_wordcloud"))
        except Exception as e:
            print(f"      ⚠ Could not generate visuals for tag '{tag}': {e}")

    print(f"      ✓ POS analysis saved to {output_dir}")
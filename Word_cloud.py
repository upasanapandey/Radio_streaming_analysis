"""
Word_cloud.py — Generate and save a word cloud image from a text file.
"""

import matplotlib.pyplot as plt
import nltk
from nltk.corpus import stopwords
from wordcloud import WordCloud

nltk.download("stopwords", quiet=True)


def wordcloud(txt_path: str, output_path: str) -> None:
    """
    Generate a word cloud from a text file and save it as a PNG.

    Args:
        txt_path    : Path to the input .txt file.
        output_path : Destination path for the image (without extension).
                      A .png file will be created at this path.
    """
    with open(txt_path, "r", encoding="utf-8") as f:
        text = f.read()

    if not text.strip():
        print(f"      ⚠ Empty file {txt_path} — skipping word cloud.")
        return

    stop_words = set(stopwords.words("english"))

    wc = WordCloud(
        background_color="white",
        stopwords=stop_words,
        width=800,
        height=400,
        colormap="viridis",
        max_words=100,
    ).generate(text)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.imshow(wc, interpolation="bilinear")
    ax.axis("off")
    ax.set_title(txt_path.split("/")[-1].replace(".txt", ""), fontsize=12)
    plt.tight_layout()

    save_path = output_path if output_path.endswith(".png") else output_path + ".png"
    wc.to_file(save_path)
    plt.close(fig)
import string
import nltk
from nltk.corpus import gutenberg, stopwords
from nltk.probability import FreqDist
from nltk.stem import WordNetLemmatizer
import matplotlib.pyplot as plt

TEXT_ID = "chesterton-thursday.txt"  # Варіант 11


def main() -> None:
    words = list(gutenberg.words(TEXT_ID))
    alpha_words = [w.lower() for w in words if w.isalpha()]
    print("Total:", len(alpha_words), "Unique:", len(set(alpha_words)))

    top10_raw = FreqDist(alpha_words).most_common(10)
    stop_words = set(stopwords.words("english"))
    table = str.maketrans("", "", string.punctuation)
    cleaned = [w.translate(table).lower() for w in words if w.lower() not in stop_words]
    cleaned = [w for w in cleaned if w.isalpha() and len(w) > 1]
    top10_clean = FreqDist(cleaned).most_common(10)

    lemmatizer = WordNetLemmatizer()
    top10_lemma = FreqDist(lemmatizer.lemmatize(w) for w in cleaned).most_common(10)
    print("Top10 raw:", top10_raw)
    print("Top10 clean:", top10_clean)
    print("Top10 lemma:", top10_lemma)

    plt.figure(figsize=(8.5, 4.4))
    plt.bar([w for w, _ in top10_raw], [c for _, c in top10_raw])
    plt.title(f"Top-10 words ({TEXT_ID}, raw)")
    plt.tight_layout()
    plt.show()

    plt.figure(figsize=(8.5, 4.4))
    plt.bar([w for w, _ in top10_clean], [c for _, c in top10_clean])
    plt.title(f"Top-10 words ({TEXT_ID}, cleaned)")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()

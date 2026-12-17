import re

NORMALIZATION_MAP = {
    "samma": "semma",
    "semaya": "semma",
    "superr": "super",
    "nallaa": "nalla",
    "mokkaa": "mokka",
    "rombaa": "romba",
    "worstt": "worst",
    "boree": "bore"
}


def normalize_tanglish(text):
    words = text.split()
    normalized_words = []

    for word in words:
        cleaned_word = re.sub(r"(.)\1{2,}", r"\1\1", word.lower())
        normalized_word = NORMALIZATION_MAP.get(
            cleaned_word,
            cleaned_word
        )
        normalized_words.append(normalized_word)

    return " ".join(normalized_words)
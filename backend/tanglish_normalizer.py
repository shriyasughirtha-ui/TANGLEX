
import re

NORMALIZATION_MAP = {
    "samma": "semma",
    "semaya": "semma",
    "semmaa": "semma",
    "superr": "super",
    "nallaa": "nalla",
    "mokkaa": "mokka",
    "rombaa": "romba",
    "worstt": "worst",
    "boree": "bore",
}


def normalize_tanglish(text):
    def normalize_word(match):
        word = match.group(0).lower()

        # Reduce excessive repeated letters while preserving normal doubles.
        cleaned_word = re.sub(r"(.)\1{2,}", r"\1\1", word)

        return NORMALIZATION_MAP.get(cleaned_word, cleaned_word)

    # Normalize Latin words while preserving punctuation and spacing.
    return re.sub(r"[A-Za-z]+", normalize_word, text)

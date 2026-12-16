
import re
from collections import Counter

STOPWORDS = {
    "the", "is", "are", "was", "were", "a", "an", "and", "or",
    "but", "in", "on", "at", "to", "for", "of", "with", "this",
    "that", "it", "very", "really", "just", "have", "has",
    "romba", "oru", "intha", "antha", "irukku", "irundhuchu",
    "ah", "uh", "la", "nu", "than", "um", "but", "konjam",
    "enna", "naan", "nee", "avan", "ava", "ithu", "athu"
}


def extract_keywords(text, top_n=10):
    words = re.findall(r"[a-zA-Z]+", text.lower())

    filtered_words = [
        word for word in words
        if word not in STOPWORDS and len(word) > 2
    ]

    if not filtered_words:
        return []

    word_counts = Counter(filtered_words)

    ranked_words = sorted(
        word_counts.items(),
        key=lambda item: (-item[1], item[0])
    )

    return [
        {
            "keyword": word,
            "frequency": count
        }
        for word, count in ranked_words[:top_n]
    ]

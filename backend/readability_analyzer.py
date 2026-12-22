
import re


def analyze_readability(text):
    words = re.findall(r"[a-zA-Z]+", text.lower())

    sentences = [
        sentence.strip()
        for sentence in re.split(r"[.!?]+", text)
        if sentence.strip()
    ]

    word_count = len(words)
    sentence_count = len(sentences)

    if word_count == 0:
        return {
            "word_count": 0,
            "sentence_count": sentence_count,
            "average_word_length": 0,
            "average_sentence_length": 0,
            "complexity": "Not Available",
            "readability_score": 0
        }

    average_word_length = round(
        sum(len(word) for word in words) / word_count, 2
    )

    average_sentence_length = round(
        word_count / max(sentence_count, 1), 2
    )

    # Heuristic indicators, not a validated language readability formula.
    long_word_ratio = sum(len(word) > 8 for word in words) / word_count

    sentence_penalty = max(0, average_sentence_length - 12) * 2
    word_penalty = long_word_ratio * 30
    length_penalty = max(0, word_count - 40) * 0.5

    readability_score = round(
        max(0, min(100, 100 - sentence_penalty
                  - word_penalty - length_penalty)), 2
    )

    if readability_score >= 75:
        complexity = "Simple"
    elif readability_score >= 45:
        complexity = "Moderate"
    else:
        complexity = "Complex"

    return {
        "word_count": word_count,
        "sentence_count": sentence_count,
        "average_word_length": average_word_length,
        "average_sentence_length": average_sentence_length,
        "complexity": complexity,
        "readability_score": readability_score
    }

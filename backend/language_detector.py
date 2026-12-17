
import re

ENGLISH_WORDS = {
    "the", "is", "are", "was", "were", "a", "an", "and",
    "or", "but", "in", "on", "at", "to", "for", "of",
    "with", "this", "that", "it", "movie", "story",
    "acting", "music", "song", "good", "bad", "super",
    "awesome", "excellent", "boring", "nice", "very",
    "really", "beautiful", "performance", "climax"
}

TANGLISH_WORDS = {
    "intha", "indha", "antha", "andha", "romba",
    "semma", "nalla", "mokka", "irukku", "irundhuchu",
    "ah", "la", "nu", "than", "konjam", "padam",
    "enna", "naan", "nee", "avan", "ava", "paatu",
    "superr", "samma", "semaya", "nallaa"
}


def detect_language_ratio(text):
    words = re.findall(r"[a-zA-Z]+", text.lower())

    english_count = 0
    tanglish_count = 0

    for word in words:
        if word in TANGLISH_WORDS:
            tanglish_count += 1
        elif word in ENGLISH_WORDS:
            english_count += 1

    total_detected = english_count + tanglish_count

    if total_detected == 0:
        return {
            "english_count": 0,
            "tanglish_count": 0,
            "total_words": len(words),
            "total_detected": 0,
            "english_percentage": 0,
            "tanglish_percentage": 0
        }

    return {
        "english_count": english_count,
        "tanglish_count": tanglish_count,
        "total_words": len(words),
        "total_detected": total_detected,
        "english_percentage": round(
            english_count / total_detected * 100, 2
        ),
        "tanglish_percentage": round(
            tanglish_count / total_detected * 100, 2
        )
    }

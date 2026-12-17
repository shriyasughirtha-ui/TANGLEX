
import re

ENGLISH_WORDS = {
    "the", "is", "are", "was", "were", "a", "an",
    "and", "or", "but", "in", "on", "at", "to",
    "for", "of", "with", "this", "that", "it",
    "movie", "story", "acting", "music", "song",
    "good", "bad", "super", "awesome", "excellent",
    "boring", "nice", "very", "really", "beautiful",
    "performance", "climax", "interesting"
}

TANGLISH_WORDS = {
    "intha", "indha", "antha", "andha", "romba",
    "semma", "nalla", "mokka", "irukku", "irundhuchu",
    "ah", "la", "nu", "than", "konjam", "padam",
    "enna", "naan", "nee", "avan", "ava", "paatu",
    "superr", "samma", "semaya", "nallaa"
}


def detect_sentence_languages(text):
    sentences = [
        sentence.strip()
        for sentence in re.split(r"[.!?]+", text)
        if sentence.strip()
    ]

    results = []

    for sentence in sentences:
        words = re.findall(r"[a-zA-Z]+", sentence.lower())

        english_count = sum(
            1 for word in words if word in ENGLISH_WORDS
        )

        tanglish_count = sum(
            1 for word in words if word in TANGLISH_WORDS
        )

   
        if english_count > 0 and tanglish_count > 0:
            if tanglish_count >= 2 and english_count <= 1:
                language = "Tanglish"
            else:
                language = "Mixed"
        elif english_count > 0:
            language = "English"
        elif tanglish_count > 0:
            language = "Tanglish"
        else:
            language = "Unknown"


        results.append({
            "sentence": sentence,
            "language": language,
            "english_words": english_count,
            "tanglish_words": tanglish_count
        })

    return {
        "total_sentences": len(results),
        "sentences": results
    }

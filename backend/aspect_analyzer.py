
import re

ASPECT_KEYWORDS = {
    "Movie": ["movie", "padam", "film", "picture"],
    "Story": ["story", "screenplay", "plot", "kathai", "kadhai"],
    "Acting": [
        "acting", "actor", "actress", "performance",
        "nadippu", "hero", "heroine"
    ],
    "Music": ["music", "songs", "song", "bgm", "paatu", "paadal"],
    "Direction": ["direction", "director", "directed"],
    "Cinematography": [
        "cinematography", "visuals", "camera", "lighting"
    ],
    "Climax": ["climax", "ending", "finale", "mudivu"]
}

POSITIVE_WORDS = {
    "super", "awesome", "excellent", "good", "great",
    "semma", "nalla", "mass", "amazing", "fantastic",
    "love", "beautiful", "nice", "vera", "aruma"
}

NEGATIVE_WORDS = {
    "bad", "worst", "boring", "bore", "poor",
    "mokka", "waste", "disappointing", "terrible",
    "weak", "horrible", "irritating"
}

NEGATION_WORDS = {"not", "no", "never", "illa", "illai"}


def analyze_aspects(text):
    cleaned_text = re.sub(r"[^a-zA-Z\s]", " ", text.lower())
    clauses = re.split(r"\bbut\b|\band\b", cleaned_text)

    results = []

    for aspect, keywords in ASPECT_KEYWORDS.items():
        for clause in clauses:
            words = clause.split()

            if not any(keyword in words for keyword in keywords):
                continue

            positive_score = 0
            negative_score = 0

            for index, word in enumerate(words):
                negated = (
                    index > 0 and words[index - 1] in NEGATION_WORDS
                )

                if word in POSITIVE_WORDS:
                    if negated:
                        negative_score += 1
                    else:
                        positive_score += 1

                elif word in NEGATIVE_WORDS:
                    if negated:
                        positive_score += 1
                    else:
                        negative_score += 1

            if positive_score > negative_score:
                sentiment = "Positive"
            elif negative_score > positive_score:
                sentiment = "Negative"
            else:
                sentiment = "Neutral"

            results.append({
                "aspect": aspect,
                "sentiment": sentiment
            })
            break

    return results

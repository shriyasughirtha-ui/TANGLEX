
import re

ASPECT_KEYWORDS = {
    "Story": ["story", "screenplay", "plot", "kathai", "kadhai"],
    "Acting": ["acting", "actor", "actress", "performance", "nadippu", "hero", "heroine"],
    "Music": ["music", "songs", "song", "bgm", "paatu", "paadal"],
    "Direction": ["direction", "director", "directed"],
    "Cinematography": ["cinematography", "visuals", "camera", "lighting"],
    "Climax": ["climax", "ending", "finale", "mudivu"]
}

POSITIVE_WORDS = {
    "super", "awesome", "excellent", "good", "great",
    "semma", "nalla", "mass", "amazing", "fantastic",
    "love", "beautiful", "nice"
}

NEGATIVE_WORDS = {
    "bad", "worst", "boring", "bore", "poor",
    "mokka", "waste", "disappointing", "terrible",
    "weak", "horrible", "irritating"
}


def analyze_aspects(text):
    cleaned_text = re.sub(r"[^a-zA-Z\s]", " ", text.lower())
    clauses = re.split(r"\bbut\b|\band\b", cleaned_text)

    results = []

    for aspect, keywords in ASPECT_KEYWORDS.items():
        for clause in clauses:
            words = clause.split()

            if any(keyword in words for keyword in keywords):
                positive_score = sum(word in POSITIVE_WORDS for word in words)
                negative_score = sum(word in NEGATIVE_WORDS for word in words)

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

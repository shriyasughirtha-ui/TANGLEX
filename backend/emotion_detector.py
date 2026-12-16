
import re

EMOTION_KEYWORDS = {
    "Happiness": [
        "happy", "super", "awesome", "excellent", "love",
        "great", "semma", "sandhosham", "magizhchi",
        "nalla", "mass", "enjoy", "excited"
    ],
    "Sadness": [
        "sad", "cry", "upset", "lonely", "miss",
        "azhugai", "kastam", "sogam", "feeling bad",
        "hurt", "disappointed"
    ],
    "Anger": [
        "angry", "hate", "irritating", "worst", "annoyed",
        "kovam", "erichal", "kadupu", "tension", "mad"
    ],
    "Fear": [
        "scared", "afraid", "fear", "nervous", "worried",
        "bayam", "anxiety", "terrified", "panic"
    ],
    "Surprise": [
        "surprised", "unexpected", "shocked", "wow",
        "amazing", "unbelievable", "aachariyam"
    ]
}


def detect_emotion(text):
    cleaned_text = re.sub(r"[^a-zA-Z\s]", " ", text.lower())
    words = cleaned_text.split()
    normalized_text = " ".join(words)

    scores = {}

    for emotion, keywords in EMOTION_KEYWORDS.items():
        score = 0

        for keyword in keywords:
            if " " in keyword:
                if keyword in normalized_text:
                    score += 1
            elif keyword in words:
                score += 1

        scores[emotion] = score

    highest_score = max(scores.values())

    if highest_score == 0:
        predicted_emotion = "Neutral"
    else:
        predicted_emotion = max(
            scores,
            key=scores.get
        )

    total_score = sum(scores.values())

    if total_score == 0:
        confidence = 100.0
    else:
        confidence = round(
            (highest_score / total_score) * 100,
            2
        )

    return {
        "predicted_emotion": predicted_emotion,
        "confidence": confidence,
        "emotion_scores": scores
    }

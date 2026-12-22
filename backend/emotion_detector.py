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
        "hurt", "disappointed", "bore", "mokka"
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

NEGATION_WORDS = {
    "not", "no", "never", "illa", "illai", "without"
}


def detect_emotion(text):
    cleaned_text = re.sub(r"[^a-zA-Z\s]", " ", text.lower())
    words = cleaned_text.split()
    normalized_text = " ".join(words)

    scores = {emotion: 0 for emotion in EMOTION_KEYWORDS}

    for emotion, keywords in EMOTION_KEYWORDS.items():
        for keyword in keywords:
            if " " in keyword:
                if keyword in normalized_text:
                    scores[emotion] += 1
            elif keyword in words:
                scores[emotion] += 1

    # Handle simple negation before positive emotion words.
    for index, word in enumerate(words):
        if word in EMOTION_KEYWORDS["Happiness"]:
            if index > 0 and words[index - 1] in NEGATION_WORDS:
                scores["Happiness"] = max(
                    0, scores["Happiness"] - 1
                )
                scores["Sadness"] += 1

    highest_score = max(scores.values())
    total_score = sum(scores.values())

    if highest_score == 0:
        predicted_emotion = "Neutral"
        confidence = 0.0
    else:
        top_emotions = [
            emotion
            for emotion, score in scores.items()
            if score == highest_score
        ]

        if len(top_emotions) > 1:
            predicted_emotion = "Mixed"
        else:
            predicted_emotion = top_emotions[0]

        confidence = round(
            (highest_score / total_score) * 100, 2
        )

    return {
        "predicted_emotion": predicted_emotion,
        "confidence": confidence,
        "emotion_scores": scores
    }
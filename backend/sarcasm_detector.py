
import re

POSITIVE_WORDS = {
    "super", "semma", "awesome", "excellent",
    "great", "wow", "nice", "vera", "mass"
}

NEGATIVE_WORDS = {
    "waste", "mokka", "worst", "boring",
    "bad", "terrible", "kevalam", "poda"
}

SARCASM_PHRASES = {
    "wow super",
    "semma performance",
    "vera level",
    "great job"
}


def detect_sarcasm(text):
    cleaned_text = re.sub(r"[^a-zA-Z\s]", "", text.lower())
    words = cleaned_text.split()

    positive_found = [
        word for word in words if word in POSITIVE_WORDS
    ]

    negative_found = [
        word for word in words if word in NEGATIVE_WORDS
    ]

    phrase_found = [
        phrase for phrase in SARCASM_PHRASES
        if phrase in cleaned_text
    ]

    sarcasm_detected = bool(
        positive_found and negative_found
    )

    if sarcasm_detected:
        explanation = (
            "Positive expressions appear together with "
            "negative words, which may indicate sarcasm."
        )
    elif phrase_found:
        explanation = (
            "A potentially sarcastic expression was found. "
            "More context is needed to confirm sarcasm."
        )
    else:
        explanation = (
            "No clear sarcasm indicators were found."
        )

    return {
        "sarcasm_detected": sarcasm_detected,
        "positive_words": positive_found,
        "negative_words": negative_found,
        "sarcasm_phrases": phrase_found,
        "explanation": explanation
    }

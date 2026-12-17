
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

MODEL_PATH = "models/tanglex-muril-experiment-2"

tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)

model = AutoModelForSequenceClassification.from_pretrained(
    MODEL_PATH
)

model.eval()


def predict_muril_sentiment(text):
    text = text.strip()

    if not text:
        raise ValueError("Text cannot be empty.")

    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        padding=True,
        max_length=128
    )

    with torch.no_grad():
        outputs = model(**inputs)

    probabilities = torch.softmax(outputs.logits, dim=1)[0]

    predicted_id = torch.argmax(probabilities).item()

    label = model.config.id2label[predicted_id]

    return {
        "sentiment": label,
        "confidence": round(probabilities[predicted_id].item() * 100, 2),
        "probabilities": {
            model.config.id2label[i]: round(probabilities[i].item() * 100, 2)
            for i in range(len(probabilities))
        }
    }

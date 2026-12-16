
import os
import torch
import pandas as pd
import numpy as np

from transformers import AutoTokenizer, AutoModelForSequenceClassification
from torch.utils.data import Dataset, DataLoader
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(BASE_DIR, "models", "muril_best_fp16.pt")
TEST_PATH = os.path.join(BASE_DIR, "dataset", "processed", "test.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "evaluation", "results")

os.makedirs(OUTPUT_DIR, exist_ok=True)

device = torch.device("cpu")

label2id = {
    "Positive": 0,
    "Negative": 1,
    "Mixed_feelings": 2
}

id2label = {
    0: "Positive",
    1: "Negative",
    2: "Mixed_feelings"
}

print("Loading test dataset...")

test_df = pd.read_csv(TEST_PATH)

test_df["sentiment"] = test_df["sentiment"].astype(str).str.strip()

if not test_df["sentiment"].isin(label2id).all():
    raise ValueError("Unknown sentiment labels found in test dataset.")

print("Test samples:", len(test_df))

class SentimentDataset(Dataset):

    def __init__(self, dataframe, tokenizer, max_length=128):
        self.texts = dataframe["text"].astype(str).tolist()
        self.labels = dataframe["sentiment"].map(label2id).tolist()
        self.tokenizer = tokenizer
        self.max_length = max_length

    def __len__(self):
        return len(self.texts)

    def __getitem__(self, index):
        encoding = self.tokenizer(
            self.texts[index],
            truncation=True,
            padding="max_length",
            max_length=self.max_length,
            return_tensors="pt"
        )

        return {
            "input_ids": encoding["input_ids"].squeeze(0),
            "attention_mask": encoding["attention_mask"].squeeze(0),
            "labels": torch.tensor(self.labels[index], dtype=torch.long)
        }

print("\nLoading tokenizer...")

tokenizer = AutoTokenizer.from_pretrained("google/muril-base-cased")

print("Loading classification architecture...")

model = AutoModelForSequenceClassification.from_pretrained(
    "google/muril-base-cased",
    num_labels=3
)

print("Loading trained checkpoint...")

checkpoint = torch.load(
    MODEL_PATH,
    map_location="cpu",
    weights_only=True
)

model.load_state_dict(checkpoint, strict=True)

model.to(device)
model.eval()

print("Trained MuRIL checkpoint loaded successfully!")

test_dataset = SentimentDataset(test_df, tokenizer)

test_loader = DataLoader(
    test_dataset,
    batch_size=4,
    shuffle=False
)

all_preds = []
all_labels = []

print("\nStarting test evaluation...")

with torch.inference_mode():

    for batch_index, batch in enumerate(test_loader):

        input_ids = batch["input_ids"].to(device)
        attention_mask = batch["attention_mask"].to(device)

        outputs = model(
            input_ids=input_ids,
            attention_mask=attention_mask
        )

        predictions = torch.argmax(outputs.logits, dim=1)

        all_preds.extend(predictions.cpu().numpy())
        all_labels.extend(batch["labels"].numpy())

        if (batch_index + 1) % 50 == 0:
            print("Processed batches:", batch_index + 1, "/", len(test_loader))

accuracy = accuracy_score(all_labels, all_preds)

macro_f1 = f1_score(
    all_labels,
    all_preds,
    average="macro"
)

report = classification_report(
    all_labels,
    all_preds,
    labels=[0, 1, 2],
    target_names=["Positive", "Negative", "Mixed_feelings"],
    digits=4,
    zero_division=0
)

matrix = confusion_matrix(
    all_labels,
    all_preds,
    labels=[0, 1, 2]
)

print("\n========== MuRIL TEST RESULTS ==========")
print("Accuracy:", round(accuracy, 4))
print("Macro F1:", round(macro_f1, 4))
print("\nClassification Report:")
print(report)
print("\nConfusion Matrix:")
print(matrix)

results_df = test_df.copy()

results_df["actual_sentiment"] = results_df["sentiment"]
results_df["predicted_sentiment"] = [id2label[p] for p in all_preds]

results_df.to_csv(
    os.path.join(OUTPUT_DIR, "muril_test_predictions.csv"),
    index=False
)

with open(
    os.path.join(OUTPUT_DIR, "muril_classification_report.txt"),
    "w",
    encoding="utf-8"
) as file:
    file.write("MuRIL Test Evaluation\n\n")
    file.write("Accuracy: " + str(accuracy) + "\n")
    file.write("Macro F1: " + str(macro_f1) + "\n\n")
    file.write(report)
    file.write("\nConfusion Matrix:\n")
    file.write(np.array2string(matrix))

print("\nEvaluation completed!")
print("Results saved in:", OUTPUT_DIR)

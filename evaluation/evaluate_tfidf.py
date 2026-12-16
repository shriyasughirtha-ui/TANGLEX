
import os
import joblib
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TEST_PATH = os.path.join(BASE_DIR, "dataset", "processed", "test.csv")
MODEL_DIR = os.path.join(BASE_DIR, "models")
OUTPUT_DIR = os.path.join(BASE_DIR, "evaluation", "results")

os.makedirs(OUTPUT_DIR, exist_ok=True)

model_files = [
    "tfidf_auto_weighted.joblib",
    "tfidf_char_baseline.joblib",
    "tfidf_combined_baseline.joblib",
    "tfidf_logistic_baseline.joblib",
    "tfidf_svm_baseline.joblib",
    "tfidf_weighted_baseline.joblib"
]

labels = ["Positive", "Negative", "Mixed_feelings"]

print("Loading test dataset...")

test_df = pd.read_csv(TEST_PATH)

texts = test_df["text"].astype(str).tolist()
actual = test_df["sentiment"].astype(str).str.strip()

if not actual.isin(labels).all():
    raise ValueError("Unknown sentiment labels found!")

print("Test samples:", len(test_df))

comparison = [
    {
        "Model": "MuRIL",
        "Accuracy": 0.6348,
        "Macro Precision": 0.3478,
        "Macro Recall": 0.4262,
        "Macro F1": 0.3721
    }
]

all_predictions = pd.DataFrame({
    "text": texts,
    "actual_sentiment": actual
})

report_path = os.path.join(
    OUTPUT_DIR,
    "tfidf_classification_reports.txt"
)

with open(report_path, "w", encoding="utf-8") as report_file:

    for model_file in model_files:

        print("\nEvaluating:", model_file)

        model_path = os.path.join(MODEL_DIR, model_file)
        model = joblib.load(model_path)

        predictions = model.predict(texts)

        accuracy = accuracy_score(actual, predictions)

        precision = precision_score(
            actual,
            predictions,
            labels=labels,
            average="macro",
            zero_division=0
        )

        recall = recall_score(
            actual,
            predictions,
            labels=labels,
            average="macro",
            zero_division=0
        )

        macro_f1 = f1_score(
            actual,
            predictions,
            labels=labels,
            average="macro",
            zero_division=0
        )

        model_name = model_file.replace(".joblib", "")

        comparison.append({
            "Model": model_name,
            "Accuracy": accuracy,
            "Macro Precision": precision,
            "Macro Recall": recall,
            "Macro F1": macro_f1
        })

        all_predictions[model_name] = predictions

        report = classification_report(
            actual,
            predictions,
            labels=labels,
            target_names=labels,
            digits=4,
            zero_division=0
        )

        matrix = confusion_matrix(
            actual,
            predictions,
            labels=labels
        )

        report_file.write("\n" + "=" * 55 + "\n")
        report_file.write(model_name + "\n\n")
        report_file.write(report)
        report_file.write("\nConfusion Matrix:\n")
        report_file.write(str(matrix) + "\n")

        print("Accuracy:", round(accuracy, 4))
        print("Macro F1:", round(macro_f1, 4))

comparison_df = pd.DataFrame(comparison)

comparison_df = comparison_df.sort_values(
    by="Macro F1",
    ascending=False
)

comparison_df.to_csv(
    os.path.join(OUTPUT_DIR, "model_comparison.csv"),
    index=False
)

all_predictions.to_csv(
    os.path.join(OUTPUT_DIR, "tfidf_test_predictions.csv"),
    index=False
)

print("\n========== MODEL COMPARISON ==========")
print(comparison_df.to_string(index=False))

print("\nEvaluation completed!")
print("Results saved in:", OUTPUT_DIR)

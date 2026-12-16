
import pandas as pd
import joblib

print("Loading trained model...")

model = joblib.load("models/tfidf_logistic_baseline.joblib")

val_df = pd.read_csv("dataset/processed/validation.csv")

X_val = val_df["text"].astype(str)
y_true = val_df["sentiment"]

print("Predicting validation sentiments...")

y_pred = model.predict(X_val)
probabilities = model.predict_proba(X_val)

results = pd.DataFrame({
    "text": X_val,
    "actual_sentiment": y_true,
    "predicted_sentiment": y_pred,
    "confidence": probabilities.max(axis=1)
})

errors = results[
    results["actual_sentiment"] != results["predicted_sentiment"]
].copy()

errors.to_csv(
    "evaluation/results/baseline_errors.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nERROR ANALYSIS")
print("----------------")
print("Total validation samples:", len(results))
print("Incorrect predictions:", len(errors))
print("Correct predictions:", len(results) - len(errors))

print("\nERRORS BY ACTUAL SENTIMENT")
print("--------------------------")
print(errors["actual_sentiment"].value_counts())

print("\nMOST COMMON MISCLASSIFICATIONS")
print("-------------------------------")
print(
    errors.groupby(
        ["actual_sentiment", "predicted_sentiment"]
    ).size().sort_values(ascending=False)
)

print("\nSAMPLE INCORRECT PREDICTIONS")
print("----------------------------")
print(
    errors[
        ["text", "actual_sentiment", "predicted_sentiment"]
    ].head(15).to_string(index=False)
)

print("\nError analysis saved!")
print("File: evaluation/results/baseline_errors.csv")

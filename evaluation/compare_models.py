
import pandas as pd

results = {
    "Model": [
        "Word TF-IDF + Logistic Regression",
        "Character TF-IDF + Logistic Regression",
        "Combined Word + Character TF-IDF",
        "Custom Weighted Logistic Regression",
        "Automatically Weighted Logistic Regression",
        "Combined TF-IDF + Linear SVM"
    ],
    "Accuracy": [
        62.62,
        63.13,
        65.06,
        71.11,
        65.06,
        68.67
    ],
    "Macro_F1": [
        0.4673,
        0.4766,
        0.4771,
        0.4618,
        0.4771,
        0.4415
    ]
}

df = pd.DataFrame(results)

df = df.sort_values(
    by="Macro_F1",
    ascending=False
)

print("\nTANGLEX MODEL COMPARISON")
print("------------------------")
print(df.to_string(index=False))

df.to_csv(
    "evaluation/results/baseline_comparison.csv",
    index=False
)

print("\nComparison report updated!")

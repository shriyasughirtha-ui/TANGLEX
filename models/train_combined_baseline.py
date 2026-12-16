
import pandas as pd
import joblib

from sklearn.pipeline import Pipeline, FeatureUnion
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, classification_report

print("Loading datasets...")

train_df = pd.read_csv("dataset/processed/train.csv")
val_df = pd.read_csv("dataset/processed/validation.csv")

X_train = train_df["text"].astype(str)
y_train = train_df["sentiment"]

X_val = val_df["text"].astype(str)
y_val = val_df["sentiment"]

print("Training samples:", len(X_train))
print("Validation samples:", len(X_val))

print("\nBuilding combined TF-IDF model...")

features = FeatureUnion([
    (
        "word",
        TfidfVectorizer(
            analyzer="word",
            ngram_range=(1, 2),
            max_features=30000,
            min_df=2,
            sublinear_tf=True
        )
    ),
    (
        "char",
        TfidfVectorizer(
            analyzer="char",
            ngram_range=(2, 5),
            max_features=50000,
            min_df=2,
            sublinear_tf=True
        )
    )
])

model = Pipeline([
    ("features", features),
    (
        "classifier",
        LogisticRegression(
            max_iter=1000,
            class_weight="balanced",
            random_state=42
        )
    )
])

print("\nTraining model...")
model.fit(X_train, y_train)

print("Training completed!")

print("\nEvaluating on validation data...")

predictions = model.predict(X_val)

accuracy = accuracy_score(y_val, predictions)
macro_f1 = f1_score(y_val, predictions, average="macro")

print("\nCOMBINED MODEL RESULTS")
print("----------------------")
print("Validation Accuracy:", round(accuracy * 100, 2), "%")
print("Validation Macro F1:", round(macro_f1, 4))

print("\nCLASSIFICATION REPORT")
print("---------------------")
print(classification_report(
    y_val,
    predictions,
    zero_division=0
))

joblib.dump(model, "models/tfidf_combined_baseline.joblib")

print("\nCombined model saved!")
print("Location: models/tfidf_combined_baseline.joblib")

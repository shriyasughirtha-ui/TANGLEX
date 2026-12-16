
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

features = FeatureUnion([
    (
        "word",
        TfidfVectorizer(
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
            max_iter=1500,
            class_weight="balanced",
            random_state=42
        )
    )
])

print("\nTraining automatically weighted model...")
model.fit(X_train, y_train)

predictions = model.predict(X_val)

print("\nAUTOMATICALLY WEIGHTED RESULTS")
print("--------------------------------")
print("Accuracy:", round(accuracy_score(y_val, predictions) * 100, 2), "%")
print("Macro F1:", round(f1_score(y_val, predictions, average="macro"), 4))

print("\nCLASSIFICATION REPORT")
print("---------------------")
print(classification_report(y_val, predictions, zero_division=0))

joblib.dump(model, "models/tfidf_auto_weighted.joblib")

print("\nModel saved successfully!")

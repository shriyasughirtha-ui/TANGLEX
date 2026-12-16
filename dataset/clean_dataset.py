
import pandas as pd

input_path = "dataset/raw/TamilSentiMix.csv"
output_path = "dataset/processed/TamilSentiMix_cleaned.csv"
review_path = "dataset/processed/duplicate_conflicts.csv"

df = pd.read_csv(
    input_path,
    sep="\t",
    header=None,
    names=["sentiment", "text"],
    encoding="utf-8-sig"
)

df["sentiment"] = df["sentiment"].str.strip()
df["text"] = df["text"].str.strip()

print("Original dataset:", len(df))

df = df.dropna(subset=["sentiment", "text"])
df = df[df["text"] != ""]

print("After removing empty rows:", len(df))

valid_labels = ["Positive", "Negative", "Mixed_feelings"]

df = df[df["sentiment"].isin(valid_labels)].copy()

print("After selecting sentiment labels:", len(df))

duplicate_groups = df.groupby("text")["sentiment"].agg(
    ["count", "nunique"]
)

conflict_texts = duplicate_groups[
    duplicate_groups["nunique"] > 1
].index

conflicts = df[df["text"].isin(conflict_texts)]

conflicts.to_csv(review_path, index=False, encoding="utf-8-sig")

print("Conflicting rows saved:", len(conflicts))

df = df[~df["text"].isin(conflict_texts)]

df = df.drop_duplicates(subset=["text"])

df.to_csv(output_path, index=False, encoding="utf-8-sig")

print("\nCLEANING COMPLETED")
print("------------------")
print("Final samples:", len(df))
print("\nFinal sentiment counts:")
print(df["sentiment"].value_counts())

print("\nCleaned dataset saved:", output_path)
print("Conflict review saved:", review_path)

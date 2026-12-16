
import pandas as pd

print("Loading TamilSentiMix dataset...")

file_path = "dataset/raw/TamilSentiMix.csv"

df = pd.read_csv(
    file_path,
    sep="\t",
    header=None,
    names=["sentiment", "text"],
    encoding="utf-8-sig"
)

df["sentiment"] = df["sentiment"].str.strip()
df["text"] = df["text"].str.strip()

print("\nDATASET INFORMATION")
print("-------------------")
print("Total samples:", len(df))
print("Total columns:", len(df.columns))
print("Column names:", df.columns.tolist())

print("\nSENTIMENT LABEL COUNTS")
print("----------------------")
print(df["sentiment"].value_counts())

print("\nMISSING VALUES")
print("--------------")
print(df.isnull().sum())

print("\nDUPLICATE ROWS")
print("--------------")
print(df.duplicated().sum())

print("\nFIRST 10 SAMPLES")
print("----------------")
print(df.head(10).to_string(index=False))

print("\nSAMPLE SENTENCES BY SENTIMENT")
print("-----------------------------")

for label in df["sentiment"].dropna().unique():
    print("\n", label)
    print(df[df["sentiment"] == label]["text"].head(3).to_string(index=False))

print("\nDATASET EXPLORATION COMPLETED!")

print("\nSENTIMENT DISTRIBUTION (%)")
print("---------------------------")
print((df["sentiment"].value_counts(normalize=True) * 100).round(2))

print("\nEMPTY TEXT ROWS")
print("----------------")
print((df["text"].str.strip() == "").sum())

print("\nDUPLICATE TEXTS")
print("----------------")
print(df["text"].duplicated().sum())

print("\nUNIQUE SENTIMENT LABELS")
print("-----------------------")
print(df["sentiment"].unique().tolist())

print("\nTEXT LENGTH STATISTICS")
print("----------------------")
print(df["text"].str.split().str.len().describe())

print("\nDUPLICATE SENTENCE ANALYSIS")
print("---------------------------")

duplicate_groups = df.groupby("text")["sentiment"].agg(
    ["count", "nunique", "unique"]
)

duplicate_groups = duplicate_groups[duplicate_groups["count"] > 1]

print("Repeated sentence groups:", len(duplicate_groups))

conflicts = duplicate_groups[duplicate_groups["nunique"] > 1]

print("Sentences with conflicting labels:", len(conflicts))

print("\nCONFLICTING SENTENCE EXAMPLES")
print("-----------------------------")
print(conflicts.head(10).to_string())



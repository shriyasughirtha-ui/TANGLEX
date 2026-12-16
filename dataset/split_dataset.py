
import pandas as pd

input_path = "dataset/processed/TamilSentiMix_cleaned.csv"

df = pd.read_csv(input_path)

print("Total samples:", len(df))

train_parts = []
val_parts = []
test_parts = []

for label in df["sentiment"].unique():

    group = df[df["sentiment"] == label].sample(
        frac=1,
        random_state=42
    )

    train_end = int(len(group) * 0.70)
    val_end = train_end + int(len(group) * 0.15)

    train_parts.append(group.iloc[:train_end])
    val_parts.append(group.iloc[train_end:val_end])
    test_parts.append(group.iloc[val_end:])

train_df = pd.concat(train_parts).sample(frac=1, random_state=42)
val_df = pd.concat(val_parts).sample(frac=1, random_state=42)
test_df = pd.concat(test_parts).sample(frac=1, random_state=42)

train_df.to_csv(
    "dataset/processed/train.csv",
    index=False,
    encoding="utf-8-sig"
)

val_df.to_csv(
    "dataset/processed/validation.csv",
    index=False,
    encoding="utf-8-sig"
)

test_df.to_csv(
    "dataset/processed/test.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nDATASET SPLIT COMPLETED")
print("-----------------------")

for name, data in [
    ("Training", train_df),
    ("Validation", val_df),
    ("Testing", test_df)
]:
    print(f"\n{name} samples: {len(data)}")
    print(data["sentiment"].value_counts())

print("\nTOTAL:", len(train_df) + len(val_df) + len(test_df))
print("\nAll three files saved successfully!")

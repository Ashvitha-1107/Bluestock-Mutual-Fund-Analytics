import pandas as pd

file_path = "data/raw/1788499982615-f9647ab2-10_benchmark_indices.csv"

df = pd.read_csv(file_path)

# Convert date
df["date"] = pd.to_datetime(
    df["date"],
    format="%Y-%m-%d",
    errors="coerce"
)

# Convert closing value to numeric
df["close_value"] = pd.to_numeric(
    df["close_value"],
    errors="coerce"
)

# Remove invalid records
df = df.dropna()

df = df[df["close_value"] > 0]

# Remove duplicates
df = df.drop_duplicates()

# Sort data
df = df.sort_values(
    by=["index_name", "date"]
)

# Save cleaned dataset
df.to_csv(
    "data/processed/benchmark_indices_cleaned.csv",
    index=False
)

print("Benchmark indices cleaned successfully!")
print("Final Shape:", df.shape)
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Rows:", df.duplicated().sum())
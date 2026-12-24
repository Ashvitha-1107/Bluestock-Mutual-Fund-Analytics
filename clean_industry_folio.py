import pandas as pd

file_path = "data/raw/1788499985036-da4a0c4a-06_industry_folio_count.csv"

df = pd.read_csv(file_path)

# Convert month to datetime
df["month"] = pd.to_datetime(
    df["month"],
    format="%Y-%m",
    errors="coerce"
)

# Convert numeric columns
numeric_columns = [
    "total_folios_crore",
    "equity_folios_crore",
    "debt_folios_crore",
    "hybrid_folios_crore",
    "others_folios_crore"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Remove invalid records
df = df.dropna()

# Ensure folio counts are non-negative
df = df[
    (df[numeric_columns] >= 0).all(axis=1)
]

# Remove duplicate rows
df = df.drop_duplicates()

# Sort by month
df = df.sort_values("month")

# Save cleaned dataset
df.to_csv(
    "data/processed/industry_folio_count_cleaned.csv",
    index=False
)

print("Industry Folio Count cleaned successfully!")
print("Final Shape:", df.shape)
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Rows:", df.duplicated().sum())
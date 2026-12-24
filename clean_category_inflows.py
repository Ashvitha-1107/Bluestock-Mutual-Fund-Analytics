import pandas as pd

file_path = "data/raw/1788499984721-4b860901-05_category_inflows.csv"

df = pd.read_csv(file_path)

# Convert month to datetime
df["month"] = pd.to_datetime(
    df["month"],
    format="%Y-%m",
    errors="coerce"
)

# Convert inflow to numeric
df["net_inflow_crore"] = pd.to_numeric(
    df["net_inflow_crore"],
    errors="coerce"
)

# Standardise category names
df["category"] = df["category"].str.strip()

# Remove invalid records
df = df.dropna()

# Remove duplicates
df = df.drop_duplicates()

# Sort records
df = df.sort_values(
    by=["month", "category"]
)

# Save cleaned dataset
df.to_csv(
    "data/processed/category_inflows_cleaned.csv",
    index=False
)

print("Category Inflows cleaned successfully!")
print("Final Shape:", df.shape)
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Rows:", df.duplicated().sum())
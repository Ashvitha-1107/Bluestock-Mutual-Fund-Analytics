import pandas as pd

file_path = "data/raw/1788499982117-e3d6ab98-09_portfolio_holdings.csv"

df = pd.read_csv(file_path)

# Convert portfolio date
df["portfolio_date"] = pd.to_datetime(
    df["portfolio_date"],
    format="%Y-%m-%d",
    errors="coerce"
)

# Convert numeric columns
numeric_columns = [
    "amfi_code",
    "weight_pct",
    "market_value_cr",
    "current_price_inr"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Remove invalid records
df = df.dropna()

df = df[
    (df["weight_pct"] > 0) &
    (df["market_value_cr"] > 0) &
    (df["current_price_inr"] > 0)
]

# Remove duplicates
df = df.drop_duplicates()

# Sort records
df = df.sort_values(
    by=["amfi_code", "portfolio_date"]
)

# Save cleaned dataset
df.to_csv(
    "data/processed/portfolio_holdings_cleaned.csv",
    index=False
)

print("Portfolio holdings cleaned successfully!")
print("Final Shape:", df.shape)
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Rows:", df.duplicated().sum())
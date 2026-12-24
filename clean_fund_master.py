import pandas as pd

file_path = "data/raw/1788499983024-b042c300-01_fund_master.csv"

df = pd.read_csv(file_path)

# Convert date
df["launch_date"] = pd.to_datetime(
    df["launch_date"],
    format="%Y-%m-%d",
    errors="coerce"
)

# Convert numeric columns
numeric_columns = [
    "amfi_code",
    "expense_ratio_pct",
    "exit_load_pct",
    "min_sip_amount",
    "min_lumpsum_amount"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Remove records with missing essential values
df = df.dropna(subset=[
    "amfi_code",
    "scheme_name",
    "fund_house",
    "launch_date"
])

# Validate numeric values
df = df[
    (df["expense_ratio_pct"] >= 0) &
    (df["exit_load_pct"] >= 0) &
    (df["min_sip_amount"] > 0) &
    (df["min_lumpsum_amount"] > 0)
]

# Remove duplicate AMFI codes
df = df.drop_duplicates(subset=["amfi_code"])

# Sort by AMFI code
df = df.sort_values("amfi_code")

# Save cleaned dataset
df.to_csv(
    "data/processed/fund_master_cleaned.csv",
    index=False
)

print("Fund Master cleaned successfully!")
print("Final Shape:", df.shape)
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate AMFI Codes:", df["amfi_code"].duplicated().sum())
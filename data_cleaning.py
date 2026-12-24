import pandas as pd
from pathlib import Path

# File paths
raw_file = Path("data/raw/1788499983331-4389156d-02_nav_history.csv")
processed_folder = Path("data/processed")

# Create processed folder if it doesn't exist
processed_folder.mkdir(parents=True, exist_ok=True)

# Load NAV history
df = pd.read_csv(raw_file)

# Check date conversion
print("\n--- DATE CONVERSION CHECK ---")

parsed_dates = pd.to_datetime(
    df["date"],
    errors="coerce"
)

print("Original date count:", len(df))
print("Successfully parsed dates:", parsed_dates.notna().sum())
print("Invalid dates:", parsed_dates.isna().sum())

print("\nOriginal date examples:")
print(df["date"].sample(10).tolist())

print("\nParsed date examples:")
print(parsed_dates.sample(10).tolist())

print("\n--- NAV DATA QUALITY CHECK ---")

print("Missing values:")
print(df.isnull().sum())

print("\nUnique AMFI codes:", df["amfi_code"].nunique())

print("\nDuplicate rows:", df.duplicated().sum())

print(
    "Duplicate AMFI code + date:",
    df.duplicated(subset=["amfi_code", "date"]).sum()
)

print("\nNAV values:")
print(df["nav"].describe())

print("\nDate examples:")
print(df["date"].head(10))

print("Original NAV dataset shape:", df.shape)
print(df.head())

# Convert date column to datetime
df["date"] = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="coerce")

# Convert NAV to numeric
df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

# Sort by AMFI code and date
df = df.sort_values(["amfi_code", "date"])

# Remove duplicate records
df = df.drop_duplicates()

# Remove invalid dates
df = df.dropna(subset=["date", "amfi_code"])

# Forward-fill missing NAV within each fund
df["nav"] = df.groupby("amfi_code")["nav"].ffill()

# Keep only positive NAV values
df = df[df["nav"] > 0]

# Save cleaned dataset
output_file = processed_folder / "nav_history_cleaned.csv"
df.to_csv(output_file, index=False)

print("\nCleaned NAV dataset shape:", df.shape)
print("Saved to:", output_file)
print(df.head())

# Load investor transactions
transactions_file = "data/raw/1788499980509-304c1255-08_investor_transactions.csv"

transactions = pd.read_csv(transactions_file)

print("\n--- INVESTOR TRANSACTIONS ---")
print("Shape:", transactions.shape)

print("\nColumn names:")
print(transactions.columns.tolist())

print("\nData types:")
print(transactions.dtypes)

print("\nFirst 5 rows:")
print(transactions.head())

# Check investor transaction data quality

print("\n--- TRANSACTION DATA QUALITY CHECK ---")

print("\nMissing values:")
print(transactions.isnull().sum())

print("\nTransaction types:")
print(transactions["transaction_type"].value_counts())

print("\nKYC status values:")
print(transactions["kyc_status"].value_counts())

print("\nTransaction amount summary:")
print(transactions["amount_inr"].describe())

print("\nInvalid or zero amounts:")
print((transactions["amount_inr"] <= 0).sum())

print("\nDate format examples:")
print(transactions["transaction_date"].head(10))

# Clean investor transactions

transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"],
    format="%Y-%m-%d",
    errors="coerce"
)

# Standardise transaction types
transactions["transaction_type"] = (
    transactions["transaction_type"].str.strip().str.title()
)

# Standardise KYC status
transactions["transaction_type"] = (
    transactions["transaction_type"].str.strip().str.upper()
)

transactions["transaction_type"] = transactions["transaction_type"].replace({
    "LUMPSUM": "Lumpsum",
    "REDEMPTION": "Redemption"
})

# Remove invalid records
transactions = transactions.dropna(
    subset=["transaction_date", "transaction_type", "amount_inr"]
)

transactions = transactions[transactions["amount_inr"] > 0]

# Save cleaned dataset
transactions.to_csv(
    "data/processed/investor_transactions_cleaned.csv",
    index=False
)

print("\n--- TRANSACTIONS CLEANING COMPLETE ---")
print("Cleaned shape:", transactions.shape)
print("Saved to: data/processed/investor_transactions_cleaned.csv")
print(transactions.head())

# Load scheme performance dataset

performance_file = "data/raw/1788499985420-bb134abf-07_scheme_performance.csv"

performance = pd.read_csv(performance_file)

print("\n--- SCHEME PERFORMANCE ---")
print("Shape:", performance.shape)

print("\nColumn names:")
print(performance.columns.tolist())

print("\nData types:")
print(performance.dtypes)

print("\nFirst 5 rows:")
print(performance.head().to_string())

# Scheme performance data quality checks

print("\n--- PERFORMANCE DATA QUALITY CHECK ---")

print("\nMissing values:")
print(performance.isnull().sum())

# Check numeric columns
numeric_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "expense_ratio_pct"
]

print("\nNon-numeric values:")
for column in numeric_columns:
    converted = pd.to_numeric(performance[column], errors="coerce")
    print(column, ":", converted.isnull().sum())

# Check expense ratio range
print("\nExpense ratio summary:")
print(performance["expense_ratio_pct"].describe())

print("\nExpense ratios outside 0.1% to 2.5%:")
print(
    performance[
        (performance["expense_ratio_pct"] < 0.1) |
        (performance["expense_ratio_pct"] > 2.5)
    ][["scheme_name", "expense_ratio_pct"]]
)

# Check duplicate schemes
print("\nDuplicate AMFI codes:", performance["amfi_code"].duplicated().sum())

# Clean scheme performance dataset

# Convert numeric columns safely
for column in numeric_columns:
    performance[column] = pd.to_numeric(
        performance[column],
        errors="coerce"
    )

# Remove records with missing essential values
performance = performance.dropna(
    subset=["amfi_code", "scheme_name", "expense_ratio_pct"]
)

# Flag unusual expense ratios
performance["expense_ratio_flag"] = (
    (performance["expense_ratio_pct"] < 0.1) |
    (performance["expense_ratio_pct"] > 2.5)
)

# Save cleaned dataset
performance.to_csv(
    "data/processed/scheme_performance_cleaned.csv",
    index=False
)

print("\n--- PERFORMANCE CLEANING COMPLETE ---")
print("Cleaned shape:", performance.shape)
print("Flagged expense ratios:", performance["expense_ratio_flag"].sum())
print("Saved to: data/processed/scheme_performance_cleaned.csv")

# Inspect AUM dataset

aum_file = "data/raw/1788499984134-b0cbf625-03_aum_by_fund_house.csv"

aum = pd.read_csv(aum_file)

print("\n--- AUM DATASET ---")
print("Shape:", aum.shape)

print("\nColumn names:")
print(aum.columns.tolist())

print("\nData types:")
print(aum.dtypes)

print("\nFirst 5 rows:")
print(aum.head().to_string())

# Clean AUM dataset

aum["date"] = pd.to_datetime(
    aum["date"],
    format="%Y-%m-%d",
    errors="coerce"
)

aum["aum_lakh_crore"] = pd.to_numeric(
    aum["aum_lakh_crore"], errors="coerce"
)

aum["aum_crore"] = pd.to_numeric(
    aum["aum_crore"], errors="coerce"
)

aum["num_schemes"] = pd.to_numeric(
    aum["num_schemes"], errors="coerce"
)

aum = aum.dropna()

aum = aum[
    (aum["aum_crore"] > 0) &
    (aum["num_schemes"] > 0)
]

aum.to_csv(
    "data/processed/aum_by_fund_house_cleaned.csv",
    index=False
)

print("\n--- AUM CLEANING COMPLETE ---")
print("Cleaned shape:", aum.shape)
print("Saved to: data/processed/aum_by_fund_house_cleaned.csv")
print(aum.head())
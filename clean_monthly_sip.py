import pandas as pd

file_path = "data/raw/1788499984405-d702a6c6-04_monthly_sip_inflows.csv"

df = pd.read_csv(file_path)

# Convert month to datetime
df["month"] = pd.to_datetime(
    df["month"],
    format="%Y-%m",
    errors="coerce"
)

# Convert numeric columns
numeric_columns = [
    "sip_inflow_crore",
    "active_sip_accounts_crore",
    "new_sip_accounts_lakh",
    "sip_aum_lakh_crore",
    "yoy_growth_pct"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Remove records with invalid essential values
df = df.dropna(subset=[
    "month",
    "sip_inflow_crore",
    "active_sip_accounts_crore",
    "new_sip_accounts_lakh",
    "sip_aum_lakh_crore"
])

# Validate non-negative values
df = df[
    (df["sip_inflow_crore"] >= 0) &
    (df["active_sip_accounts_crore"] >= 0) &
    (df["new_sip_accounts_lakh"] >= 0) &
    (df["sip_aum_lakh_crore"] >= 0)
]

# Remove duplicate rows
df = df.drop_duplicates()

# Sort by month
df = df.sort_values("month")

# Save cleaned dataset
df.to_csv(
    "data/processed/monthly_sip_inflows_cleaned.csv",
    index=False
)

print("Monthly SIP Inflows cleaned successfully!")
print("Final Shape:", df.shape)
print("Missing Values:")
print(df.isnull().sum())
print("Duplicate Rows:", df.duplicated().sum())
import pandas as pd
import sqlite3

# Connect to database
connection = sqlite3.connect("bluestock_mf.db")

# Load cleaned datasets
funds = pd.read_csv("data/raw/1788499983024-b042c300-01_fund_master.csv")

nav = pd.read_csv("data/processed/nav_history_cleaned.csv")
transactions = pd.read_csv("data/processed/investor_transactions_cleaned.csv")
performance = pd.read_csv("data/processed/scheme_performance_cleaned.csv")
aum = pd.read_csv("data/processed/aum_by_fund_house_cleaned.csv")

print("All datasets loaded successfully!")

print("\nDataset shapes:")
print("Funds:", funds.shape)
print("NAV:", nav.shape)
print("Transactions:", transactions.shape)
print("Performance:", performance.shape)
print("AUM:", aum.shape)

print("\nFund Master columns:")
print(funds.columns.tolist())

print("\nFund Master sample:")
print(funds.head(3))

from sqlalchemy import create_engine

# Prepare Fund Master data
fund_dim = funds[
    ["amfi_code", "scheme_name", "fund_house",
     "category", "plan", "risk_category"]
].rename(columns={"risk_category": "risk_grade"})

# Connect using SQLAlchemy
engine = create_engine("sqlite:///bluestock_mf.db")

# Check whether data is already loaded
existing_count = pd.read_sql_query(
    "SELECT COUNT(*) AS count FROM dim_fund", engine
).iloc[0, 0]

if existing_count == 0:
    fund_dim.to_sql(
        "dim_fund", con=engine, if_exists="append", index=False
    )
    print("\nFund Master loaded successfully!")
else:
    print("\nFund Master is already loaded. Skipping insertion.")

# Verify row count
count = pd.read_sql_query(
    "SELECT COUNT(*) AS count FROM dim_fund", engine
).iloc[0, 0]

print("Total records in dim_fund:", count)

engine.dispose()

# Prepare unique dates
all_dates = pd.concat([
    nav["date"],
    transactions["transaction_date"],
    aum["date"]
]).dropna()

all_dates = pd.to_datetime(all_dates).drop_duplicates().sort_values()

# Create Date Dimension
date_dim = pd.DataFrame({
    "full_date": all_dates.dt.strftime("%Y-%m-%d")
})

date_dim["date_id"] = pd.to_datetime(
    date_dim["full_date"]
).dt.strftime("%Y%m%d").astype(int)

date_dim["year"] = pd.to_datetime(date_dim["full_date"]).dt.year
date_dim["quarter"] = pd.to_datetime(date_dim["full_date"]).dt.quarter
date_dim["month"] = pd.to_datetime(date_dim["full_date"]).dt.month
date_dim["month_name"] = pd.to_datetime(date_dim["full_date"]).dt.month_name()
date_dim["day"] = pd.to_datetime(date_dim["full_date"]).dt.day

# Arrange columns according to database schema
date_dim = date_dim[
    ["date_id", "full_date", "year", "quarter",
     "month", "month_name", "day"]
]

# Load into SQLite
existing_dates = pd.read_sql_query(
    "SELECT COUNT(*) AS count FROM dim_date", engine
).iloc[0, 0]

if existing_dates == 0:
    date_dim.to_sql(
        "dim_date", con=engine, if_exists="append", index=False
    )
    print("\nDate Dimension loaded successfully!")
else:
    print("\nDate Dimension is already loaded. Skipping insertion.")

print("Total records in dim_date:",
      pd.read_sql_query(
          "SELECT COUNT(*) AS count FROM dim_date", engine
      ).iloc[0, 0])

# Prepare NAV data
nav_fact = nav.copy()

nav_fact["date"] = pd.to_datetime(
    nav_fact["date"]
).dt.strftime("%Y-%m-%d")

# Map dates to date_id
date_mapping = date_dim[["full_date", "date_id"]]

nav_fact = nav_fact.merge(
    date_mapping,
    left_on="date",
    right_on="full_date",
    how="left"
)

# Select required columns
nav_fact = nav_fact[
    ["amfi_code", "date_id", "nav"]
]

# Load NAV data
existing_nav = pd.read_sql_query(
    "SELECT COUNT(*) AS count FROM fact_nav", engine
).iloc[0, 0]

if existing_nav == 0:
    nav_fact.to_sql(
        "fact_nav", con=engine, if_exists="append", index=False
    )
    print("\nNAV data loaded successfully!")
else:
    print("\nNAV data is already loaded. Skipping insertion.")

print(
    "Total records in fact_nav:",
    pd.read_sql_query(
        "SELECT COUNT(*) AS count FROM fact_nav", engine
    ).iloc[0, 0]
)

# Prepare transaction data
transaction_fact = transactions.copy()

transaction_fact["transaction_date"] = pd.to_datetime(
    transaction_fact["transaction_date"]
).dt.strftime("%Y-%m-%d")

# Map transaction dates to date_id
transaction_fact = transaction_fact.merge(
    date_dim[["full_date", "date_id"]],
    left_on="transaction_date",
    right_on="full_date",
    how="left"
)

# Select required columns
transaction_fact = transaction_fact[
    [
        "investor_id",
        "amfi_code",
        "date_id",
        "transaction_type",
        "amount_inr",
        "state",
        "city",
        "city_tier",
        "age_group",
        "gender",
        "annual_income_lakh",
        "payment_mode",
        "kyc_status"
    ]
]

# Load into SQLite
existing_transactions = pd.read_sql_query(
    "SELECT COUNT(*) AS count FROM fact_transactions", engine
).iloc[0, 0]

if existing_transactions == 0:
    transaction_fact.to_sql(
        "fact_transactions",
        con=engine,
        if_exists="append",
        index=False
    )
    print("\nInvestor transactions loaded successfully!")
else:
    print("\nTransactions are already loaded. Skipping insertion.")

print(
    "Total records in fact_transactions:",
    pd.read_sql_query(
        "SELECT COUNT(*) AS count FROM fact_transactions", engine
    ).iloc[0, 0]
)

# Prepare performance data
performance_fact = performance[
    [
        "amfi_code",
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
        "expense_ratio_pct",
        "aum_crore",
        "morningstar_rating",
        "risk_grade"
    ]
].copy()

# Load into SQLite
existing_performance = pd.read_sql_query(
    "SELECT COUNT(*) AS count FROM fact_performance", engine
).iloc[0, 0]

if existing_performance == 0:
    performance_fact.to_sql(
        "fact_performance",
        con=engine,
        if_exists="append",
        index=False
    )
    print("\nScheme Performance loaded successfully!")
else:
    print("\nPerformance data is already loaded. Skipping insertion.")

print(
    "Total records in fact_performance:",
    pd.read_sql_query(
        "SELECT COUNT(*) AS count FROM fact_performance", engine
    ).iloc[0, 0]
)

# Prepare AUM data
aum_fact = aum.copy()

aum_fact["date"] = pd.to_datetime(
    aum_fact["date"]
).dt.strftime("%Y-%m-%d")

# Map dates to date_id
aum_fact = aum_fact.merge(
    date_dim[["full_date", "date_id"]],
    left_on="date",
    right_on="full_date",
    how="left"
)

# Select required columns
aum_fact = aum_fact[
    [
        "fund_house",
        "date_id",
        "aum_crore",
        "aum_lakh_crore",
        "num_schemes"
    ]
]

# Load into SQLite
existing_aum = pd.read_sql_query(
    "SELECT COUNT(*) AS count FROM fact_aum", engine
).iloc[0, 0]

if existing_aum == 0:
    aum_fact.to_sql(
        "fact_aum",
        con=engine,
        if_exists="append",
        index=False
    )
    print("\nAUM data loaded successfully!")
else:
    print("\nAUM data is already loaded. Skipping insertion.")

print(
    "Total records in fact_aum:",
    pd.read_sql_query(
        "SELECT COUNT(*) AS count FROM fact_aum", engine
    ).iloc[0, 0]
)

# Final database verification
print("\n========== DATABASE VERIFICATION ==========")

tables = [
    "dim_fund",
    "dim_date",
    "fact_nav",
    "fact_transactions",
    "fact_performance",
    "fact_aum"
]

for table in tables:
    result = pd.read_sql_query(
        f"SELECT COUNT(*) AS total FROM {table}", engine
    )
    print(f"{table}: {result.iloc[0, 0]} records")

print("\nDatabase verification completed!")

connection.close()
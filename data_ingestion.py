import pandas as pd
import os

folder = "data/raw"

for file in os.listdir(folder):

    if file.endswith(".csv") and not file.endswith("_nav.csv"):

        path = os.path.join(folder, file)

        print("\n" + "=" * 60)
        print("FILE:", file)

        df = pd.read_csv(path)

        print("\nShape:")
        print(df.shape)

        print("\nData Types:")
        print(df.dtypes)

        print("\nFirst 5 Rows:")
        print(df.head())

        import pandas as pd

file_path = "data/raw/1788499983024-b042c300-01_fund_master.csv"

df = pd.read_csv(file_path)

print("\nUnique Fund Houses:")
print(df["fund_house"].unique())

print("\nUnique Categories:")
print(df["category"].unique())

print("\nUnique Sub-Categories:")
print(df["sub_category"].unique())

print("\nUnique Risk Categories:")
print(df["risk_category"].unique())

print("\nTotal AMFI Codes:")
print(df["amfi_code"].nunique())

import pandas as pd

fund_master = pd.read_csv(
    "data/raw/1788499983024-b042c300-01_fund_master.csv"
)

nav_history = pd.read_csv(
    "data/raw/1788499983331-4389156d-02_nav_history.csv"
)

fund_codes = set(fund_master["amfi_code"])
nav_codes = set(nav_history["amfi_code"])

missing_codes = fund_codes - nav_codes

print("\nAMFI CODE VALIDATION")
print("Total fund master codes:", len(fund_codes))
print("Total NAV history codes:", len(nav_codes))
print("Missing AMFI codes:", missing_codes)
print("Number of missing codes:", len(missing_codes))
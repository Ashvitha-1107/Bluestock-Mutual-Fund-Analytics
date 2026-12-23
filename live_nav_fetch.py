
import requests
import pandas as pd

# HDFC Top 100 Direct NAV API
url = "https://api.mfapi.in/mf/125497"

# Fetch data from API
response = requests.get(url)

# Check whether request was successful
response.raise_for_status()

# Convert response into JSON
data = response.json()

# Extract NAV records
nav_data = data["data"]

# Convert into DataFrame
df = pd.DataFrame(nav_data)

# Save as CSV
df.to_csv("data/raw/hdfc_nav.csv", index=False)

print("NAV data fetched successfully!")
print(df.head())

import time

schemes = {
    "sbi_bluechip": "119551",
    "icici_bluechip": "120503",
    "nippon_large_cap": "118632",
    "axis_bluechip": "119092",
    "kotak_bluechip": "120841"
}

for name, code in schemes.items():

    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)
    response.raise_for_status()

    data = response.json()

    df = pd.DataFrame(data["data"])

    df.to_csv(f"data/raw/{name}_nav.csv", index=False)

    print(f"{name} NAV data fetched successfully!")

    time.sleep(1)

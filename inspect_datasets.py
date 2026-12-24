import pandas as pd
import os

folder = "data/raw"

print("Starting dataset inspection...")

print("Current folder:", os.getcwd())
print("Raw folder exists:", os.path.exists(folder))

files = os.listdir(folder)

print("Files found:", files)

for filename in files:
    if filename.endswith(".csv"):
        path = os.path.join(folder, filename)

        df = pd.read_csv(path)

        print("\nFILE:", filename)
        print("Shape:", df.shape)
        print("Columns:", df.columns.tolist())
        print("Data types:")
        print(df.dtypes)

print("\nInspection completed!")
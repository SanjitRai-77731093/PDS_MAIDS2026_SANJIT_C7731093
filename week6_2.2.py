import os
import pandas as pd
from pathlib import Path

git
#Task 1 :File Handling the Professional Way
try:
    df = pd.read_csv("missing_file.csv")

except FileNotFoundError:
    print("File does not exist.")

try:
    df = pd.read_csv("data.csv")

except Exception as e:
    print("Something went wrong:", e)

#Task 2: Working Directory & File Paths (Real-World Skill)

print(os.getcwd())
# Change directory: creating a new folder inside project directory.
os.chdir("data")

file_path = Path("data.csv")
df = pd.read_csv(file_path)
print(df)

#Task 3: Data Validation After Reading
df = pd.read_csv("data.csv")
df.shape
df.info()
df.isna().sum()
df.dtypes

#Task 4: JSON Normalization
import json
data = {
"user": {
"name": "Alice",
"scores": [80, 90, 85]
}
}
pd.json_normalize(data)

# Task 5: Automating File Processing
# Folder containing CSV files
sample_data_path = "C:Users/Sanjit/OneDrive - Leeds Beckett University/PDS_MAIDS2026_SANJIT_C7731093"
# Find all CSV files in the folder
files = [
    os.path.join(sample_data_path, f)
    for f in os.listdir(sample_data_path)
    if f.endswith(".csv")
]

# Read all CSV files
dfs = [pd.read_csv(file) for file in files]

# Combine all datasets
if dfs:
    combined = pd.concat(dfs, ignore_index=True)
    print(combined)
else:
    print("No CSV files found in the directory to concatenate.")

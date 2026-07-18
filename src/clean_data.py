import json
import pandas as pd
from pathlib import Path

# ----------------------------------------
# Find the project root directory
# ----------------------------------------
project_root = Path(__file__).resolve().parent.parent

# ----------------------------------------
# Read the raw JSON file
# ----------------------------------------
json_file = project_root / "data" / "raw_models.json"

with open(json_file, "r") as file:
    data = json.load(file)

# ----------------------------------------
# Check the data
# ----------------------------------------
print("Data Type:", type(data))
print("Number of Models:", len(data))

# ----------------------------------------
# Create an empty list to store cleaned data
# ----------------------------------------
records = []

# ----------------------------------------
# Extract only the required fields
# ----------------------------------------
for model in data:
    records.append({
        "model_name": model.get("id"),
        "downloads": model.get("downloads"),
        "likes": model.get("likes"),
        "pipeline": model.get("pipeline_tag"),
        "library": model.get("library_name"),
        "created_at": model.get("createdAt"),
        "tags": model.get("tags", []),
        "private": model.get("private"),
        "trending_score": model.get("trendingScore")
    })

# ----------------------------------------
# Create DataFrame
# ----------------------------------------
df = pd.DataFrame(records)

# ----------------------------------------
# Convert created_at to datetime
# ----------------------------------------
df["created_at"] = pd.to_datetime(df["created_at"])

# ----------------------------------------
# Feature Engineering
# ----------------------------------------

# Extract year
df["created_year"] = df["created_at"].dt.year

# Extract month name
df["created_month"] = df["created_at"].dt.month_name()

# Split organization and model name
split_columns = df["model_name"].str.split("/", n=1, expand=True)

df["organization"] = split_columns[0]
df["model"] = split_columns[1]

# Count number of tags
df["tag_count"] = df["tags"].apply(len)

# Extract license from tags
df["license"] = df["tags"].apply(
    lambda tags: next(
        (tag.replace("license:", "") for tag in tags if tag.startswith("license:")),
        None
    )
)

# Extract region from tags
df["region"] = df["tags"].apply(
    lambda tags: next(
        (tag.replace("region:", "") for tag in tags if tag.startswith("region:")),
        None
    )
)

# ----------------------------------------
# Display first few rows
# ----------------------------------------
print("\nFirst 5 Rows:")
print(df.head())

# ----------------------------------------
# Display dataset information
# ----------------------------------------
print("\nDataset Info:")
print(df.info())

# ----------------------------------------
# Save cleaned dataset
# ----------------------------------------
csv_file = project_root / "data" / "ai_models.csv"

df.to_csv(csv_file, index=False)

print("\n✅ CSV saved successfully!")
print(f"Location: {csv_file}")
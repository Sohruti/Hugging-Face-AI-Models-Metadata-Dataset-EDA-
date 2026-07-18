import requests
import json
from pathlib import Path

# API URL
url = "https://huggingface.co/api/models"

# Send GET request
response = requests.get(url)

# Convert response to Python
data = response.json()

# Inspect the data
print(type(data))
print(len(data))
print(json.dumps(data[0], indent=4))

# Find the project root
project_root = Path(__file__).resolve().parent.parent

# Create data folder if it doesn't exist
data_folder = project_root / "data"
data_folder.mkdir(exist_ok=True)

# Save the JSON
with open(data_folder / "raw_models.json", "w") as file:
    json.dump(data, file, indent=4)

print("✅ Raw JSON saved successfully!")
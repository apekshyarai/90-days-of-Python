"""Exercise 6 — Dataset metadata
Create this Python structure:
dataset = {    "name": "customer_churn",    "rows": 5000,    "columns": 18,    "features": ["age", "income", "tenure"],    "cleaned": True}

Save it as:
dataset_metadata.json

Then read the file back into Python.

After loading it, print:
Dataset: customer_churn
Rows: 5000
Features:
age
income
tenure

Use a loop for the features.
"""

import json
from pathlib import Path

file_path = Path(__file__).parent / "dataset_metadata.json"

dataset= {"name":"customer_churn", "rows": 5000, "columns": 18, "features": ["age", "income", "tenure"], "cleaned": True} 

with open(file_path, "w") as file: 
    json.dump(dataset, file, indent=4)

with open(file_path, "r") as file :
    dataset= json.load(file)

print("Dataset:", dataset["name"])
print("Rows:",dataset["rows"] )

print("Features:")
for item in dataset["features"]: 
    print(item)







    
"""Exercise 8 — Final Engineering Challenge ⭐
Build a small experiment-management program.

Create this structure in Python:
experiment = {    "experiment_id": 1,    "model": "RandomForestClassifier",    "parameters": {        "n_estimators": 200,        "max_depth": 10    },    "metrics": {        "accuracy": 0.94,        "precision": 0.92,        "recall": 0.90    },    "features": [        "age",        "income",        "account_age"    ],    "completed": True}

Your program must:
1. Save it into:
experiment.json

2. Format the file with indent=4.
3. Read experiment.json back into Python.
4. Print the model name.
5. Print n_estimators.
6. Print the accuracy.
7. Loop through and print every feature.
8. Print:
Experiment completed: True

The important part is that the values must come from the JSON file you loaded — not by manually typing the values again.
"""

import json
from pathlib import Path

file_path = Path(__file__).parent / "experiment.json"

experiment = {    "experiment_id": 1,    "model": "RandomForestClassifier",    "parameters": {        "n_estimators": 200,        "max_depth": 10    },    "metrics": {        "accuracy": 0.94,        "precision": 0.92,        "recall": 0.90    },    "features": [        "age",        "income",        "account_age"    ],    "completed":True}



with open(file_path, "w") as file  :
    json.dump(experiment, file, indent= 4)

with open(file_path, "r") as file: 
    experiment= json.load(file)

print("Model name:", experiment["model"])
print("n_estimators:", experiment["parameters"]["n_estimators"])
print("accuracy:", experiment["metrics"]["accuracy"])  

print("Features:")
for item in experiment["features"]:
    print(item)

print("Experiment completed: ", experiment["completed"])
    



    
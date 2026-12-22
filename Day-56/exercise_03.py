"""Exercise 3 — Format JSON nicely
Create:
experiment = {    "model": "Random Forest",    "trees": 100,    "training": True,    "notes": None}

Convert it to JSON using:
indent=4

Print the formatted JSON.

Pay attention to how:
TrueNone

change in JSON.
"""

import json 

experiment= {"model": "Random Forest", "trees": 100, "training": True, "notes": None}

result= json.dumps(experiment, indent=4)
print(result)
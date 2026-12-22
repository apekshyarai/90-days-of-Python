"""Exercise 2 — JSON string to Python dictionary
Start with this JSON string:
data = '{"model": "Linear Regression", "accuracy": 0.91}'

Convert it into a Python object.

Then print:
Linear Regression
0.91

Access the values using dictionary keys.
"""

import json

data= '{"model": "Linear Regression", "accuracy": 0.91}'

result= json.loads(data)
print(result["model"])
print(result["accuracy"])
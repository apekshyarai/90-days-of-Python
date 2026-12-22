"""Exercise 1 — Python dictionary to JSON string
Create:
student = {    "name": "Apekshya",    "major": "Computer Science",    "year": 2027}

Convert it into a JSON string using json.dumps().

Print:
1. the result
2. its type
Your type should show:
<class 'str'>
"""

import json

student = {    "name": "Apekshya",    "major": "Computer Science",    "year": 2027}

result= json.dumps(student)
print(result)
print(type(result))
"""Exercise 7 — Handle invalid JSON safely
Start with:
bad_json = '{"name": "Apekshya", "score": 95'

Notice the JSON is incomplete.

Try to parse it with json.loads().

Use:
try:    ...except json.JSONDecodeError:    ...

If parsing fails, print:
Invalid JSON data

Your program should not crash.
"""

import json

bad_json= '{"name": "Apekshya", "score":95'

try:
    json.loads(bad_json)
    
except json.JSONDecodeError:
    print("Invalid JSON data")
    
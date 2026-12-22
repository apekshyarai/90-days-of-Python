# Day 56 — JSON

## 1. What is JSON?

**JSON = JavaScript Object Notation**

JSON is a text-based format used to **store and transfer structured data**.

It is commonly used for:

- API responses
- configuration files
- application settings
- dataset metadata
- ML experiment information
- communication between programs

Example JSON:

```json
{
    "name": "Apekshya",
    "career": "Machine Learning Engineer",
    "skills": ["Python", "SQL", "C++"]
}
```

Python has a built-in module for working with JSON:

```python
import json
```

---

# 2. Python Object → JSON String

Use:

```python
json.dumps()
```

`json.dumps()` converts a Python object into a **JSON-formatted string**.

Example:

```python
import json

student = {
    "name": "Apekshya",
    "score": 95
}

result = json.dumps(student)

print(result)
print(type(result))
```

Output:

```text
{"name": "Apekshya", "score": 95}
<class 'str'>
```

Flow:

```text
Python object
     ↓
json.dumps()
     ↓
JSON string
```

### Remember

The **s** in `dumps()` can help you remember:

```text
dumps → string
```

---

# 3. JSON String → Python Object

Use:

```python
json.loads()
```

`json.loads()` parses JSON text and converts it into a Python object.

Example:

```python
import json

data = '{"name": "Apekshya", "score": 95}'

student = json.loads(data)

print(student)
print(type(student))
```

Output:

```text
{'name': 'Apekshya', 'score': 95}
<class 'dict'>
```

Flow:

```text
JSON string
     ↓
json.loads()
     ↓
Python object
```

---

# 4. What is a JSON String?

A JSON string is JSON data stored as text inside a Python string.

Example:

```python
data = '{"model": "Linear Regression", "accuracy": 0.91}'
```

Here:

```text
' ... '
```

The outer single quotes make the entire value a **Python string**.

Inside:

```json
"model"
"Linear Regression"
"accuracy"
```

JSON uses **double quotes** for property names and string values.

### Important

JSON does **not** have to be written on one line.

Whitespace and indentation are allowed.

For example, this is also valid JSON:

```json
{
    "model": "Linear Regression",
    "accuracy": 0.91
}
```

---

# 5. `dump()` vs `dumps()`

These names are very similar, so remember what destination each one uses.

## `json.dumps()`

Converts a Python object into a JSON **string**.

```python
result = json.dumps(data)
```

Think:

```text
dumps → string
```

---

## `json.dump()`

Writes a Python object as JSON into an **open file**.

Example:

```python
with open("student.json", "w") as file:
    json.dump(data, file)
```

Important:

```python
open("student.json", "w")
```

opens the file in write mode and creates it if it does not already exist.

Then:

```python
json.dump(data, file)
```

writes JSON data into that file.

Flow:

```text
Python object
     ↓
json.dump()
     ↓
JSON file
```

---

# 6. `load()` vs `loads()`

These perform the reverse operation.

## `json.loads()`

Reads JSON from a **string**.

```python
data = json.loads(json_string)
```

Think:

```text
loads → string
```

---

## `json.load()`

Reads JSON from an **open file**.

```python
with open("student.json", "r") as file:
    data = json.load(file)
```

The file must already exist before opening it in `"r"` mode.

Flow:

```text
JSON file
    ↓
json.load()
    ↓
Python object
```

---

# 7. The Four Core JSON Methods

These are the most important methods from Day 56:

```text
json.dumps()
Python object → JSON string

json.loads()
JSON string → Python object

json.dump()
Python object → JSON file

json.load()
JSON file → Python object
```

Easy memory trick:

```text
s = string

dumps → string
loads → string

dump → file
load → file
```

---

# 8. Python ↔ JSON Type Mapping

Python and JSON use slightly different names for some data types.

| Python | JSON |
|---|---|
| `dict` | object |
| `list` | array |
| `str` | string |
| `int` / `float` | number |
| `True` | true |
| `False` | false |
| `None` | null |

Example Python:

```python
data = {
    "active": True,
    "finished": False,
    "notes": None
}
```

After converting to JSON:

```json
{
    "active": true,
    "finished": false,
    "notes": null
}
```

Notice:

```text
Python          JSON

True      →     true
False     →     false
None      →     null
```

`json.dumps()` and `json.loads()` handle these conversions automatically.

---

# 9. Making JSON Readable with `indent`

Without formatting:

```python
json.dumps(data)
```

may produce:

```json
{"name": "Apekshya", "score": 95, "active": true}
```

To make JSON easier to read:

```python
json.dumps(data, indent=4)
```

Example:

```python
import json

student = {
    "name": "Apekshya",
    "score": 95,
    "active": True
}

result = json.dumps(student, indent=4)

print(result)
```

Output:

```json
{
    "name": "Apekshya",
    "score": 95,
    "active": true
}
```

`indent=4` adds readable indentation.

---

# 10. Writing Formatted JSON to a File

Example:

```python
import json

config = {
    "model": "Neural Network",
    "learning_rate": 0.001,
    "epochs": 50
}

with open("config.json", "w") as file:
    json.dump(config, file, indent=4)
```

This combines:

- file handling
- dictionaries
- JSON

The resulting file might contain:

```json
{
    "model": "Neural Network",
    "learning_rate": 0.001,
    "epochs": 50
}
```

---

# 11. Reading JSON From a File

Example:

```python
import json

with open("config.json", "r") as file:
    data = json.load(file)
```

After `json.load()` finishes, `data` is now a normal Python object.

For example:

```python
print(data["model"])
```

Output:

```text
Neural Network
```

---

# 12. Accessing Nested JSON Data

JSON can contain nested objects.

Example:

```python
experiment = {
    "model": "RandomForestClassifier",
    "parameters": {
        "n_estimators": 200,
        "max_depth": 10
    }
}
```

To access:

```python
print(experiment["parameters"]["n_estimators"])
```

Output:

```text
200
```

Think of it as moving deeper through dictionary keys:

```text
experiment
    ↓
"parameters"
    ↓
"n_estimators"
```

---

# 13. JSON Lists / Arrays

JSON can also contain lists.

Python:

```python
data = {
    "features": ["age", "income", "tenure"]
}
```

Access the list:

```python
features = data["features"]
```

Loop through it:

```python
for feature in data["features"]:
    print(feature)
```

Output:

```text
age
income
tenure
```

---

# 14. Valid vs Invalid JSON

Valid JSON:

```json
{
    "name": "Apekshya"
}
```

Invalid JSON:

```text
{'name': 'Apekshya'}
```

Why?

JSON requires double quotes around property names and string values.

This is valid:

```json
"name"
```

This is not valid JSON syntax:

```text
'name'
```

---

# 15. Handling Invalid JSON Safely

Trying to parse invalid JSON can raise:

```python
json.JSONDecodeError
```

This means:

> Python attempted to decode JSON text, but the JSON syntax was invalid.

Example:

```python
import json

bad_json = '{"name": "Apekshya", "score": 95'

try:
    data = json.loads(bad_json)

except json.JSONDecodeError:
    print("Invalid JSON data")
```

Instead of crashing, the program prints:

```text
Invalid JSON data
```

---

# 16. `try` and `except`

`try` and `except` allow a program to handle expected errors safely.

Basic structure:

```python
try:
    # code that might cause an error

except SomeError:
    # what to do if that error occurs
```

For JSON:

```python
try:
    data = json.loads(text)

except json.JSONDecodeError:
    print("Invalid JSON")
```

Whenever possible, catch the **specific error** instead of using a completely general `except:`.

---

# 17. Why JSON Matters in Machine Learning

JSON is commonly useful in ML engineering for things such as:

### Model configuration

```json
{
    "learning_rate": 0.001,
    "epochs": 50,
    "batch_size": 32
}
```

### Dataset metadata

```json
{
    "dataset": "customer_churn",
    "rows": 5000,
    "columns": 18
}
```

### Experiment tracking

```json
{
    "model": "RandomForestClassifier",
    "accuracy": 0.94,
    "completed": true
}
```

This keeps information structured and easy for programs to read.

---

# 18. Day 56 Quick Reference

## Convert Python → JSON string

```python
json.dumps(data)
```

## Convert JSON string → Python

```python
json.loads(text)
```

## Save Python data → JSON file

```python
with open("data.json", "w") as file:
    json.dump(data, file, indent=4)
```

## Load JSON file → Python

```python
with open("data.json", "r") as file:
    data = json.load(file)
```

## Nicely formatted JSON

```python
indent=4
```

## Handle invalid JSON

```python
try:
    data = json.loads(text)

except json.JSONDecodeError:
    print("Invalid JSON")
```

---

# Key Takeaways

```text
JSON = structured text format

import json

dumps() → Python object → JSON string
loads() → JSON string → Python object

dump()  → Python object → JSON file
load()  → JSON file → Python object

indent=4 → readable formatting

Python True  → JSON true
Python False → JSON false
Python None  → JSON null

json.JSONDecodeError
→ invalid JSON syntax
```
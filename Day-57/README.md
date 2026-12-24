# Day 57 — CSV in Python

*90 Days of Python · Month 2 · Data Processing*

CSV (Comma-Separated Values) is a text format for storing tabular data. In this lesson, I practiced reading, writing, analyzing and filtering CSV datasets using Python's standard library.

## Contents

- [1. CSV fundamentals](#1-csv-fundamentals)
- [2. File paths and opening files](#2-file-paths-and-opening-files)
- [3. Writing CSV files](#3-writing-csv-files)
- [4. Reading CSV files](#4-reading-csv-files)
- [5. Working with dictionaries](#5-working-with-dictionaries)
- [6. Appending and delimiters](#6-appending-and-delimiters)
- [7. Practical ML applications](#7-practical-ml-applications)
- [8. Common mistakes](#8-common-mistakes)
- [9. Quick reference](#9-quick-reference)
- [10. Practice exercises](#10-practice-exercises)

---

## 1. CSV fundamentals

CSV stores data in **rows and columns**. A comma is the default delimiter (separator). The first row often contains column names, called the header.

| name | score |
| --- | ---: |
| Apekshya | 95 |
| Sam | 82 |
| Amy | 90 |

The same data in a CSV file:

```csv
name,score
Apekshya,95
Sam,82
Amy,90
```

Python provides the `csv` module; no external installation is required.

```python
import csv
```

| Tool | Purpose |
| --- | --- |
| `csv.writer()` | Write rows from lists, tuples or other sequences |
| `csv.reader()` | Read each row as a list |
| `csv.DictWriter()` | Write rows from dictionaries |
| `csv.DictReader()` | Read each row as a dictionary |

### CSV vs. JSON

| CSV | JSON |
| --- | --- |
| Flat, tabular data | Structured and nested data |
| Fields are text by default when read | Supports numbers, booleans and null natively |
| Datasets, predictions, reports | Configurations, API responses, metadata |

## 2. File paths and opening files

Use `pathlib` to keep files in the same directory as the saved Python script, regardless of the terminal's working directory.

```python
from pathlib import Path

file_path = Path(__file__).resolve().parent / "students.csv"
```

- `__file__` identifies the current script's file path.
- `.resolve()` produces a resolved absolute path.
- `.parent` selects its containing directory.
- `/ "students.csv"` joins the directory and filename.

```python
with open(file_path, "w", newline="", encoding="utf-8") as file:
    pass  # Write CSV data here.
```

| Argument | Meaning |
| --- | --- |
| `"w"` | Write; creates a file or truncates an existing one |
| `"r"` | Read an existing file |
| `"a"` | Append to a file; creates it if missing |
| `newline=""` | Lets the CSV module handle line endings correctly |
| `encoding="utf-8"` | Explicitly uses UTF-8 text encoding |

The `with` block automatically closes the file, including when an exception occurs inside the block. `newline=""` does not remove line breaks; it helps prevent extra blank lines and mishandled embedded newlines.

## 3. Writing CSV files

Use `csv.writer()` for sequence-based rows.

```python
import csv
from pathlib import Path

file_path = Path(__file__).resolve().parent / "students.csv"

with open(file_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "score"])
    writer.writerows([
        ["Apekshya", 95],
        ["Sam", 82],
        ["Amy", 90],
    ])
```

**Remember:** `writerow()` writes one row; `writerows()` writes multiple rows. Neither automatically creates a header. The example above writes the header explicitly.

## 4. Reading CSV files

`csv.reader()` returns each row as a list. By default, fields are strings, even when they represent numbers.

```python
import csv
from pathlib import Path

file_path = Path(__file__).resolve().parent / "students.csv"

with open(file_path, "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    header = next(reader, None)

    for row in reader:
        name = row[0]
        score = int(row[1])
        print(f"{name}: {score}")
```

Output:

```text
Apekshya: 95
Sam: 82
Amy: 90
```

`next(reader)` consumes the first available row. Use it to skip a header only when a header is present. `next(reader, None)` avoids `StopIteration` on an empty file.

### Numerical conversion

```python
print("95" + "5")            # 955 (string concatenation)
print(int("95") + int("5"))  # 100 (addition)
accuracy = float("0.94")
```

Convert values using `int()` or `float()` before performing calculations or numerical comparisons.

## 5. Working with dictionaries

### `csv.DictReader()`

By default, the first row supplies dictionary keys, so there is no need to skip the header manually.

```python
import csv
from pathlib import Path

file_path = Path(__file__).resolve().parent / "students.csv"

with open(file_path, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row["name"], int(row["score"]))
```

| `reader()` | `DictReader()` |
| --- | --- |
| Returns lists | Returns dictionaries |
| `row[0]` | `row["name"]` |
| Header is an ordinary row | Header supplies keys by default |

### `csv.DictWriter()`

Use `DictWriter()` when the data is organized as dictionaries.

```python
import csv
from pathlib import Path

students = [
    {"name": "Apekshya", "score": 95},
    {"name": "Sam", "score": 82},
    {"name": "Amy", "score": 90},
]

file_path = Path(__file__).resolve().parent / "students.csv"

with open(file_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "score"])
    writer.writeheader()
    writer.writerows(students)
```

- `fieldnames` defines column names and their order.
- `writeheader()` writes those names as the header row.
- `writerow()` writes a single dictionary; `writerows()` writes multiple dictionaries.

By default, unexpected dictionary keys raise `ValueError`; missing keys are written as empty fields.

## 6. Appending and delimiters

Append mode preserves existing content. This example assumes `students.csv` already has a header.

```python
with open(file_path, "a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["John", 88])
```

Repeated appends can create duplicate records. Append mode does not automatically add a header to a new file.

A delimiter is the character separating fields. Specify it when a file uses a different separator:

```python
reader = csv.reader(file, delimiter=";")  # Semicolon
reader = csv.reader(file, delimiter="\t")  # Tab
```

These examples assume `file` is open. The CSV module also understands quoted values, such as `"Dallas, Texas"`; manually using `split(",")` would incorrectly split that value.

## 7. Practical ML applications

### Customer churn analysis

Churn indicates whether a customer stopped using a service. In the practice dataset, `1` means churned and `0` means retained.

| Metric | Result |
| --- | ---: |
| Total customers | 4 |
| Churned customers | 2 |
| Retained customers | 2 |
| Churn rate | 50.00% |
| Average income | 60,500.00 |

```text
Churn rate = (churned customers / total customers) * 100
Average income = total income / total customers
```

Accumulate totals inside the loop and calculate final statistics after the loop. Guard against empty datasets before dividing.

### Filtering and exporting data

Exercise 7 reads `customers.csv`, converts income to an integer, and exports customers earning at least 60,000 into `high_income_customers.csv` using `DictWriter()`.

| age | income | churn |
| ---: | ---: | ---: |
| 35 | 65000 | 1 |
| 42 | 80000 | 0 |

The original dataset remains unchanged.

### ML experiment results manager

Exercise 8 saves sample evaluation metrics, reloads the CSV, converts numerical fields to floats, calculates average accuracy, finds the highest-accuracy model and exports models with accuracy of at least 90%.

| Model | Accuracy | Precision | Recall |
| --- | ---: | ---: | ---: |
| Logistic Regression | 85% | 83% | 81% |
| Random Forest | 94% | 92% | 90% |
| Decision Tree | 88% | 86% | 84% |
| Neural Network | 96% | 95% | 93% |

| Summary | Result |
| --- | --- |
| Total models | 4 |
| Average accuracy | 90.75% |
| Highest-accuracy model | Neural Network |
| Highest accuracy | 96.00% |
| Qualified models | 2 |

> These metrics are supplied sample data for programming practice, not results from actual model training. Real model selection depends on appropriate evaluation metrics and validation data, not accuracy alone.

## 8. Common mistakes

| Mistake | Correct approach |
| --- | --- |
| `open("file_path", "r")` | Use `open(file_path, "r")` to access the variable |
| Treating numeric strings as numbers | Convert with `int()` or `float()` |
| Skipping a `DictReader` header with `next()` | Do not skip it when using default header behavior |
| Forgetting a required header | Call `writeheader()` with `DictWriter` |
| Using `"w"` to preserve records | Use `"a"` when appending, with duplicate checks as needed |
| Calculating final averages inside a loop | Accumulate first; calculate afterward |
| Dividing by zero | Check the number of records first |
| Reusing the same file variable for input and output | Prefer `source_file` and `output_file` |

Real datasets may contain missing values, invalid numbers, or unexpected columns. Numeric conversion may raise `ValueError` or `TypeError`; handle those errors deliberately rather than silently discarding data.

### Raw strings — a debugging lesson

A copied mathematical formula in Exercise 6 caused a `SyntaxWarning` because its backslashes were interpreted as escape sequences. Adding `r` to the triple-quoted description fixed the warning without changing the program's calculation logic.

```python
r"""Mathematical notation: \[ ... \]"""
```

## 9. Quick reference

| Syntax | Meaning |
| --- | --- |
| `csv.reader(file)` | Read rows as lists |
| `csv.writer(file)` | Create a sequence-based writer |
| `csv.DictReader(file)` | Read rows as dictionaries |
| `csv.DictWriter(file, fieldnames=...)` | Create a dictionary-based writer |
| `writer.writerow(row)` | Write one row |
| `writer.writerows(rows)` | Write multiple rows |
| `writer.writeheader()` | Write dictionary column names |
| `next(reader, None)` | Consume the next row safely if present |
| `newline=""` | Let the CSV module manage line endings |
| `encoding="utf-8"` | Use UTF-8 text encoding |
| `delimiter=";"` | Separate fields with semicolons |
| `int()` / `float()` | Convert numeric strings |
| `Path(__file__).resolve().parent` | Locate the script's containing folder |

## 10. Practice exercises

| Exercise | Topic |
| --- | --- |
| [01](exercise_01.py) | Write individual CSV rows |
| [02](exercise_02.py) | Write multiple rows |
| [03](exercise_03.py) | Read a CSV file |
| [04](exercise_04.py) | Calculate dataset statistics |
| [05](exercise_05.py) | Create a dataset with `DictWriter()` |
| [06](exercise_06.py) | Analyze customer churn with `DictReader()` |
| [07](exercise_07.py) | Filter and export customer records |
| [08](exercise_08.py) | ML experiment results manager |

**Sample datasets:** [students](students.csv) · [products](products.csv) · [customers](customers.csv) · [high-income customers](high_income_customers.csv) · [model results](model_results.csv) · [qualified models](qualified_models.csv)

To reproduce the exercises, run them in numerical order from the repository root. Exercises 3–4 use `students.csv` from Exercise 1, and Exercises 6–7 use `customers.csv` from Exercise 5.

```bash
python Day-57/exercise_01.py
python Day-57/exercise_03.py
```

---

## References

- [Python 3.13 — CSV module](https://docs.python.org/3.13/library/csv.html)
- [Python 3.13 — pathlib](https://docs.python.org/3.13/library/pathlib.html)
- [Python 3.13 — open()](https://docs.python.org/3.13/library/functions.html#open)

**Key takeaway:** Read records, convert data types, process data, and write results to predictable file locations. These skills form a foundation for later work with pandas and machine learning datasets.

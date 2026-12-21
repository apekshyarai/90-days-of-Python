"""
Exercise 1 — Create and inspect a path

Question:
Create a path representing:

data/students.csv

Then print:
- the full path
- the file name
- the stem
- the suffix
- the parent folder
"""

from pathlib import Path
path= Path("data")/"students.csv"
print(path)
print(path.name)
print(path.stem)
print(path.suffix)
print(path.parent)
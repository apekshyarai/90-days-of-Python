"""
Exercise 5 — Create and inspect a file

Question:
Inside:

day54_project/data/raw/

create an empty file called:

students.csv

Use:
.touch()

Then print:
- whether it exists
- whether it is a file
- whether it is a directory
"""

from pathlib import Path

folders = Path("day54_project")/"data"/"raw"
folders.mkdir(parents= True, exist_ok= True)

file = folders/"students.csv"
file.touch()

print(file.exists())
print(file.is_file())
print(file.is_dir())
"""
Exercise 6 — List a directory

Question:
Inside day54_project, create two folders:

models
reports

Then use:
.iterdir()

on day54_project.

Loop through the result and print every item.

Do not manually print the folder names.
Python should discover them from the directory.
"""

from pathlib import Path

project = Path("day54_project")
project.mkdir(exist_ok = True)

(project/"models").mkdir(exist_ok= True)
(project/"reports").mkdir(exist_ok= True)

for item in project.iterdir():
    print(item)
"""Exercise 1 — Write individual CSV rows
Difficulty: Easy

Create a file called:
students.csv


Use csv.writer() and writerow() to write the following information:
name	score
Apekshya	95
Sam	82
Amy	90
Requirements: Write the header and each student separately using writerow().

Expected file contents:
name,score
Apekshya,95
Sam,82
Amy,90
"""

import csv
from pathlib import Path

file_path = Path(__file__).parent / "students.csv"

with open(file_path, "w", newline="", encoding="utf-8") as file:
    writer= csv.writer(file)
    writer.writerow(["name", "score"])
    writer.writerow(["Apekshya", 95])
    writer.writerow(["Sam", 82])
    writer.writerow(["Amy", 90])
    
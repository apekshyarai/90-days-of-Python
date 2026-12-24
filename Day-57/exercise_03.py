"""Exercise 3 — Read a CSV file
Difficulty: Easy–Medium

Using students.csv from Exercise 1:

Read the file using csv.reader(). Skip the header using next().

Print each student's name and score individually, accessing the values through list indexes.

Expected output:
Apekshya: 95
Sam: 82
Amy: 90


Save as exercise_03.py.
"""

import csv 
from pathlib import Path 


file_path= Path(__file__).parent/"students.csv"

with open(file_path,"r", newline="", encoding="utf-8") as file:
    reader= csv.reader(file)

    next(reader)

    for item in reader: 
        print(f"{item[0]} : {item[1]}")

    


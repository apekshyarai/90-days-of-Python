"""
Exercise 3 — Build a path with /

Question:
Build a nested path without manually joining strings.

Start with:
project = Path("machine_learning")

Using /, build a path representing:

machine_learning/data/raw/train.csv

Store it in a variable and print it.
"""

from pathlib import Path 

project= Path("machine_learning")/ "data"/"raw"/"train.csv"
print(project)
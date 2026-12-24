"""Exercise 5 — Write an ML dataset using DictWriter()
Difficulty: Medium

Given:
customers = [
    {"age": 25, "income": 45000, "churn": 0},
    {"age": 35, "income": 65000, "churn": 1},
    {"age": 42, "income": 80000, "churn": 0},
    {"age": 29, "income": 52000, "churn": 1}
]

Create:
customers.csv

Use csv.DictWriter(), fieldnames, writeheader(), and writerows().

Expected file:
age,income,churn
25,45000,0
35,65000,1
42,80000,0
29,52000,1


ML terminology: Churn indicates whether a customer has stopped using a company's service. Here, 1 means churned and 0 means retained.

Save as exercise_05.py.
"""

import csv
from pathlib import Path
    
customers=[
    {"age": 25, "income":45000, "churn":0}, 
    {"age":35, "income": 65000, "churn":1},
    {"age": 42, "income":80000, "churn": 0}, 
    {"age": 29, "income":52000, "churn":1}
]

file_path= Path(__file__).parent/"customers.csv"
    
with open(file_path, "w", newline="", encoding="utf-8") as file: 
    writer= csv.DictWriter(file, fieldnames= ["age", "income", "churn"])
    writer.writeheader()
    writer.writerows(customers)



    
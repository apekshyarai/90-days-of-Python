"""Exercise 7 — Filter and export a dataset
Difficulty: Hard

Using the same customers.csv, create another CSV file called:
high_income_customers.csv


Keep only customers whose income is greater than or equal to 60000.

Requirements:
- Read the original dataset using DictReader().
- Convert the income to a number when checking the condition.
- Use DictWriter() to save qualifying customers.
- Include the header.
- Do not modify the original CSV file.
Expected new file:
age,income,churn
35,65000,1
42,80000,0

Expected terminal output:
Customers exported: 2

This is a simplified example of data filtering used during ML data preparation.
"""

import csv 
from pathlib import Path

file_path= Path(__file__).parent/"customers.csv"
with open(file_path, "r", newline="", encoding="utf-8") as file:
    reader= csv.DictReader(file)

    file_path_another= Path(__file__).parent/"high_income_customers.csv"
    with open(file_path_another, "w", newline="", encoding="utf-8") as file_another:
            writer=csv.DictWriter(file_another, fieldnames=["age", "income", "churn"])
            writer.writeheader()
            

            counter= 0
            for row in reader:
        
                #income_greater_or_equal_to_60000
                income = int(row["income"])
                if income>=60000:
                    counter= counter+1
                    writer.writerow(row)

    print(f"Customers exported: {counter}")
            
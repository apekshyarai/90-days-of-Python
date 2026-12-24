"""Exercise 2 — Write multiple rows
Difficulty: Easy

Given:
products = [
    ["product", "price", "quantity"],
    ["Laptop", 900, 5],
    ["Keyboard", 50, 20],
    ["Monitor", 250, 10]
]


Create:
products.csv


Use csv.writer() and writerows() to save the entire list.

Expected file:
product,price,quantity
Laptop,900,5
Keyboard,50,20
Monitor,250,10
"""

import csv 
from pathlib import Path

products=[
    ["product", "price", "quantity"],
    ["Laptop", 900, 5],
    ["Keyboard", 50,20],
    ["Monitor", 250,10]
]

file_path= Path(__file__).parent/"products.csv"

with open(file_path, "w", newline="", encoding="utf-8") as file:
    writer= csv.writer(file)
    writer.writerows(products)
r"""Exercise 6 — Analyze a dataset using DictReader()
Difficulty: Medium–Hard

Read customers.csv created in Exercise 5 using csv.DictReader().

Calculate:
- Total number of customers.
- Number of customers who churned.
- Number of customers retained.
- Churn percentage.
- Average income.
Expected output:
Total customers: 4
Churned customers: 2
Retained customers: 2
Churn rate: 50.00%
Average income: 60500.00

Formula:
\[
\text{Churn rate}=\frac{\text{Churned customers}}{\text{Total customers}}\times100
\]
"""

import csv
from pathlib import Path

file_path= Path(__file__).parent/"customers.csv"
with open(file_path, "r", newline="", encoding="utf-8") as file: 
    reader= csv.DictReader(file)
    
    total_number_of_customers= 0
    number_of_customers_who_churned= 0
    retained_customers= 0
    total_income= 0
    for row in reader:

        #number_of_customers
        total_number_of_customers= total_number_of_customers+ 1

        #churned_customers 
        churn= int(row["churn"])
        if churn>0:
            number_of_customers_who_churned= number_of_customers_who_churned+1
        else:
            #retained customers
            retained_customers= retained_customers+1

         #total_income
        income= int(row["income"])
        total_income= total_income+ income

    #churn_rate
        churn_rate= (number_of_customers_who_churned/total_number_of_customers) *100

    #average_income
    average_income= total_income/total_number_of_customers

print(f"Total customers: {total_number_of_customers}")
print(f"Churned customers: {number_of_customers_who_churned}")
print(f"Retained customers: {retained_customers}")
print(f"Churn rate: {churn_rate:.2f}%")
print(f"Average income: {average_income:.2f}")


    
        
        
        

        
        

    

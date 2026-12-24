"""Exercise 8 — Final Engineering Challenge ⭐
Difficulty: Hard
ML Experiment Results Manager
Suppose you trained four machine learning models and collected their evaluation results.

Given:
experiments = [
    {
        "model": "Logistic Regression",
        "accuracy": 0.85,
        "precision": 0.83,
        "recall": 0.81
    },
    {
        "model": "Random Forest",
        "accuracy": 0.94,
        "precision": 0.92,
        "recall": 0.90
    },
    {
        "model": "Decision Tree",
        "accuracy": 0.88,
        "precision": 0.86,
        "recall": 0.84
    },
    {
        "model": "Neural Network",
        "accuracy": 0.96,
        "precision": 0.95,
        "recall": 0.93
    }
]

Your program must:
1. Create a CSV file called model_results.csv.
2. Save all experiments using csv.DictWriter().
3. Include the column headers.
4. Read the CSV file back using csv.DictReader().
5. Convert the evaluation metrics into floats.
6. Calculate the total number of models and average accuracy.
7. Identify the model with the highest accuracy.
8. Export all models with accuracy greater than or equal to 0.90 into qualified_models.csv, including their headers.
Expected terminal output:
Total models: 4
Average accuracy: 90.75%
Best model: Neural Network
Best accuracy: 96.00%
Qualified models: 2


Expected qualified_models.csv:
model,accuracy,precision,recall
Random Forest,0.94,0.92,0.9
Neural Network,0.96,0.95,0.93

"""

import csv 

experiments = [
    {
        "model": "Logistic Regression",
        "accuracy": 0.85,
        "precision": 0.83,
        "recall": 0.81
    },
    {
        "model": "Random Forest",
        "accuracy": 0.94,
        "precision": 0.92,
        "recall": 0.90
    },
    {
        "model": "Decision Tree",
        "accuracy": 0.88,
        "precision": 0.86,
        "recall": 0.84
    },
    {
        "model": "Neural Network",
        "accuracy": 0.96,
        "precision": 0.95,
        "recall": 0.93
    }
]

from pathlib import Path 
file_path = Path(__file__).parent/"model_results.csv"
with open(file_path, "w", newline="", encoding = "utf-8") as file:
    writer= csv.DictWriter(file, fieldnames=["model", "accuracy", "precision", "recall"])
    writer.writeheader()
    writer.writerows(experiments)

with open(file_path, "r", newline="", encoding="utf-8") as file: 
        reader= csv.DictReader(file)

        file_another = Path(__file__).parent/"qualified_models.csv"
        with open(file_another, "w", newline="", encoding = "utf-8") as file:
            writer= csv.DictWriter(file, fieldnames=["model", "accuracy", "precision", "recall"])
            writer.writeheader()
   
    

            total_models=0
            total_accuracy= 0 
            highest_accuracy=0
            counter= 0
            for row in reader: 
                

                #Convert the evaluation metrics into floats.

                #Calculate the total number of models and average accuracy.
                total_models= total_models+1 
                precision= float(row["precision"])
                recall= float(row["recall"])
                accuracy= float(row["accuracy"])
                total_accuracy = total_accuracy+ accuracy 

                #Identify the model with the highest accuracy.
                if highest_accuracy< accuracy:
                    highest_accuracy= accuracy
                    model_with_highest_accuracy = row["model"]
                    
                #Export all models with accuracy greater than or equal to 0.90 into qualified_models.csv, including their headers.
                if accuracy>=0.90:
                    counter= counter+1
                    writer.writerow(row)
                    
            
        average_accuracy= total_accuracy/ total_models

print(f"Total models: {total_models}")
print(f"Average accuracy: {average_accuracy *100:.2f}%")
print(f"Best Model: {model_with_highest_accuracy} ")
print(f"Best accuracy: {highest_accuracy *100:.2f}%")
print(f"Qualified models: {counter}")
"""Exercise 4 — Calculate dataset statistics
Difficulty: Medium

Using students.csv, read the records and calculate the total number of students, total score, average score, and highest score.

Requirements:
- Skip the header.
- Convert the scores into integers.
- Calculate everything from the CSV file.
- Format the average to two decimal places.
Expected output:
Total students: 3
Total score: 267
Average score: 89.00
Highest score: 95


Do not manually enter the scores again.

Save as exercise_04.py.
"""

import csv 
from pathlib import Path

file_path= Path(__file__).parent/"students.csv"

with open(file_path, "r", newline="",encoding="utf-8") as file:
        reader= csv.reader(file)

        next(reader)

        #number of students
        total_number_of_students= 0
        total_score= 0
        highest_score= 0
    
        for row in reader:

            #number of students
            total_number_of_students = total_number_of_students + 1

            #score
            score= int(row[1])
            total_score = total_score + score

            #highest_Score 
            if score> highest_score:
                highest_score= score

        #average_score
        average_score= total_score / total_number_of_students

    
        

print(f"Total students: {total_number_of_students}")
print(f"Total score: {total_score}")
print(f"Average score: {average_score:.2f}")
print(f"Highest score : {highest_score}")



        
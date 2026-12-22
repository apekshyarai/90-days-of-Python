"""Copy a dataset file.
Detailed form: Create a file called training.csv inside day55_project/data/raw. Put a small amount of sample text inside it. Use shutil.copy() to create another file called training_backup.csv. Print the files in the folder afterward.
"""

import os 
from pathlib import Path
import shutil

os.makedirs("day55_project/data/raw", exist_ok= True)

file_path= Path("day55_project")/"data"/"raw"/"training.csv"
with open(file_path, "w") as file:
    file.write("Hello world!")
    

shutil.copy("day55_project/data/raw/training.csv", "day55_project/data/raw/training_backup.csv")
print("contents:", os.listdir("day55_project/data/raw"))
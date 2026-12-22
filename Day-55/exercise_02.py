"""Create a project directory structure.
Detailed form: Using os.makedirs(), create day55_project/data/raw. Make sure the program can be run more than once without crashing. Then print the contents of day55_project and day55_project/data.
"""

import os
os.makedirs("day55_project/data/raw", exist_ok= True)

print("contents of day55_project: ", os.listdir("day55_project"))
print("contents of day55_project/data:", os.listdir("day55_project/data"))
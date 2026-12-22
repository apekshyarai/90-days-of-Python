"""Create and rename a file.
Detailed form: Inside day55_project, create a small text file called old_name.txt. Then use os.rename() to rename it to notes.txt. Finally, print the directory contents to prove the rename happened.
"""""
import os 
from pathlib import Path

os.makedirs("day55_project", exist_ok= True)
file_path=Path("day55_project") /"old_name.txt"
file_path.touch()

os.rename("day55_project/old_name.txt", "day55_project/notes.txt")
print("contents:", os.listdir("day55_project"))
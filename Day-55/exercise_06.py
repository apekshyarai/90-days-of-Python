"""Copy an entire directory.
Detailed form: Create a small folder named reports containing at least two text files. Use shutil.copytree() to create a complete copy called reports_backup. Then print the contents of both folders.
"""

import os 
from pathlib import Path
import shutil

os.makedirs("reports", exist_ok= True)

Path("reports/first_file.txt").touch()
Path("reports/second_file.txt").touch()

shutil.copytree("reports", "reports_backup", dirs_exist_ok = True)

print("original content:", os.listdir("reports"))
print("copied content:", os.listdir("reports_backup"))

"""Final engineering challenge — ML workspace backup manager.
   Detailed form: Build a program that creates this structure:

ml_workspace/
├── data/
│   └── training.csv
├── models/
│   └── model.txt
└── reports/
    └── results.txt
Then create a complete backup called:
ml_workspace_backup/

       
using shutil. After the copy, print the contents of both the original and backup directories. 
   
Then move results.txt from the backup's reports folder into a new backup folder called archive. Do not manually duplicate the project files yourself; use Python file-system operations.
"""

import os 
from pathlib import Path
import shutil

os.makedirs("ml_workspace/data", exist_ok = True)
os.makedirs("ml_workspace/models", exist_ok = True)
os.makedirs("ml_workspace/reports", exist_ok= True)

Path("ml_workspace/data/training.csv").touch()
Path("ml_workspace/models/model.txt").touch()   
Path("ml_workspace/reports/results.txt").touch() 
   
   
shutil.copytree("ml_workspace", "ml_workspace_backup", dirs_exist_ok= True)

print("original directory:", os.listdir("ml_workspace"))
print("backup directory:", os.listdir("ml_workspace_backup"))


os.makedirs("ml_workspace_backup/archive", exist_ok= True)
shutil.move("ml_workspace_backup/reports/results.txt", "ml_workspace_backup/archive/results.txt")





       
"""
Exercise 8 — Independent ML Project Challenge

Question:
Build a small ML project folder manager using pathlib.

Create:
ml_project/
├── data/
│   ├── raw/
│   └── processed/
├── models/
├── reports/
└── notebooks/

Requirements:
1. Build paths using Path and /.
2. Create directories safely.
3. Create training.csv.
4. Check that it exists.
5. Print name, stem, suffix, and parent.
6. Print the absolute path.
7. List everything inside ml_project.
"""

from pathlib import Path

project= Path("ml_project")
project.mkdir(parents= True, exist_ok= True)

data= (project/"data")
data.mkdir(exist_ok= True)

folder = (data/"raw")
folder.mkdir(exist_ok= True)

file= (folder/"training.csv")
file.touch()
print(file.exists())
print(file.name)
print(file.stem)
print(file.suffix)
print(file.parent)


(data/"processed").mkdir(exist_ok= True)

(project/"models").mkdir(exist_ok= True)
(project/"reports").mkdir(exist_ok= True)
(project/"notebooks").mkdir(exist_ok= True)

print(file.resolve())

for item in project.iterdir():
   print(item)
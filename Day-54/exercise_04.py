"""
Exercise 4 — Create nested directories

Question:
Create this folder structure:

day54_project/
└── data/
    └── raw/

Use:
.mkdir(...)

Make sure the program can be run again without crashing.

After creating the folders, print:
- path.exists()
- path.is_dir()
"""

from pathlib import Path

path= Path("day54_project")/"data"/"raw"
path.mkdir(parents= True, exist_ok= True)

print(path.exists())
print(path.is_dir())

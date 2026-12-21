"""
Exercise 7 — Search for Python files

Question:
Create a folder called:

scripts

Inside it, create these empty files using .touch():

train.py
evaluate.py
notes.txt
README.md

Then use:
.glob("*.py")

to find and print only the Python files.

The program should find:
train.py
evaluate.py

but not:
notes.txt
README.md
"""

from pathlib import Path

folder = Path("scripts")
folder.mkdir(parents= True, exist_ok= True)

(folder/"train.py").touch()
(folder/"evaluate.py").touch()
(folder/"notes.txt").touch()
(folder/"README.md").touch()

for item in folder.glob("*.py"):
    print(item)


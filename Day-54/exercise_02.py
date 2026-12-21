"""
Exercise 2 — Current and home directory

Question:
Find where Python is currently working.

Use:
Path.cwd()

and:
Path.home()

Print both values with labels:
Current Directory:
Home Directory:
"""

from pathlib import Path


print(f"Current Directory: {Path.cwd()}")
print(f"Home directory: {Path.home()}")
    

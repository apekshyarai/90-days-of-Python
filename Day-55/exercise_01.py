"""
Inspect your working environment.
Detailed form: Write a program that imports os, prints the current working directory, then prints every file/folder found in that directory using os.listdir(). Do not manually type the file names.

"""
import os 

print("current working directory:", os.getcwd())
print("contents:", os.listdir())
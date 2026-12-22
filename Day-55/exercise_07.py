"""Clean up generated files safely.
Detailed form: Create a temporary folder with at least two files inside it. First explain in a comment why os.rmdir() cannot remove it while it contains files. Then use the appropriate shutil function to remove the entire directory tree. Verify afterward that it no longer exists.
"""

#why os.rmdir() cannot remove it while it contains files?
#os.rmdir() is used to remove an empty directory. Since our temporary folder has two files , we cannot remove the directory. To remove directory which contains file we have to use shutil.rmtree(). 
    
import os 
from pathlib import Path
import shutil

os.makedirs("temporary_folder", exist_ok= True)

Path("temporary_folder/first_file.txt").touch()
Path("temporary_folder/second_file.txt").touch()

shutil.rmtree("temporary_folder")

print(Path("temporary_folder").exists())



    
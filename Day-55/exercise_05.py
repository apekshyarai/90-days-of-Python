"""Move a file into an archive folder.
Detailed form: Create an archive folder inside day55_project. Move training_backup.csv from data/raw into archive using shutil.move(). Print both directories afterward so you can verify where the file went.
"""

import os 
import shutil

os.makedirs("day55_project/archive_folder", exist_ok = True)

shutil.move("day55_project/data/raw/training_backup.csv", "day55_project/archive_folder")

print("Raw folder:", os.listdir("day55_project/data/raw"))
print("Archive folder:", os.listdir("day55_project/archive_folder"))
    
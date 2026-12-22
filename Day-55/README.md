# Day 55 — `os` and `shutil`

## 1. What is `os`?

`os` is a Python standard-library module used for interacting with the operating system.

It allows Python to work with things such as:

- the current working directory
- folders and files
- directory contents
- renaming files or folders
- deleting files or empty folders
- environment variables

Import it with:

```python
import os
```

---

## 2. Current Working Directory

### `os.getcwd()`

`getcwd` means:

**Get Current Working Directory**

It tells us the folder Python is currently running from.

```python
import os

print(os.getcwd())
```

This is useful when you are unsure where Python is creating files or folders.

---

## 3. Listing Files and Folders

### `os.listdir()`

`os.listdir()` returns the items inside a directory.

```python
import os

print(os.listdir())
```

This lists everything inside the current working directory.

You can also specify a folder:

```python
print(os.listdir("project"))
```

This lists everything inside the `project` folder.

---

# 4. Creating Directories

## `os.mkdir()`

Creates **one directory**.

```python
os.mkdir("reports")
```

This creates:

```text
reports/
```

Important:

`os.mkdir()` does not create missing parent directories automatically.

For example:

```python
os.mkdir("project/data/raw")
```

will fail if `project/data` does not already exist.

---

## `os.makedirs()`

`os.makedirs()` can create nested directories.

```python
os.makedirs("project/data/raw")
```

This can create:

```text
project/
└── data/
    └── raw/
```

A safer version is:

```python
os.makedirs("project/data/raw", exist_ok=True)
```

### `exist_ok=True`

Means:

> If the directory already exists, do not raise an error.

This is useful when you want your program to be safely runnable more than once.

---

# 5. Renaming Files or Folders

## `os.rename()`

Renames a file or directory.

```python
os.rename("old.txt", "new.txt")
```

Before:

```text
old.txt
```

After:

```text
new.txt
```

It can also rename folders.

---

# 6. Removing Files

## `os.remove()`

Deletes a file.

```python
os.remove("notes.txt")
```

Use it for files, not folders.

Conceptually:

```text
os.remove(path)
        ↓
      file
```

---

# 7. Removing Empty Folders

## `os.rmdir()`

Deletes an **empty directory**.

```python
os.rmdir("reports")
```

Important:

The directory must be empty.

If it contains files or other folders, `os.rmdir()` will fail.

Conceptually:

```text
os.rmdir(path)
       ↓
empty directory
```

---

# 8. What is `shutil`?

`shutil` is another Python standard-library module.

It provides higher-level operations for working with files and directories.

It is especially useful for:

- copying files
- copying entire directories
- moving files or directories
- removing complete directory trees

Import it with:

```python
import shutil
```

---

# 9. Copying a File

## `shutil.copy()`

Copies a file.

```python
shutil.copy("data.csv", "backup.csv")
```

This creates a copy of:

```text
data.csv
```

called:

```text
backup.csv
```

General form:

```python
shutil.copy(source, destination)
```

---

# 10. `shutil.copy2()`

`shutil.copy2()` also copies a file, but it attempts to preserve more file metadata than `shutil.copy()`.

```python
shutil.copy2("data.csv", "backup.csv")
```

Examples of metadata may include modification timestamps.

General form:

```python
shutil.copy2(source, destination)
```

### Difference

```text
shutil.copy()
    → copies the file

shutil.copy2()
    → copies the file and preserves more metadata
```

---

# 11. Moving Files or Folders

## `shutil.move()`

Moves a file or folder from one location to another.

```python
shutil.move(
    "report.txt",
    "archive/report.txt"
)
```

It can also be used to rename something.

General form:

```python
shutil.move(source, destination)
```

---

# 12. Copying an Entire Directory

## `shutil.copytree()`

Copies a directory and everything inside it.

```python
shutil.copytree(
    "dataset",
    "dataset_backup"
)
```

If `dataset` contains:

```text
dataset/
├── train.csv
└── test.csv
```

then Python creates:

```text
dataset_backup/
├── train.csv
└── test.csv
```

---

## `dirs_exist_ok=True`

Normally, `copytree()` can fail if the destination directory already exists.

You can allow copying into an existing directory with:

```python
shutil.copytree(
    "dataset",
    "dataset_backup",
    dirs_exist_ok=True
)
```

### Meaning

`dirs_exist_ok=True`

means:

> If the destination directory already exists, allow the copy operation instead of immediately failing because the directory exists.

---

# 13. Removing an Entire Directory Tree

## `shutil.rmtree()`

Deletes a folder and everything inside it.

```python
shutil.rmtree("old_project")
```

This can remove:

```text
old_project/
├── data/
├── models/
├── notes.txt
└── results.csv
```

all at once.

Be careful with `shutil.rmtree()` because it can permanently delete an entire directory tree.

---

# 14. `os.rmdir()` vs `shutil.rmtree()`

### `os.rmdir()`

Removes an empty directory.

```python
os.rmdir("folder")
```

The folder must contain nothing.

### `shutil.rmtree()`

Removes a directory and everything inside it.

```python
shutil.rmtree("folder")
```

Summary:

```text
os.rmdir()
    → empty folder only

shutil.rmtree()
    → folder + everything inside
```

---

# 15. `pathlib` vs `os` vs `shutil`

These modules overlap in some areas, but each has a useful role.

## `pathlib`

Best for representing and constructing paths.

```python
from pathlib import Path

file = Path("data") / "training.csv"
```

Think:

```text
pathlib
→ Where is something?
→ How do I construct its path?
```

---

## `os`

Useful for operating-system interaction.

Examples:

```python
os.getcwd()
os.listdir()
os.makedirs()
os.rename()
os.remove()
os.rmdir()
```

Think:

```text
os
→ What is in this directory?
→ Create/rename/delete something.
→ Interact with the operating system.
```

---

## `shutil`

Useful for higher-level file and directory operations.

Examples:

```python
shutil.copy()
shutil.copy2()
shutil.move()
shutil.copytree()
shutil.rmtree()
```

Think:

```text
shutil
→ Copy
→ Move
→ Back up
→ Remove directory trees
```

---

# 16. File Handling Reminder

To write text into a file:

```python
with open("notes.txt", "w") as file:
    file.write("Hello Python")
```

Here:

```text
"notes.txt"
→ file name

"w"
→ write mode

as file
→ gives us a variable representing the open file

file.write(...)
→ writes text into the file
```

---

# 17. `exist_ok=True` vs `dirs_exist_ok=True`

These sound similar but are used in different places.

## `exist_ok=True`

Used with directory-creation functions such as:

```python
os.makedirs(
    "project/data/raw",
    exist_ok=True
)
```

Meaning:

> If the directory already exists, do not raise an error.

---

## `dirs_exist_ok=True`

Used specifically with:

```python
shutil.copytree()
```

Example:

```python
shutil.copytree(
    "project",
    "project_backup",
    dirs_exist_ok=True
)
```

Meaning:

> If the destination directory already exists, allow the directory copy to proceed.

---

# 18. Quick Reference

| Task | Tool |
|---|---|
| Get current working directory | `os.getcwd()` |
| List directory contents | `os.listdir()` |
| Create one directory | `os.mkdir()` |
| Create nested directories | `os.makedirs()` |
| Rename file/folder | `os.rename()` |
| Remove file | `os.remove()` |
| Remove empty directory | `os.rmdir()` |
| Copy file | `shutil.copy()` |
| Copy file with more metadata | `shutil.copy2()` |
| Move file/folder | `shutil.move()` |
| Copy whole directory | `shutil.copytree()` |
| Delete whole directory tree | `shutil.rmtree()` |

---

# 19. Main Idea to Remember

A simple way to remember the three modules:

```text
pathlib
→ build and represent paths

os
→ interact with the operating system

shutil
→ copy, move, back up, and remove larger file structures
```

For ML and software projects, these tools are useful for things such as:

```text
project/
├── data/
│   ├── raw/
│   └── processed/
├── models/
├── reports/
└── backups/
```

Python can create, inspect, copy, move, rename, back up, and clean up these folders automatically using `pathlib`, `os`, and `shutil`.
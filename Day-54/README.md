# Day 54 — `pathlib`: Modern File Paths & Directory Management

## 1. What is a path?

A **path** tells the computer where a file or folder is located.

Examples:

```python
projects/python/day54/notes.txt
```

This points to a file.

```python
projects/python/day54
```

This points to a folder.

---

# 2. What is `pathlib`?

`pathlib` is a built-in Python module for working with **file and folder paths**.

Instead of treating paths as ordinary strings, `pathlib` lets us work with them as Python objects.

We usually import the `Path` class:

```python
from pathlib import Path
```

### Important distinction

- `pathlib` → the Python module
- `Path` → the class imported from `pathlib`
- `path` → just a variable name we may choose ourselves

Example:

```python
from pathlib import Path

path = Path("data")
```

Here:

- `Path` is the class.
- `"data"` is the folder name.
- `path` is the variable storing the Path object.

---

# 3. Creating a Path object

```python
from pathlib import Path

path = Path("data")
```

This represents the location:

```text
data
```

Important:

```python
Path("data")
```

does **not automatically create the folder**.

It only represents its location.

---

# 4. Building paths with `/`

One of the nicest features of `pathlib` is using `/` to build paths.

```python
from pathlib import Path

path = Path("data") / "students.csv"
```

This represents:

```text
data/students.csv
```

The `/` does **not mean division** here.

When used with a `Path` object, `/` means:

> Add the next part to this path.

Another example:

```python
path = Path("data") / "students" / "scores.csv"

print(path)
```

Output:

```text
data/students/scores.csv
```

This is much cleaner than manually joining path strings.

---

# 5. Understanding this line

```python
path = Path("data") / "students.csv"
```

Read it like this:

> Create a path to `students.csv` inside the `data` folder and store that location in the variable `path`.

Breaking it apart:

```python
Path("data")
```

represents the `data` folder.

```python
/ "students.csv"
```

adds the file name to that path.

```python
path =
```

stores the final Path object.

---

# 6. Current Working Directory — `Path.cwd()`

```python
Path.cwd()
```

`cwd` means:

> Current Working Directory

It tells us which folder Python is currently running from.

Example:

```python
from pathlib import Path

print(Path.cwd())
```

This is especially useful when you are confused about **where Python is creating your files or folders**.

---

# 7. Home Directory — `Path.home()`

```python
Path.home()
```

returns the current user's home directory.

Example:

```python
from pathlib import Path

print(Path.home())
```

On a Mac, it may look something like:

```text
/Users/yourname
```

So:

- `Path.cwd()` → where Python is currently working
- `Path.home()` → your user home folder

---

# 8. Inspecting a file path

Suppose we have:

```python
file = Path("data/students/scores.csv")
```

We can inspect different parts of the path.

| Property | Meaning | Example |
|---|---|---|
| `.name` | Complete file name | `scores.csv` |
| `.stem` | File name without extension | `scores` |
| `.suffix` | File extension | `.csv` |
| `.parent` | Folder containing the file | `data/students` |

Example:

```python
print(file.name)
print(file.stem)
print(file.suffix)
print(file.parent)
```

For:

```text
data/students/scores.csv
```

we get conceptually:

```text
scores.csv
scores
.csv
data/students
```

---

# 9. Checking whether something exists — `.exists()`

```python
path.exists()
```

checks whether the file or folder actually exists on the computer.

Example:

```python
file = Path("students.csv")

print(file.exists())
```

Result:

```text
True
```

or:

```text
False
```

---

# 10. File or folder?

We can check what kind of path something represents.

### Is it a file?

```python
path.is_file()
```

### Is it a directory?

```python
path.is_dir()
```

Example:

```python
path = Path("data")

print(path.is_file())
print(path.is_dir())
```

These return Boolean values:

```text
True
False
```

depending on what actually exists.

---

# 11. Creating a directory — `.mkdir()`

`mkdir` means:

> Make directory

Example:

```python
folder = Path("data")

folder.mkdir()
```

This creates the `data` folder.

Remember:

```python
Path("data")
```

only represents the path.

```python
Path("data").mkdir()
```

actually creates the folder.

---

# 12. `parents=True`

Suppose we want to create:

```text
project/data/raw
```

but `project` and `data` do not exist yet.

We can write:

```python
folder = Path("project/data/raw")

folder.mkdir(parents=True)
```

`parents=True` means:

> If parent directories are missing, create them too.

Python can therefore create:

```text
project/
└── data/
    └── raw/
```

---

# 13. `exist_ok=True`

Normally, trying to create a folder that already exists can cause an error.

We can prevent that with:

```python
folder.mkdir(exist_ok=True)
```

`exist_ok=True` means:

> If the folder already exists, that is okay. Do not raise an error just because it already exists.

---

# 14. Using `parents=True` and `exist_ok=True` together

Very common pattern:

```python
folder = Path("project/data/raw")

folder.mkdir(parents=True, exist_ok=True)
```

Read this as:

> Create this folder path. Create missing parent folders too. If the folders already exist, that is fine.

This makes directory creation much safer.

---

# 15. Creating an empty file — `.touch()`

`.touch()` creates an empty file if it does not already exist.

Example:

```python
file = Path("notes.txt")

file.touch()
```

Now:

```text
notes.txt
```

exists.

Another example:

```python
file = Path("data") / "students.csv"

file.touch()
```

Important:

```python
file = Path("students.csv")
```

only creates a Path object.

```python
file.touch()
```

actually creates the file.

---

# 16. `.mkdir()` vs `.touch()`

Remember this distinction:

```python
path.mkdir()
```

→ creates a **folder**

```python
path.touch()
```

→ creates a **file**

Example:

```python
folder = Path("data")
folder.mkdir(exist_ok=True)

file = folder / "students.csv"
file.touch()
```

Result:

```text
data/
└── students.csv
```

---

# 17. Listing everything inside a folder — `.iterdir()`

`.iterdir()` means:

> Give me the items directly inside this directory.

Example:

```python
project = Path("project")

for item in project.iterdir():
    print(item)
```

If `project` contains:

```text
project/
├── data/
├── models/
└── report.txt
```

the loop may print:

```text
project/data
project/models
project/report.txt
```

Important:

`.iterdir()` looks through the directory represented by the Path object.

It does **not** mean the current directory unless that Path object actually represents the current directory.

For example:

```python
project = Path.cwd()

for item in project.iterdir():
    print(item)
```

Now we are listing the contents of the current working directory.

---

# 18. Searching for files — `.glob()`

`.glob()` lets us search for files or folders matching a pattern.

Example:

```python
folder.glob("*.py")
```

`*.py` means:

> Anything whose name ends in `.py`.

Example:

```python
for file in folder.glob("*.py"):
    print(file)
```

Suppose the folder contains:

```text
train.py
evaluate.py
notes.txt
README.md
```

The search finds:

```text
train.py
evaluate.py
```

but not:

```text
notes.txt
README.md
```

because those files do not end in `.py`.

---

# 19. What does `*` mean in `"*.py"`?

In this pattern:

```python
"*.py"
```

the `*` is a wildcard.

It means:

> Any name.

So:

```text
*.py
```

means:

> Any file name ending in `.py`.

Examples that match:

```text
train.py
main.py
model.py
evaluate.py
```

---

# 20. Relative Paths

A **relative path** describes a location relative to the current working directory.

Example:

```python
Path("data/students.csv")
```

This does not include the complete location from the root of the computer.

It means roughly:

> Starting from where Python is currently working, go into `data` and find `students.csv`.

---

# 21. Absolute Paths

An **absolute path** gives the complete location on the computer.

On a Mac, it might look like:

```text
/Users/apekshya/Documents/project/data/students.csv
```

---

# 22. `.resolve()`

`.resolve()` gives the resolved absolute path.

Example:

```python
file = Path("data/students.csv")

print(file.resolve())
```

Instead of:

```text
data/students.csv
```

you may get something like:

```text
/Users/apekshya/project/data/students.csv
```

So:

```python
.resolve()
```

means:

> Give me the full resolved location of this path.

---

# 23. A realistic project example

```python
from pathlib import Path

project = Path.cwd()

data_folder = project / "data"
model_folder = project / "models"

data_folder.mkdir(exist_ok=True)
model_folder.mkdir(exist_ok=True)

training_file = data_folder / "training.csv"
training_file.touch()
```

Breaking this down:

```python
project = Path.cwd()
```

Get the current project directory.

```python
data_folder = project / "data"
```

Build the path to a `data` folder.

```python
model_folder = project / "models"
```

Build the path to a `models` folder.

```python
data_folder.mkdir(exist_ok=True)
```

Create the data folder if necessary.

```python
model_folder.mkdir(exist_ok=True)
```

Create the models folder if necessary.

```python
training_file = data_folder / "training.csv"
```

Build the path for the training file.

```python
training_file.touch()
```

Actually create the empty file.

The project can now look like:

```text
project/
├── data/
│   └── training.csv
├── models/
└── main.py
```

This is similar to how real Python and machine-learning projects organize files.

---

# 24. Example: Building an ML project structure

```python
from pathlib import Path

project = Path("ml_project")
project.mkdir(parents=True, exist_ok=True)

data = project / "data"
data.mkdir(exist_ok=True)

raw = data / "raw"
raw.mkdir(exist_ok=True)

processed = data / "processed"
processed.mkdir(exist_ok=True)

models = project / "models"
models.mkdir(exist_ok=True)

reports = project / "reports"
reports.mkdir(exist_ok=True)

notebooks = project / "notebooks"
notebooks.mkdir(exist_ok=True)

training_file = raw / "training.csv"
training_file.touch()
```

This creates:

```text
ml_project/
├── data/
│   ├── raw/
│   │   └── training.csv
│   └── processed/
├── models/
├── reports/
└── notebooks/
```

---

# 25. Important mental model

Think of `Path` in two stages.

### Stage 1 — Describe the location

```python
file = Path("data") / "students.csv"
```

Python now knows the location we are talking about.

But the file does not necessarily exist.

### Stage 2 — Perform an action

```python
file.touch()
```

Now Python actually creates the file.

Similarly:

```python
folder = Path("data")
folder.mkdir()
```

`Path(...)` describes the location.

`.mkdir()` or `.touch()` performs the action.

---

# 26. Quick Reference

| Code | Meaning |
|---|---|
| `Path("data")` | Create a Path object |
| `path / "file.csv"` | Add another part to the path |
| `Path.cwd()` | Current working directory |
| `Path.home()` | User's home directory |
| `.name` | Complete file name |
| `.stem` | File name without extension |
| `.suffix` | File extension |
| `.parent` | Containing folder |
| `.exists()` | Check whether path exists |
| `.is_file()` | Check whether path is a file |
| `.is_dir()` | Check whether path is a directory |
| `.mkdir()` | Create a directory |
| `.touch()` | Create an empty file |
| `.iterdir()` | List items inside a directory |
| `.glob("*.py")` | Find matching files |
| `.resolve()` | Get resolved absolute path |

---

# 27. When should I use `pathlib`?

Use `pathlib` when you need to:

- ✅ construct file and folder paths
- ✅ create directories
- ✅ create empty files
- ✅ check whether files or folders exist
- ✅ check whether something is a file or directory
- ✅ inspect filenames and extensions
- ✅ find a parent folder
- ✅ list directory contents
- ✅ search for certain file types
- ✅ get absolute paths
- ✅ organize Python projects
- ✅ organize machine-learning project folders

---

# 28. Important reminders

### `Path()` does not automatically create anything

```python
folder = Path("data")
```

This creates a **Path object**, not the actual folder.

To create the folder:

```python
folder.mkdir()
```

---

### `.mkdir()` creates directories

```python
folder.mkdir()
```

### `.touch()` creates files

```python
file.touch()
```

---

### Safer folder creation

```python
folder.mkdir(parents=True, exist_ok=True)
```

means:

> Create missing parent folders and don't raise an error if the folder already exists.

---

### `/` joins paths

```python
Path("data") / "raw" / "training.csv"
```

means:

```text
data/raw/training.csv
```

---

### `.glob("*.py")`

means:

> Find anything ending in `.py`.

---

# Day 54 Main Takeaway

`pathlib` gives Python a clean, object-oriented way to work with file and folder locations.

Instead of manually manipulating path strings, we can create `Path` objects and then ask those objects to:

- build paths,
- inspect paths,
- create files and directories,
- check what exists,
- search directories,
- and organize project structures.

For machine-learning projects especially, `pathlib` is useful for keeping folders such as `data`, `models`, `reports`, and `notebooks` organized.
Day 57 — CSV: Reading and Writing Tabular Data
1. What is CSV?
CSV = Comma-Separated Values. It is a text-based format for storing tabular data (rows and columns). It is commonly used for datasets, spreadsheet exports, reports, and machine learning experiment results.
name	age	score
Apekshya	22	95
Sam	23	82
Amy	21	90
The same information in a CSV file:
name,age,score
Apekshya,22,95
Sam,23,82
Amy,21,90
- Header: The first row, if present, contains the column names.
- Record: A row of data.
- Field: An individual value in a row.
- Delimiter: The character separating fields (a comma by default).
2. Python's built-in csv module
import csv
No additional package installation is required.
Tool	Purpose
csv.reader()	Reads each row as a list
csv.writer()	Writes rows from sequences, such as lists or tuples
csv.DictReader()	Reads each data row as a dictionary
csv.DictWriter()	Writes rows from dictionaries
3. File paths and opening CSV files
Before reading or writing a CSV, decide where the file should be located. In this repository, use a path relative to the Python script so that generated files stay inside the correct day's folder.
from pathlib import Path

file_path = Path(__file__).resolve().parent / "students.csv"
Part	Meaning
__file__	The path of the current Python script
Path(__file__)	Converts the script path to a Path object
.resolve()	Produces an absolute, resolved path
.parent	Gets the containing directory
"/ ""students.csv"""	Joins the directory with the CSV filename
file_path	Variable storing the resulting path
If the script is in Day-57/, the file is accessed as Day-57/students.csv, even when you run the script from the repository root. In a normal saved Python script, this avoids depending on the current working directory. Interactive notebooks may not define __file__.
with open(file_path, "w", newline="", encoding="utf-8") as file:
    # Work with the opened file here.
    pass
Part	Meaning
with	Automatically closes the file when the block ends, even if an exception occurs
open()	Opens a file in the specified mode
file_path	The path variable (no quotation marks)
"""w"""	Write mode: creates a file or truncates an existing file
"""r"""	Read mode: opens an existing file for reading
"""a"""	Append mode: adds to the end of a file or creates it if missing
"newline="""""	Lets the CSV module handle newline conventions itself
"encoding=""utf-8"""	Specifies the text encoding, supporting Unicode characters
as file	Assigns the opened file object to the variable file
Why newline=""?
Use it when opening files for both CSV reading and writing. It helps avoid extra blank lines on some platforms and incorrect handling of line breaks embedded inside quoted fields. It does not mean that rows will have no line breaks.
4. Writing CSV files — csv.writer()
Use this when your data is organized as lists or other row sequences.
import csv
from pathlib import Path

students = [
    ["name", "score"],
    ["Apekshya", 95],
    ["Sam", 82],
    ["Amy", 90]
]

file_path = Path(__file__).resolve().parent / "students.csv"

with open(file_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(students)
csv.writer(file) creates a writer object that formats data as CSV. writer.writerows(students) writes all the supplied rows, including the header because it is part of the list.

File contents:
name,score
Apekshya,95
Sam,82
Amy,90
writerow() vs. writerows()
Method	Meaning
writerow(row)	Writes one row
writerows(rows)	Writes multiple rows from an iterable of rows
Inside an open writer context, the same dataset could be written one row at a time:
writer.writerow(["name", "score"])
writer.writerow(["Apekshya", 95])
writer.writerow(["Sam", 82])
writer.writerow(["Amy", 90])
writerows() is convenient when you already have a collection of records. Neither method automatically adds a header.
5. Reading CSV files — csv.reader()
import csv
from pathlib import Path

file_path = Path(__file__).resolve().parent / "students.csv"

with open(file_path, "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
Output:
['name', 'score']
['Apekshya', '95']
['Sam', '82']
['Amy', '90']
Important: csv.reader() yields one list per row. By default, fields are strings, even if they look like numbers. The header is read as an ordinary row.
Skipping the header with next()
with open(file_path, "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    header = next(reader, None)
    for row in reader:
        print(row)
Output:
['Apekshya', '95']
['Sam', '82']
['Amy', '90']
A CSV reader is an iterator. next(reader) consumes the next row. Calling next(reader, None) avoids StopIteration if the file is empty. Only skip the first row if the file actually has a header.
Converting numerical fields
row = ["Apekshya", "95"]
name = row[0]
score = int(row[1])
print(score + 5)
Output: 100

Use int() for whole-number fields and float() for decimal-valued measurements, such as accuracy or precision. Without conversion, "95" + "5" produces "955", not 100.
6. Reading CSV files — csv.DictReader()
import csv
from pathlib import Path

file_path = Path(__file__).resolve().parent / "students.csv"

with open(file_path, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row)
Output:
{'name': 'Apekshya', 'score': '95'}
{'name': 'Sam', 'score': '82'}
{'name': 'Amy', 'score': '90'}
By default, DictReader() uses the first row as dictionary keys and does not return that header as a data record. Do not call next(reader) just to skip the header: this would skip the first data record instead.
Feature	csv.reader()	csv.DictReader()
Row type	List	Dictionary
Example row	"[""Apekshya"", ""95""]"	"{""name"": ""Apekshya"", ""score"": ""95""}"
Access a score	row[1]	"row[""score""]"
Header	Ordinary row	Used as keys by default
Field values	Strings by default	Strings for ordinary fields by default
DictReader() is useful for datasets with many named columns because the code is easier to understand and does not depend on memorizing column positions.
7. Writing CSV files — csv.DictWriter()
Use this when your data is organized as dictionaries.
import csv
from pathlib import Path

students = [
    {"name": "Apekshya", "score": 95},
    {"name": "Sam", "score": 82},
    {"name": "Amy", "score": 90}
]

file_path = Path(__file__).resolve().parent / "students.csv"

with open(file_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "score"])
    writer.writeheader()
    writer.writerows(students)
File contents:
name,score
Apekshya,95
Sam,82
Amy,90
Syntax	Meaning
"fieldnames=[""name"", ""score""]"	Defines column names and their order
writer.writeheader()	Writes the header row using those field names
writer.writerow(record)	Writes one dictionary as a row
writer.writerows(records)	Writes multiple dictionaries as rows
By default, unexpected dictionary keys raise a ValueError; missing keys are written as empty fields. This makes it important to understand the expected dataset columns.
8. Appending new records
Use append mode to add a record without overwriting existing records. Assuming the CSV already exists with the correct header:
with open(file_path, "a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["John", 88])
Result:
name,score
Apekshya,95
Sam,82
Amy,90
John,88
Running the append operation repeatedly may create duplicates. If the file does not exist, append mode creates it, but it does not automatically create a header.
9. Delimiters and quoted fields
Some tabular files use semicolons or tabs rather than commas. Suppose students_semicolon.csv contains:
name;score
Apekshya;95
Sam;82
import csv
from pathlib import Path

file_path = Path(__file__).resolve().parent / "students_semicolon.csv"

with open(file_path, "r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file, delimiter=";")
    for row in reader:
        print(row)
Use delimiter="\t" for tab-separated data. The delimiter can also be specified when writing files.

CSV supports quoted values containing commas, for example:
name,city
Apekshya,"Dallas, Texas"
The CSV reader treats Dallas, Texas as a single field. Manually using .split(",") would incorrectly split it into two fields. Use the csv module instead.
10. CSV vs. JSON
CSV is useful for flat tables, while JSON supports nested structures.

Example CSV dataset:
age,income,churn
22,45000,0
35,62000,1
41,80000,0
Example JSON experiment configuration:
{
    "parameters": {"epochs": 50},
    "metrics": {"accuracy": 0.94}
}
Feature	CSV	JSON
Rows and columns	Natural format	Can represent them
Nested data	No native support	Yes
Native booleans and null	No	Yes
ML training datasets	Common	Sometimes used
Model configurations	Less common	Common
Python standard-library module	csv	json
11. Practical ML engineering applications
Today's exercises applied CSV operations to dataset preparation and reporting without external libraries.
Exercise	Application
01	Create a dataset one row at a time
02	Export multiple records
03	Read student records using indexes
04	Calculate count, sum, mean, and maximum
05	Create a customer churn dataset
06	Calculate customer churn rate and average income
07	Filter customers by income and export qualifying records
08	Analyze and export ML experiment results
Customer churn analysis (Exercise 6)
Churn indicates that a customer stopped using a service. In this example, 1 means churned and 0 means retained.
Churn rate = (churned customers / total customers) * 100
Average income = total income / total customers
Expected results for the practice dataset:
Total customers: 4
Churned customers: 2
Retained customers: 2
Churn rate: 50.00%
Average income: 60500.00
ML experiment results manager (Exercise 8)
The program writes experiment records, reads them back, converts numerical metrics to floats, calculates average accuracy, identifies the highest-accuracy model, and exports models meeting an accuracy threshold of 0.90.

Expected results for the supplied example:
Total models: 4
Average accuracy: 90.75%
Best model: Neural Network
Best accuracy: 96.00%
Qualified models: 2
These are sample metrics for practice, not results from actually training models. In real projects, accuracy alone is not always sufficient for choosing a model; precision, recall, and other task-specific metrics also matter.
12. Common mistakes and good practices
Mistake	Correct approach
"open(""file_path"", ""r"")"	"Use open(file_path, ""r"") to access the variable"
Files appearing at the repository root	"Use Path(__file__).resolve().parent / ""filename.csv"""
Treating CSV numbers as integers automatically	Convert with int() or float()
"Forgetting newline="""""	Include it when reading and writing CSV files
Skipping a DictReader header with next()	The header is already used as keys by default
Forgetting writeheader()	Call it when creating a CSV with DictWriter and a header is needed
"Using ""w"" when you want to preserve rows"	"Use ""a"" when appending, with duplicate/header handling as needed"
Calculating averages inside the loop	Accumulate totals in the loop, then calculate the final average afterward
Dividing by the number of records without checking it	Guard against zero records before division
Reusing file for nested input and output contexts	Prefer distinct names like source_file and output_file
For real-world datasets, also consider missing values, malformed numerical fields, and unexpected column names. A missing or invalid number can raise ValueError or TypeError during conversion. Do not silently ignore bad data without understanding why it occurred.
Fixing a warning in exercise descriptions
If a copied mathematical formula contains literal backslashes inside a triple-quoted string, Python may produce a SyntaxWarning about an invalid escape sequence. Use a raw string for the description:
r"""Exercise description containing a literal backslash: \[ ... \]"""
This is a documentation-string fix, not a change to the CSV calculation logic.
13. Quick reference
Syntax	Meaning
import csv	Import the CSV module
csv.reader(file)	Read rows as lists
csv.writer(file)	Create a sequence-based writer
csv.DictReader(file)	Read rows as dictionaries
csv.DictWriter(file, fieldnames=...)	Create a dictionary-based writer
writer.writerow(row)	Write one row
writer.writerows(rows)	Write multiple rows
writer.writeheader()	Write dictionary field names as the header
next(reader, None)	Consume the next row safely if it exists
"newline="""""	Let the CSV module handle line endings
"encoding=""utf-8"""	Use UTF-8 text encoding
"delimiter="";"""	Separate fields with semicolons
"""r"", ""w"", ""a"""	Read, write, append
int() / float()	Convert numeric strings
Path(__file__).resolve().parent	Locate the folder containing the script
Key takeaway: Read records, convert data types as needed, process the data, and write results in a predictable location. CSV provides a useful foundation for later work with pandas and machine learning datasets.
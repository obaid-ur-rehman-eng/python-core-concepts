# File handling practice

import csv
import os

# ---------- Writing a file ----------
with open("notes.txt", "w") as file:
    file.write("Python file handling\n")
    file.write("Line two\n")
    file.write("Line three\n")

# ---------- Reading the whole file ----------
with open("notes.txt", "r") as file:
    content = file.read()
print(content)

# ---------- Reading line by line ----------
with open("notes.txt", "r") as file:
    for line in file:
        print(line.strip())

# ---------- readlines() ----------
with open("notes.txt", "r") as file:
    lines = file.readlines()
print(lines)
print("Total lines:", len(lines))

# ---------- Append mode ----------
with open("notes.txt", "a") as file:
    file.write("Line four (appended)\n")

with open("notes.txt") as file:
    print(file.read())

# ---------- Saving a list to a file ----------
subjects = ["Python", "Maths", "Physics"]
with open("subjects.txt", "w") as file:
    for subject in subjects:
        file.write(subject + "\n")

with open("subjects.txt") as file:
    loaded = [line.strip() for line in file]
print(loaded)

# ---------- Checking if a file exists ----------
print(os.path.exists("notes.txt"))
print(os.path.exists("missing.txt"))

# ---------- Handling a missing file ----------
try:
    with open("missing.txt") as file:
        print(file.read())
except FileNotFoundError:
    print("File not found")

# ---------- Writing a CSV file ----------
students = [
    ["name", "marks"],
    ["Obaid", 85],
    ["Ali", 72],
    ["Sara", 90],
]
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students)

# ---------- Reading a CSV file ----------
with open("students.csv") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

# ---------- Reading CSV as dictionaries ----------
with open("students.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row["name"], "scored", row["marks"])

# ---------- Use case: save and load marks ----------
def save_marks(filename, marks):
    with open(filename, "w") as file:
        for m in marks:
            file.write(str(m) + "\n")

def load_marks(filename):
    with open(filename) as file:
        return [int(line.strip()) for line in file]

save_marks("marks.txt", [85, 72, 90])
marks = load_marks("marks.txt")
print("Marks:", marks)
print("Average:", sum(marks) / len(marks))
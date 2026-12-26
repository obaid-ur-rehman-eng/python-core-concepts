# Lists and dictionaries practice

# ================= LISTS =================

# ---------- Creating and accessing ----------
subjects = ["Python", "Maths", "Physics", "English"]
print(subjects[0])
print(subjects[-1])
print(subjects[1:3])
print(len(subjects))

# ---------- Adding and removing ----------
subjects.append("Chemistry")
subjects.insert(1, "Statistics")
print(subjects)

subjects.remove("Physics")
last = subjects.pop()
print("Popped:", last)
print(subjects)

# ---------- Sorting and useful functions ----------
marks = [85, 72, 90, 66, 78]
marks.sort()
print(marks)
marks.sort(reverse=True)
print(marks)
print(sum(marks), max(marks), min(marks))
print(85 in marks)

# ---------- Looping ----------
for i, subject in enumerate(subjects):
    print(i, subject)

# ---------- List comprehension ----------
squares = [n ** 2 for n in range(1, 6)]
print(squares)

even_numbers = [n for n in range(1, 11) if n % 2 == 0]
print(even_numbers)

# ---------- Nested list ----------
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(matrix[1][2])

# ================= DICTIONARIES =================

# ---------- Creating and accessing ----------
student = {"name": "Obaid", "age": 20, "city": "Peshawar"}
print(student["name"])
print(student.get("age"))
print(student.get("email", "Not available"))

# ---------- Adding, updating, removing ----------
student["field"] = "AI Engineering"
student["age"] = 21
print(student)

del student["city"]
removed = student.pop("field")
print("Removed:", removed)
print(student)

# ---------- keys, values, items ----------
person = {"name": "Ali", "age": 22, "city": "Lahore"}
print(person.keys())
print(person.values())

for key, value in person.items():
    print(f"{key}: {value}")

print("name" in person)

# ---------- Dictionary comprehension ----------
squares_dict = {n: n ** 2 for n in range(1, 6)}
print(squares_dict)

# ================= COMBINED =================

# ---------- List of dictionaries ----------
class_data = [
    {"name": "Obaid", "marks": 85},
    {"name": "Ali", "marks": 72},
    {"name": "Sara", "marks": 90},
]

for s in class_data:
    print(f"{s['name']} scored {s['marks']}")

all_marks = [s["marks"] for s in class_data]
print("Average:", sum(all_marks) / len(all_marks))

topper = max(class_data, key=lambda s: s["marks"])
print("Topper:", topper["name"])

# ---------- Use case: word counter ----------
text = "python is easy and python is powerful"
word_count = {}
for word in text.split():
    word_count[word] = word_count.get(word, 0) + 1
print(word_count)
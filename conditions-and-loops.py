# Conditions and loops practice

# ---------- if / elif / else ----------
marks = 72

if marks >= 80:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
else:
    print("Grade C")

age = 17
if age >= 18:
    print("Adult")
else:
    print("Minor")

# ---------- for loop ----------
subjects = ["Python", "Maths", "Physics", "English"]
for subject in subjects:
    print(subject)

for i in range(1, 6):
    print(i)

# ---------- while loop ----------
count = 1
while count <= 5:
    print("Count:", count)
    count += 1

# ---------- break ----------
for num in range(1, 11):
    if num == 6:
        print("Stopping at 6")
        break
    print(num)

# ---------- continue ----------
for num in range(1, 8):
    if num == 4:
        continue
    print(num)

# ---------- Nested loop (multiplication table) ----------
for i in range(1, 4):
    for j in range(1, 6):
        print(i * j, end="  ")
    print()

 # practice completed   
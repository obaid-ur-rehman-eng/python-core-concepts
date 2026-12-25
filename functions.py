# Functions practice

# ---------- Simple function ----------
def greet():
    print("Hello, welcome to Python functions!")

greet()
greet()

# ---------- Parameters and return ----------
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

print(add(10, 5))
print(subtract(10, 5))
print(multiply(10, 5))

def square(n):
    return n * n

print(square(6))

# ---------- Return multiple values ----------
def min_max(numbers):
    return min(numbers), max(numbers)

lowest, highest = min_max([4, 9, 1, 7])
print("Lowest:", lowest, "Highest:", highest)

# ---------- Default values ----------
def greet_student(name="Student"):
    print(f"Hello, {name}!")

greet_student()
greet_student("Obaid")

def power(base, exponent=2):
    return base ** exponent

print(power(5))
print(power(2, 5))

# ---------- Keyword arguments ----------
def student_info(name, age, city):
    print(f"{name} is {age} years old and lives in {city}.")

student_info("Ali", 21, "Lahore")
student_info(age=20, city="Peshawar", name="Obaid")

# ---------- *args ----------
def total(*numbers):
    return sum(numbers)

print(total(1, 2, 3))
print(total(10, 20, 30, 40))

# ---------- **kwargs ----------
def show_profile(**details):
    for key, value in details.items():
        print(f"{key}: {value}")

show_profile(name="Obaid", field="AI Engineering", city="Peshawar")

# ---------- Functions calling other functions ----------
def is_even(n):
    return n % 2 == 0

def count_even(numbers):
    count = 0
    for n in numbers:
        if is_even(n):
            count += 1
    return count

print("Even numbers:", count_even([1, 2, 3, 4, 5, 6]))

# ---------- Local and global variables ----------
x = 10

def show_local():
    x = 5
    print("Inside function:", x)

show_local()
print("Outside function:", x)

# ---------- Lambda function ----------
double = lambda n: n * 2
print(double(8))

numbers = [1, 2, 3, 4]
print(list(map(lambda n: n * 3, numbers)))

# ---------- Use case: marks and grade ----------
def average(marks):
    return sum(marks) / len(marks)

def get_grade(avg):
    if avg >= 80:
        return "A"
    elif avg >= 60:
        return "B"
    else:
        return "C"

marks_list = [85, 72, 90, 66, 78]
avg = average(marks_list)
print("Average marks:", avg)
print("Grade:", get_grade(avg))

# ---------- Use case: simple calculator ----------
def calculator(a, b, operation):
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b == 0:
            return "Cannot divide by zero"
        return a / b
    else:
        return "Unknown operation"

print(calculator(10, 5, "add"))
print(calculator(10, 0, "divide"))
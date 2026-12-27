# OOP basics practice

# ---------- Class and object ----------
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print(f"{self.name} says Woof!")

dog1 = Dog("Tommy", 3)
dog2 = Dog("Bruno", 5)
print(dog1.name, dog1.age)
dog1.bark()
dog2.bark()

# ---------- Methods that use attributes ----------
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

    def grade(self):
        avg = self.average()
        if avg >= 80:
            return "A"
        elif avg >= 60:
            return "B"
        return "C"

    def show(self):
        print(f"{self.name}: average {self.average():.1f}, grade {self.grade()}")

s1 = Student("Obaid", [85, 72, 90])
s2 = Student("Ali", [55, 62, 58])
s1.show()
s2.show()

# ---------- Class attribute ----------
class Car:
    wheels = 4

    def __init__(self, brand):
        self.brand = brand

car1 = Car("Toyota")
car2 = Car("Honda")
print(car1.brand, car1.wheels)
print(car2.brand, Car.wheels)

# ---------- Changing attributes ----------
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough balance")
        else:
            self.balance -= amount

account = BankAccount("Obaid", 1000)
account.deposit(500)
account.withdraw(300)
account.withdraw(5000)
print("Balance:", account.balance)

# ---------- __str__ method ----------
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} by {self.author}"

book = Book("Python Basics", "Ali")
print(book)

# ---------- Inheritance ----------
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} makes a sound")

class Cat(Animal):
    def speak(self):
        print(f"{self.name} says Meow!")

class Cow(Animal):
    def speak(self):
        print(f"{self.name} says Moo!")

animals = [Animal("Generic"), Cat("Kitty"), Cow("Gaay")]
for a in animals:
    a.speak()

# ---------- super() ----------
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def show(self):
        print(f"{self.name} manages {self.team_size} people")

m = Manager("Sara", 90000, 5)
m.show()
print(m.salary)
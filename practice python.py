# 1 User se paidaish ka saal lo aur us ki umar batao.

birth=int(input("Enter your date of birth : "))
year=2026

x=birth - year
print(f"your age is{x} sir")

# 2 Ek number lo aur batao positive hai, negative ya zero.

num=int(input("Enter a number : "))
if num >=1:
    print(f"these {num} number is positive ")
elif num ==0:
    print(f"the {num} number is zero")
else:
    print("negative")

# 3 Batao number even hai ya odd.

x=int(input("enter any number: "))

if x%2==0:
    print("the number is Even")
else:
    print(f"the {x} number is Odd")

# 4 Marks ke hisaab se grade do: 80+ A, 70–79 B, 60–69 C, 50–59 D, baaqi Fail. 0 se kam ya 100 se zyada par "Invalid marks" likho.

marks=int(input("Enter number for grades: "))
if marks>=80:
    grade="A"
elif marks>=70 and marks<=80:
    grade="B"
elif marks>=60 and marks<=70:
    grade="C"
elif marks>=50 and marks<=60:
    grade="D"
else:
    grade="FAIL"
print("the grade of student is ",grade)
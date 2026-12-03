# Python fundamentals required for Django

# Variables and data types
name = "Madan"
age = 22
skills = ["Python", "Django", "SQL"]

# Conditions
if age >= 18:
    print("Adult")

# Loop
for skill in skills:
    print(skill)

# Function
def greet(name):
    return f"Hello, {name}!"

print(greet(name))

# OOP
class Student:
    def __init__(self, name):
        self.name = name

student = Student("Madan")
print(student.name)

# Exception handling
try:
    result = 10 / 2
    print(result)
except ZeroDivisionError:
    print("Cannot divide by zero")
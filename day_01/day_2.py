# Day 2 of 30 Days of Python. 12/28/2026 

# Day 2 Exercises

# 1. Level 1 Exercises - Declaring variables and Printing

name = "Sway"
age = 25
is_student = True

is_employed, user_age, user_name, hourly_rate = True, 25, "Sway", 15.0

print(is_employed, user_age, user_name, hourly_rate)

# 2. Level 2 Exercises - Using Built-in Functions and Arithmetic Operations

print(len(name))

radius = 30
pi = 3.14159
area = pi * radius ** 2
print(area)

circumference = 2 * pi * radius
print(circumference)

user_radius = float(input("What is the radius? "))
user_area = pi * user_radius ** 2
print(user_area)

user_circu = 2 * pi * user_radius
print(user_circu)

# 3. Using the built-in input function to get user data 

user_name = str(input("what is your name? "))
user_age = int(input("what is your age? "))
user_is_student = input("are you a student? (yes/no) ").strip().lower() == "yes"

print(user_name, user_age, user_is_student)
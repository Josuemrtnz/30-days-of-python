# Day 3 of 30 Days of Python. 12/31/2026 

# Day 3 Exercises
age = 19
height = 5.5
num_complex = 1j

# 1. Calculate the area of a triangle
base = int(input("Enter base: "))
height = int(input("Enter height: "))

area = 0.5 * base * height

print("The area of the triangle is:", int(area))

# 2. Calculate the perimeter of a triangle
side_a = int(input("Enter side a: "))
side_b = int(input("Enter side b: "))   
side_c = int(input("Enter side c: "))

perimeter = side_a + side_b + side_c

print("The perimeter of the triangle is: ", perimeter)

# 3. Calculate the area and perimeter of a rectangle
len_rectangle = int(input("Enter length of rectangle: "))
width_rectangle = int(input("Enter width of rectangle: "))

area_rectangle = len_rectangle * width_rectangle
perimeter_rectangle = 2 * (len_rectangle + width_rectangle)

print("The area of the rectangle is: ", area_rectangle)
print("The perimeter of the rectangle is: ", perimeter_rectangle)

# 4. Calculate the area and circumference of a circle
radius = int(input("Enter radius of circle: "))

circle_area = 3.14 * radius ** 2
circle_circumference = 2 * 3.14 * radius

print("The area of the circle is: ", circle_area)
print("The circumference of the circle is: ", float(circle_circumference))

# 5. Compare the length of strings and determine which one is longer. 

string1 = "python"
string2 = "dragon"

# Compare the length of strings and determine which one is longer.
print("Length of string1: ", len(string1))
print("Length of string2: ", len(string2))

# Compare the length of strings and see if they have "on" in them.
if len(string1) > len(string2):
    print("String1 is longer than String2")
elif len(string1) < len(string2):
    print("String2 is longer than String1")
else:
    print("Both strings are of equal length")

if "on" in string1 and "on" in string2:
    print("Both strings contain 'on'")
elif "on" in string1 and "on" not in string2:
    print("OnlyString1 contains 'on'")
elif "on" in string2 and "on" not in string1:
    print("Only String2 contains 'on'")
else:
    print("Neither string contains 'on'")

# Find the length of the text python and convert the value to float and convert it to string.
length_python = len("python")
length_python_float = float(length_python)
length_python_str = str(length_python_float)

print("Length of 'python' as float: ", length_python_float)
print("Length of 'python' as string: ", length_python_str)

print(type(length_python_float))
print(type(length_python_str))

# Even numbers are divisible by 2 and the remainder is zero. How do you check if a number is even or not using python?
int_num = int(input("Enter an interger: "))

if int_num % 2 == 0:
    print(int_num, "is an even number.")
else:
    print(int_num, "is an odd number.")

# Check if the floor division of 7 by 3 is equal to the int converted value of 2.7.
floor_division = 7 // 3
int_converted = int(2.7)

if floor_division == int_converted:
    print("The floor division of 7 by 3 is equal to the int converted value of 2.7.")
else:
    print("The floor division of 7 by 3 is not equal to the int converted value of 2.7.")

#ended at 18. 
#testing code now 
a = 7
print(a)


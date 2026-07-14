# to print
print("hello")

# to add comment  - use #

#Variable
a = 3
# here no need to explicitly tell any return type
print(a)

Str = "Hello world"
print(Str)

# we can also create multiple variable in single line
b, c, d = 5, 6.7, "Great"

# to print string and integer together -> 2 different datatypes
# print("Value is" + b)  # this will throw an error in python -> TypeError: can only concatenate str (not "int") to str
# format method
print("{} {}".format("Value is", b))

# how to know what kind of datatype each variable in having
# type() method
print(type(b))
print(type(c))
print(type(d))

# Understand how to manipulate strings and print them.
# Create a variable named greeting and assign it the string "Welcome to Python Programming".
#
# Print the greeting variable.
#
# Modify the string to include your instructor name "Rahul!". For example, "Welcome to Python Programming, [Instructor Name]!" and print the modified string.
#
# Expected Result:
# Welcome to Python Programming
# Welcome to Python Programming, Rahul!
# Solution
greeting = "Welcome to Python Programming"
print(greeting)
print("{}, {}".format(greeting, "Rahul!"))

# Variable Assignment and Types
# Create three variables: age, height, and favorite_color. Assign them values 25, 5.9, blue:
#
# age: an integer (e.g., 25)
#
# height: a float (e.g., 5.9)
#
# favorite_color: a string (e.g., "blue")
#
# Use the print function to display each variable and its type using the type() function.
#
# Expected Result:
# Age: 25 | Type: <class 'int'>
# Height: 5.9 | Type: <class 'float'>
# Favorite Color: blue | Type: <class 'str'>
# Solution
age = 25
height = 5.9
favorite_color = "blue"

print(f"Age: {age} | Type: {type(age)}")
print(f"Height: {height} | Type: {type(height)}")
print(f"Favorite Color: {favorite_color} | Type: {type(favorite_color)}")

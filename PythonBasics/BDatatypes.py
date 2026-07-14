# Datatypes in python
# in pyton we need not declare a datatype while declaring a variable like c or c++, but we will use type() to know which datatype
# 1] Numeric
# 2] String
# 3] List
# 4] Tuple
# 5] Dictionary

print("***********************************************************")
# 1] Numeric -> used to hold numeric values like
# a] int -> holds integers of non-limited length  -> 100
# b] float -> holds floating precision numbers and it's accurate upto 15 decimal places.  -? 3.454
# c] long -> holds long integers(exists in python 2x, deprecated in python 3x)
# d] complex -> holds complex numbers -> 100+3j

print("***********************************************************")
# 2] string -> string is a sequence of characters -> represented by either single or double quotes
# + operator we can use to concatenate 2 or more same datatype but not for different datatypes

print("***********************************************************")
# 3] List -> same like array in c and c++, is a datatype that allows multiple values and can be with different datatypes
# to create use []
# in python list we can send different datatypes
values = [1, 2, "rahul", 4, 5]
print(values[0])  # output 1
print(values[3])  # 4
# to print last values
print(values[-1])
# sub values
print(values[1:3])  # exclude last index  ->  [2, 'rahul']
# to insert any values in between list
values.insert(3,"shetty")
print(values)                           # [1, 2, 'rahul', 'shetty', 4, 5]
# to add values at the end
values.append("End")
print(values)                           # [1, 2, 'rahul', 'shetty', 4, 5, 'end']
# to update values with new value
values[2] = "Rahul"
print(values)                           # [1, 2, 'Rahul', 'shetty', 4, 5, 'End']
# to delete any values
del values[0]
print(values)                           # [2, 'Rahul', 'shetty', 4, 5, 'End']

print("***********************************************************")
# 4] Tuple -> does same thing like list but tuple is immutable where as list is mutable
# immutable(locked) - data write protected - once we declare tuple values we can not change it in future but in list we can change/update
# use () for tuple
val = (1, 2, "rahul", 4.5)
print(val[1])
#val[2] = "RAHUL"  # gives error

print("***********************************************************")
# 5] Dictionary -> unordered sequence of data with key:values pair
dic = {"a":2, 4:"bcd", "c":"Hello world"}
print(dic[4])
print(dic["c"])

print("***********************************************************")
# How to create dictionary at run time
dict = {}
print(dict)
dict["firstname"] = "Rahul"
dict["lastname"] = "shetty"
dict["gender"] = "Male"
print(dict)
print(dict["lastname"])

print("***********************************************************")
# Coding exercices
# Exploring Tuples
# Create a tuple named person that contains three elements: a name (string), an age (integer), and a height (float) with the below values.
#
# "Rahul", 25, 5.9
#
# Print the second element of the tuple.
person = ("Rahul", 25, 5.9)
print("Age: " + str(person[1]))
# or
print("{}{}".format("Age: ", person[1]))

# Understanding Dictionaries
# Create a dictionary named car with the following keys: make, model, year, and color. Assign appropriate values to each key.
#     "make": "Toyota",
#     "model": "Camry",
#     "year": 2020,
#     "color": "Blue"
# Print the value associated with the model key.
# Add a new key called owner and assign it the name "Rahul".
# Print the entire dictionary.
# Expected Result:

car = {"make": "Toyota", "model": "Camry", "year": 2020, "color": "Blue"}
print("Car model :" + car["model"])
car["owner"] = "Rahul"
print("{}{}".format("Updated car dictionary: ", car))
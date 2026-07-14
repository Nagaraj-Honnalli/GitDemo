str = "RahulShettyAcademy.com"
str1 = " Consulting firm"
str3 = "RahulShetty"

print(str[1])  #a

# to extract substring from main string
print(str[0:5])   # from 1 to 5

# concatenate 2 strings
# we can use + operator because both are same datatype
print(str + str1)

# to check a string present in another string or not
print(str3 in str)    # will print true if it is present

# split string  -> break into 2 parts and assign it to a list
# split based upon .
var = str.split(".")
print(var)
# extract from splitted
print(var[0])

# strip -> trim -> is to remove white spaces from beginning or end of the string
str4 = " great "
print(str4)
print(str4.strip())
# to remove only beginning white spaces
print(str4.lstrip())
# to remove only end white spaces
print(str4.rstrip())


class BasicCalculator:
    def __init__(self, a, b):
        self.firstNum = a
        self.secondNum = b

    def addition(self):
        return self.firstNum + self.secondNum

    def subtraction(self):
        return self.firstNum - self.secondNum

    def multiplication(self):
        return self.firstNum * self.secondNum

    def division(self):
        return self.firstNum / self.secondNum


# Understanding class creation in Python
# Objective: Create a basic calculator class to perform addition, subtraction, multiplication, and division.
# Instructions:
# Create a class named BasicCalculator.
# Define a constructor that initializes two numbers. Use numbers 10 & 5
# Implement methods for:
# Addition
# Subtraction
# Multiplication
# Division
# Each method should return the result of the operation.
# Create an instance of the BasicCalculator class and demonstrate the functionality of each method.
class BasicCalculator:
    def __init__(self, a, b):
        self.firstNum = a
        self.secondNum = b

    def addition(self):
        return self.firstNum + self.secondNum

    def subtraction(self):
        return self.firstNum - self.secondNum

    def multiplication(self):
        return self.firstNum * self.secondNum

    def division(self):
        return self.firstNum / self.secondNum

obj = BasicCalculator(10, 5)
print("Addition: ", obj.addition())
print("Subtraction: ", obj.subtraction())
print("Multiplication: ", obj.multiplication())
print("Division: ", obj.division())

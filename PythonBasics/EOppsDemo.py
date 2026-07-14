# Class -> classes are nothing but user defined blue print or prototype
# Ex: Calculator -> add, sub, multiplication, division
# class called calculator -> have methods called add, sub, multiplication, division
# this calculator is a blue print that anyone can use that class called
# and perform any task from that class
# we are just providing how calculator looks like
# a class will have methods, class variables, instance variables, constructors etc
# Class declarations -> class keyword
class Calculator:
    num = 100   # class variable -> declared inside class
    # instance variables -> declared inside constructor
    # class variables constant always
    # default constructor
    # constructor name is not class name it is always init
    # self is object
    def __init__(self, a, b):  # Parameterized constructor
        self.firstNumber = a    # instance variables
        self.secondNumber = b   # instance variables
        # instance variables keep on changing for every object creation but not class variables
        # in python we can not called instance variables wihout self
        print("I am called automatically when object is created")
    # we are not calling it down, but it will called automaticaly when object is created

    # functions used inside class are called methods
    def getData(self):
        print("I am now executing as a method in class")
    # we can not call class method inside class
    # we have create object of that class to call that function
    # to do that we have to come outside of class

    # class and instance variables
    def Summation(self):
        return self.firstNumber + self.secondNumber + Calculator.num  # also we can use self.num
    # with self we can call both instance and class variables
    # but with Classname. we can not call instance variables

# creating object of class
obj = Calculator(2, 3)  # syntax to create object in class
# how many arguments we are passing when obj created that many variables should be there in constructor to receive those arguments
# otherwise it will throw an error
obj.getData()
print(obj.Summation())

obj1 = Calculator(4, 5)
obj1.getData()
print(obj1.Summation())

#Constructor is method and it is automatically called when object of class is created.
# self keyword is mandatory for calling variable names into method
# instance and class variables have whole different purpose
# constructor name should be __init__
# new create is not required when creating object

# In python, or in any programming language function is a group of any related statements that perform a specific task.
# keyword is -> def
# Declaring/creation a function
def GreetMe():
    print("Good Morning")

# Calling a function
GreetMe()

print("*************Parametrized function***************")
# we wanted to send some parameter
def Greeting(name):
    print("Good morning " + name)

Greeting("Rahul shetty")

print("****************************")
# adding 2 integer
def AddIntegers(a, b):
    #print(a + b)
    # also instead of printing we can return
    return a+ b

#AddIntegers(2,3)
print(AddIntegers(2, 3))
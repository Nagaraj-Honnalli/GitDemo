# Inheritance - acquiring properties from parent class
# once we declare method and variables in parent class and inherite that class in child class
# we can directly inherit all method and variables
from PythonBasics.EOppsDemo import Calculator # importing from parent class EOppsDemo

class ChildImpl(Calculator):  # syntax to inherit parent class
    num2 = 200

    # when parent class has constructor then we have create constructor for chils class to make connection
    def __init__(self):
        Calculator.__init__(self, 2, 10)

    def getCompleteData(self):
        return self.num2 + self.num + self.Summation()
        # here we are getting access to parent class variables and method also

obj = ChildImpl()
print(obj.getCompleteData())

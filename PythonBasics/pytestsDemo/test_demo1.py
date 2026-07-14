# any pytest file should start with test_ or end with _test and any test method should also start with test_ otherwise pytest will not consider that method as a test method and it will not execute that method
# pytest will automatically discover all the test cases and execute them
# as per pytest stadard any code should be in function only, if we write any code outside function then that code will execute but it will not consider that code as a test case and it will not execute that code as a test case
# pytest will execute all the test cases in alphabetical order
# in pytest every method is considered as a test case and every test case will execute independently, if we want to execute some code before and after every test case then we can use setup and teardown method
# in pytest we can not have multiple test methods with same name because if we have in pytest it will overide with last one and it will execute only last one, if we want to execute multiple test cases with same name then we can use parameterization in pytest
# we can mark (tag) tests @pytest.mark.smoke and then run with -m
# datadriven and parameterization can be down with return statements in tuple format
import pytest

@pytest.mark.smoke                             # smoke costume mark
def test_firstProgram(setup):
    print("Hello")

@pytest.mark.xfail                             # this will run but in output we won't [ass fail result -> this we need when this need to be run for further test cases but reporting not required
def test_secondGreetCreditCard():
    print("Welcome to Python")


def test_crossBrowser(crossBrowser):           # crossBrowser fixture from conftest
    print(crossBrowser)                        # this test will run 3 times as 3 parameter we are passing
    print(crossBrowser[0])                     # Chrome, firefox, IE
    print(crossBrowser[1])                     # Rahul, Shetty, SS
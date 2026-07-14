# to give idea about fixture to any test case we need to pass fixture method as an argument for that test
# it will 1st execute complete fixture and then test case
# other test case do not have impact bcz we are not passing argument for those test cases
# used fixture from conftest.py
# when self we are passing in many test cases we can bring them in one class for generalising
# @pytest.mark.use fixtures("setup") when we do this it will apply setup fixture to all the methods present in that class
import pytest

@pytest.mark.usefixtures("setup")
class TestExample:

    def test_fixtureDemo(self):
        print("I will be execute steps in fixture demo method")

    def test_fixtureDemo1(self):
        print("I will be execute steps in fixture demo1 method")

    def test_fixtureDemo2(self):
        print("I will be execute steps in fixture demo2 method")

    def test_fixtureDemo3(self):
        print("I will be execute steps in fixture demo3 method")


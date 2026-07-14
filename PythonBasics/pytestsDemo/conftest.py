# fixture are used as setup and teardown methods for test cases - conftest file to generalize
# fixture and make it available to all test case

import pytest

@pytest.fixture(scope="class")
def setup():
    print("I will be executing 1st")
    yield                               # this is for teardown -> whatever we will write after this keyword will be treated as test teardown
    print("I will be execute last")


# scope="class" this is to execute fixtures only ones before for those and then all function inside that class
# without this fixtures will be executed for every functions inside class

@pytest.fixture()
def dataLoad():
    print("user profiler data is being created")
    return ["Rahul", "Shetty", "rahulshettyacademy.com"]


# sending multiple parameter in single tst run
@pytest.fixture(params=[("chrome","Rahul", "Shetty"), ("firefox", "Shetty"), ("IE", "SS")])               # this fixture will pass all 3 parameter one by one to test case as an input -> running test with multiple dataset
def crossBrowser(request):                            # every parameter will be sent to this request instance we need to use this request when when need to be pass to test case one by one
    return request.param

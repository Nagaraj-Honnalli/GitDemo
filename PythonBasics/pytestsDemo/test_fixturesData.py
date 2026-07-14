import pytest


@pytest.mark.usefixtures("dataLoad")     # from conftest
class TesteExample2:
    def test_editProfile(self, dataLoad):     # when fixture is returning something then it is mandatory to pass that fixture name
        print(dataLoad)

# data from fixture will completely catched here when we are printing the whole data is printed
# interview question - in what condition we need to pass fixtures name though we have declared globally - when fixture is returning something

# to print data individually
class TesteExample3:
    def test_editProfile(self, dataLoad):     # when fixture is returning something then it is mandatory to pass that fixture name
        print(dataLoad[0])
        print(dataLoad[2])
# with assertion
import pytest

# we can divide test cases like smoke and regression and so on with mark keyword
@pytest.mark.smoke
@pytest.mark.skip              # skip test 
def test_firstProgram():
    msg = "Hello"
    assert msg == "Hello"  # test will fail because msg is not equal to Hi

def test_SecondCreditCard():
    a = 4
    b = 6
    assert a+2 == b, "Addition do not match"  # to print custom message when test will fail because msg is not equal to Hi
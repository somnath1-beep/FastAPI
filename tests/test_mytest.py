from app import calculation
import pytest
@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 5),
    (1, 1, 2),
    (0, 0, 0)
])
def testsum(a, b, expected):# function name must start with test to be recognized by pytest
    #print("This is a test function.")
    assert calculation.sum(a, b) == expected  # This is a placeholder assertion for the test function.

@pytest.fixture# below is a fixture function that will always run before those test function that use it as an argument.
def setup():
    #print("Setting up the test environment.")
    yield
    #print("\nTearing down the test environment.")
def testsubtract(setup):
    assert calculation.subtract(5, 3) == 2
def testmultiply(setup):
    assert calculation.multiply(2, 3) == 6
def testdivide(setup):
    assert calculation.divide(6, 3) == 2
    try:
        calculation.divide(6, 0)
    except ValueError as e:
        #print("Caught an exception:", e)
        assert str(e) == "Cannot divide by zero."
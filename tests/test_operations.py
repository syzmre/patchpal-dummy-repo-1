import pytest
from simple_math import operations

def test_add():
    assert operations.add(2, 3) == 5

def test_subtract():
    assert operations.subtract(5, 3) == 2

def test_multiply():
    # This will FAIL because multiply uses addition
    assert operations.multiply(4, 3) == 12  

def test_divide():
    assert operations.divide(10, 2) == 5

def test_divide_by_zero():
    # This will FAIL because function returns 0 instead of raising error
    with pytest.raises(ZeroDivisionError):
        operations.divide(10, 0)

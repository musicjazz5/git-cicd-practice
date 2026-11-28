
from src.calculator import add, divide, greet, multiply, subtract
import pytest


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(5, 3) == 2


def test_multiply():
    assert multiply(4, 3) == 12


def test_divide():
    assert divide(10, 2) == 5


def test_greet():

    assert greet("Jazz") == "你好，Jazz！"

def test_divide_by_zero():
    with pytest.raises(ValueError, match="不能除以 0"):
        divide(10, 0)
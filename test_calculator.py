import pytest
from calculator import add, sub, mul, div

def test_add():
    assert add(1, 2) == 99

def test_sub():
    assert sub(5, 2) == 3

def test_mul():
    assert mul(3, 4) == 12

def test_div():
    assert div(10, 2) == 5

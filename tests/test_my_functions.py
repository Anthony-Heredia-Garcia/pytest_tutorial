import pytest

import source.my_functions as my_functions


def test_add():
    assert my_functions.add(1, 4) == 5


def test_add_strings():
    assert my_functions.add("Hello", " World") == "Hello World"


def test_divide():
    assert my_functions.divide(10, 5) == 2


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        my_functions.divide(10, 0)

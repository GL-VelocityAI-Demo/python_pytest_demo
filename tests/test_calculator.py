import pytest
from src.calculator import add, divide

def test_add():
    assert add(2, 3) == 5

def test_divide_by_zero():
    # This test passes only if the code raises a ValueError
    with pytest.raises(ValueError):
        divide(10, 0)

@pytest.mark.parametrize("test_input, expected", [
    ((1, 1), 2),
    ((2, 2), 4),
    ((10, 5), 15),
])
def test_add_bulk(test_input, expected):
    assert add(test_input[0], test_input[1]) == expected
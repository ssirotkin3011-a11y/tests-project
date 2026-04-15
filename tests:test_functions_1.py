import pytest
from src.functions import summator, divider, format_name


@pytest.mark.parametrize("a,b,result", [
    (2, 2, 4),
    (0, 5, 5),
    (-1, 1, 0),
])
def test_summator(a, b, result):
    assert summator(a, b) == result


@pytest.mark.parametrize("a,b,result", [
    (6, 2, 3),
    (9, 3, 3),
])
def test_divider(a, b, result):
    assert divider(a, b) == result


def test_divider_zero():
    with pytest.raises(ValueError):
        divider(5, 0)


@pytest.mark.parametrize("name,expected", [
    ("сергей", "Сергей"),
    ("  иван ", "Иван"),
])
def test_format_name(name, expected):
    assert format_name(name) == expected
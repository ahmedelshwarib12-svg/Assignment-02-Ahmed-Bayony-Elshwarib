import pytest

from fuel import convert, gauge


def test_convert_valid():
    assert convert("1/2") == 50
    assert convert("1/4") == 25
    assert convert("3/4") == 75
    assert convert("0/5") == 0
    assert convert("5/5") == 100
    assert convert("100/100") == 100


def test_convert_rounding():
    assert convert("1/3") == 33
    assert convert("2/3") == 67
    assert convert("1/100") == 1
    assert convert("99/100") == 99
    assert convert("1/101") == 1
    assert convert("100/101") == 99


def test_convert_value_error():
    # X greater than Y
    with pytest.raises(ValueError):
        convert("3/2")
    with pytest.raises(ValueError):
        convert("101/100")
    # Not integers
    with pytest.raises(ValueError):
        convert("cat/dog")
    with pytest.raises(ValueError):
        convert("1.5/3")
    with pytest.raises(ValueError):
        convert("1/2.5")
    # Wrong format
    with pytest.raises(ValueError):
        convert("three/four")
    with pytest.raises(ValueError):
        convert("1")
    with pytest.raises(ValueError):
        convert("1/2/3")
    with pytest.raises(ValueError):
        convert("")
    with pytest.raises(ValueError):
        convert("1/")
    with pytest.raises(ValueError):
        convert("/2")
    # Negative values
    with pytest.raises(ValueError):
        convert("-1/2")
    with pytest.raises(ValueError):
        convert("1/-2")


def test_convert_zero_division():
    with pytest.raises(ZeroDivisionError):
        convert("1/0")
    with pytest.raises(ZeroDivisionError):
        convert("0/0")


def test_gauge_empty():
    assert gauge(0) == "E"
    assert gauge(1) == "E"


def test_gauge_full():
    assert gauge(99) == "F"
    assert gauge(100) == "F"


def test_gauge_percentage():
    assert gauge(2) == "2%"
    assert gauge(50) == "50%"
    assert gauge(98) == "98%"

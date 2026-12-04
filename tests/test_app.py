
from app import valid_grade


def test_minimum_grade():
    assert valid_grade(0) == True


def test_maximum_grade():
    assert valid_grade(100) == True


def test_negative_grade():
    assert valid_grade(-1) == False


def test_grade_above_100():
    assert valid_grade(101) == False


def test_boolean_value():
    assert valid_grade(True) == False


def test_string_value():
    assert valid_grade("90") == False

def test_float_value():
    assert valid_grade(90.5) is False
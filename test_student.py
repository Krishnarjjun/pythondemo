import pytest
from student import add_student, cal_grade

def test_cal_grade():
    assert cal_grade(95) == "A"
def test_cal_grade():
    assert cal_grade(85) == "B"
def test_cal_grade():
    assert cal_grade(65) == "C"
def test_cal_grade():
    assert cal_grade(35) == "D"


def test_add_student():
    student = add_student(101,"ganesh",85)

    assert student["roll_no"] == 101
    assert student["name"] == "ganesh"
    assert student["marks"] == 85
    assert student["grade"] == "B"
def test_missing_data():
    with pytest.raises(ValueError):
        add_student("", "ganesh",85)
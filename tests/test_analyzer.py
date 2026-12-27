"""Unit tests for the grade_analyzer package using pytest."""

# type: ignore[import-not-found]
import pytest  # type: ignore[import-not-found]
from grade_analyzer import (
    ScholarshipStudent,
    StudentRecord,
    assign_grade,
    calculate_percentage,
)


def test_calculate_percentage():
    """Test percentage calculation with valid and invalid inputs."""
    assert calculate_percentage(80, 100) == 80.0
    assert calculate_percentage(45, 50) == 90.0
    for obtained, total in ((50, 0), (-1, 100), (101, 100)):
        with pytest.raises(ValueError):
            calculate_percentage(obtained, total)
    with pytest.raises(TypeError):
        calculate_percentage("50", 100)


def test_assign_grade():
    """Test letter grade assignment boundaries."""
    assert assign_grade(90) == "A"
    assert assign_grade(85) == "A"
    assert assign_grade(75) == "B"
    assert assign_grade(65) == "C"
    assert assign_grade(50) == "D"
    assert assign_grade(78) == "B"
    assert assign_grade(40) == "F"
    for percentage in (-1, 101, float("nan"), float("inf")):
        with pytest.raises(ValueError):
            assign_grade(percentage)
    with pytest.raises(TypeError):
        assign_grade(True)


def test_student_record():
    """Test StudentRecord summary output."""
    student = StudentRecord("Ali", [80, 90, 85])
    summary = student.get_summary()
    assert summary["name"] == "Ali"
    assert summary["percentage"] == 85.0
    assert summary["grade"] == "A"

    empty_student = StudentRecord("Noor", [])
    assert empty_student.get_summary()["percentage"] == 0.0
    assert empty_student.get_summary()["grade"] == "F"

    for marks in ([-1], [101], [float("nan")]):
        with pytest.raises(ValueError):
            StudentRecord("Invalid", marks)
    with pytest.raises(TypeError):
        StudentRecord("Invalid", ["90"])
    with pytest.raises(ValueError):
        StudentRecord(" ", [90])
    with pytest.raises(TypeError):
        StudentRecord("Ali", "90")


def test_scholarship_student():
    """Test inheritance and scholarship eligibility check."""
    scholar = ScholarshipStudent("Sara", [90, 92, 88], min_percentage=85.0)
    assert scholar.is_eligible() is True
    assert ScholarshipStudent("Sara", [80], min_percentage=85).is_eligible() is False
    for threshold in (-1, 101, float("inf")):
        with pytest.raises(ValueError):
            ScholarshipStudent("Sara", [90], min_percentage=threshold)

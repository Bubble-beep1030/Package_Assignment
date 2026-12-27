"""Utility functions for calculating and validating student marks."""

import math


def _validate_number(value, name):
    """Validate a finite int or float, excluding booleans."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be an int or float.")
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError(f"{name} must be finite.")


def calculate_percentage(obtained_marks, total_marks=100):
    """Calculate the percentage from obtained and total marks.

    Parameters
    ----------
    obtained_marks : float or int
        The marks scored by the student.
    total_marks : float or int, optional
        The maximum possible marks (default is 100).

    Returns
    -------
    float
        The calculated percentage rounded to two decimal places.

    Examples
    --------
    >>> calculate_percentage(85, 100)
    85.0
    >>> calculate_percentage(45, 50)
    90.0

    Raises
    ------
    TypeError
        If either argument is not an int or float, or is a boolean.
    ValueError
        If total_marks is not positive, or obtained_marks is outside
        the range from zero to total_marks.
    """
    _validate_number(obtained_marks, "obtained_marks")
    _validate_number(total_marks, "total_marks")
    if total_marks <= 0:
        raise ValueError("Total marks must be greater than zero.")
    if obtained_marks < 0 or obtained_marks > total_marks:
        raise ValueError("Obtained marks must be between zero and total marks.")
    return round((obtained_marks / total_marks) * 100, 2)


def assign_grade(percentage):
    """Assign a letter grade based on a percentage score.

    Parameters
    ----------
    percentage : float
        The percentage score (0 to 100).

    Returns
    -------
    str
        The corresponding letter grade ('A', 'B', 'C', 'D', or 'F').

    Examples
    --------
    >>> assign_grade(92.0)
    'A'
    >>> assign_grade(45.0)
    'F'

    Raises
    ------
    TypeError
        If percentage is not an int or float, or is a boolean.
    ValueError
        If percentage is not finite or is outside the range from zero to 100.
    """
    _validate_number(percentage, "percentage")
    if percentage < 0 or percentage > 100:
        raise ValueError("Percentage must be between 0 and 100.")

    if percentage >= 85:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 65:
        return "C"
    elif percentage >= 50:
        return "D"
    return "F"

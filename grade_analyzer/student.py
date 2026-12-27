"""Object-oriented classes for managing student grades."""

from .utils import _validate_number, assign_grade, calculate_percentage


class StudentRecord:
    """A class to represent a student's academic marks and grade.

    Parameters
    ----------
    name : str
        The full name of the student.
    marks_list : list of float or int
        A list of marks obtained in different subjects.

    Attributes
    ----------
    name : str
        Student's name.
    marks : list
        List of subject marks.
    """

    def __init__(self, name, marks_list):
        if not isinstance(name, str):
            raise TypeError("name must be a string.")
        if not name.strip():
            raise ValueError("name must not be empty.")
        if not isinstance(marks_list, (list, tuple)):
            raise TypeError("marks_list must be a list or tuple.")

        marks = list(marks_list)
        for mark in marks:
            _validate_number(mark, "Each mark")
            if mark < 0 or mark > 100:
                raise ValueError("Each mark must be between 0 and 100.")

        self.name = name
        self.marks = marks

    def _compute_average(self):
        """Non-public helper method to calculate average marks."""
        if not self.marks:
            return 0.0
        return sum(self.marks) / len(self.marks)

    def get_summary(self):
        """Generate a dictionary summary of the student's performance.

        Returns
        -------
        dict
            Contains name, average percentage, and final letter grade.
        """
        avg_marks = self._compute_average()
        percentage = calculate_percentage(avg_marks, total_marks=100)
        grade = assign_grade(percentage)
        return {
            "name": self.name,
            "percentage": percentage,
            "grade": grade,
        }


class ScholarshipStudent(StudentRecord):
    """Child class representing a student evaluated for scholarship.

    Inherits from StudentRecord and checks scholarship eligibility.

    Parameters
    ----------
    name : str
        The full name of the student.
    marks_list : list of float or int
        A list of marks obtained in different subjects.
    min_percentage : float, optional
        Minimum percentage required for scholarship (default is 85.0).
    """

    def __init__(self, name, marks_list, min_percentage=85.0):
        super().__init__(name, marks_list)
        _validate_number(min_percentage, "min_percentage")
        if min_percentage < 0 or min_percentage > 100:
            raise ValueError("min_percentage must be between 0 and 100.")
        self.min_percentage = min_percentage

    def is_eligible(self):
        """Check if the student qualifies for a merit scholarship.

        Returns
        -------
        bool
            True if percentage meets or exceeds min_percentage, else False.
        """
        summary = self.get_summary()
        return summary["percentage"] >= self.min_percentage

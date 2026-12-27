"""Grade Analyzer: A simple package for student marks and grade analysis."""

from .student import ScholarshipStudent, StudentRecord
from .utils import assign_grade, calculate_percentage

__all__ = [
    "calculate_percentage",
    "assign_grade",
    "StudentRecord",
    "ScholarshipStudent",
]

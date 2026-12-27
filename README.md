<<<<<<< HEAD
# Grade Analyzer

`grade_analyzer` is a small Python package for calculating percentages,
assigning letter grades, summarizing student marks, and checking scholarship
eligibility.

## Requirements

- Python 3.8 or newer
- `pytest` to run the test suite

## Installation

From the project directory, install the test dependency with:

```bash
python -m pip install -r requirement.txt
```

To install the package itself in editable mode:

```bash
python -m pip install -e .
```

## Usage

```python
from grade_analyzer import (
    ScholarshipStudent,
    StudentRecord,
    assign_grade,
    calculate_percentage,
)

print(calculate_percentage(45, 50))  # 90.0
print(assign_grade(90))  # A

student = StudentRecord("Ali", [80, 90, 85])
print(student.get_summary())
# {'name': 'Ali', 'percentage': 85.0, 'grade': 'A'}

scholar = ScholarshipStudent("Sara", [90, 92, 88])
print(scholar.is_eligible())  # True
```

## Input rules

- Student names must be non-empty strings.
- Student marks must be provided as a list or tuple of finite integers or
  floats. Booleans are not accepted as numeric inputs.
- Each subject mark must be between `0` and `100`, inclusive.
- An empty marks list is allowed; its percentage is `0.0` and its grade is
  `F`.
- `calculate_percentage` accepts finite numeric marks, requires
  `total_marks > 0`, and requires `0 <= obtained_marks <= total_marks`.
- `assign_grade` accepts a finite numeric percentage from `0` to `100`;
  booleans are not accepted.
- `ScholarshipStudent.min_percentage` must be a finite numeric value from
  `0` to `100`; booleans are not accepted.
- Invalid input types raise `TypeError`; values outside the allowed domain
  raise `ValueError`.

## Grade scale

| Percentage | Grade |
| --- | --- |
| 85–100 | A |
| 75–less than 85 | B |
| 65–less than 75 | C |
| 50–less than 65 | D |
| 0–less than 50 | F |

## Run tests

```bash
python -m pytest -q
```
=======
# Package_Assignment
A small and simple class assignment "Create and package and upload it to your github profile".
>>>>>>> a47c1a02bcbb78f68a2670d913b8a6847beb66ee

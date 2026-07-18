"""
validator.py

Validation functions for Employee Payroll Calculator.
"""


def validate_name(name: str) -> str:
    """
    Validate employee name.
    """
    name = name.strip()

    if not name:
        raise ValueError("Name cannot be empty.")

    if not name.replace(" ", "").isalpha():
        raise ValueError(
            "Name should contain only letters and spaces."
        )

    return name.title()


def validate_salary(value: str) -> float:
    """
    Validate salary input.
    """
    try:
        salary = float(value)

        if salary < 0:
            raise ValueError

        return salary

    except ValueError:
        raise ValueError(
            "Salary must be a positive number."
        )


def validate_percentage(value: str) -> float:
    """
    Validate tax percentage.
    """
    try:
        percentage = float(value)

        if percentage < 0 or percentage > 100:
            raise ValueError

        return percentage

    except ValueError:
        raise ValueError(
            "Tax percentage must be between 0 and 100."
        )


def validate_employee_id(value: str) -> int:
    """
    Validate employee ID.
    """
    if not value.isdigit():
        raise ValueError(
            "Employee ID must be a positive integer."
        )

    return int(value)
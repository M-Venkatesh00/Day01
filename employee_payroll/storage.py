"""
storage.py

Handles reading and writing employee data to employees.json.
"""

import json
import os
from typing import List, Dict

FILE_NAME = "employees.json"


def initialize_storage() -> None:
    """
    Create employees.json if it doesn't exist.
    """
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            json.dump([], file, indent=4)


def load_data() -> List[Dict]:
    """
    Load all employees from JSON.

    Returns:
        List of employee dictionaries.
    """
    initialize_storage()

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)

            if isinstance(data, list):
                return data

            return []

    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_data(employees: List[Dict]) -> None:
    """
    Save employee list to JSON.
    """
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(employees, file, indent=4)


def get_employee(employee_id: int) -> Dict | None:
    """
    Return employee by ID.
    """
    employees = load_data()

    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    return None


def add_employee(employee: Dict) -> None:
    """
    Add employee to storage.
    """
    employees = load_data()
    employees.append(employee)
    save_data(employees)


def update_employee(employee_id: int, updated_data: Dict) -> bool:
    """
    Update employee information.

    Returns:
        True if updated.
    """
    employees = load_data()

    for employee in employees:
        if employee["id"] == employee_id:
            employee.update(updated_data)
            save_data(employees)
            return True

    return False


def delete_employee(employee_id: int) -> bool:
    """
    Delete employee.

    Returns:
        True if deleted.
    """
    employees = load_data()

    updated = [
        emp
        for emp in employees
        if emp["id"] != employee_id
    ]

    if len(updated) == len(employees):
        return False

    save_data(updated)
    return True
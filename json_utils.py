"""
json_utils.py

Reusable JSON utility functions.

Features:
- Create JSON
- Read JSON
- Update JSON
- Delete Records
- Pretty Print
- Validate JSON Structure

Author: Your Name
"""

import json
import os
from typing import Any


def create_json(file_name: str, data: list[dict]) -> None:
    """
    Create a new JSON file.

    Args:
        file_name: Name of the JSON file.
        data: List of dictionaries to write.
    """
    with open(file_name, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print(f"{file_name} created successfully.")


def read_json(file_name: str) -> list[dict]:
    """
    Read data from a JSON file.

    Returns:
        List of dictionaries.
    """
    if not os.path.exists(file_name):
        print("File not found.")
        return []

    with open(file_name, "r", encoding="utf-8") as file:
        return json.load(file)


def update_record(
    file_name: str,
    employee_id: int,
    updated_data: dict
) -> bool:
    """
    Update an employee record.

    Returns:
        True if updated, otherwise False.
    """
    data = read_json(file_name)

    for employee in data:
        if employee["id"] == employee_id:
            employee.update(updated_data)

            with open(file_name, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)

            return True

    return False


def delete_record(file_name: str, employee_id: int) -> bool:
    """
    Delete an employee record.

    Returns:
        True if deleted.
    """
    data = read_json(file_name)

    new_data = [
        employee
        for employee in data
        if employee["id"] != employee_id
    ]

    if len(new_data) == len(data):
        return False

    with open(file_name, "w", encoding="utf-8") as file:
        json.dump(new_data, file, indent=4)

    return True


def pretty_print(file_name: str) -> None:
    """
    Display JSON in readable format.
    """
    data = read_json(file_name)

    print(json.dumps(data, indent=4))


def validate_json(file_name: str) -> bool:
    """
    Validate JSON structure.

    Returns:
        True if valid JSON.
    """
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            json.load(file)
        return True

    except json.JSONDecodeError:
        return False

    except FileNotFoundError:
        return False


def main() -> None:
    """
    Demonstration of JSON utilities.
    """

    file_name = "employees.json"

    employees = [
        {
            "id": 1,
            "name": "Alice",
            "salary": 50000
        },
        {
            "id": 2,
            "name": "Bob",
            "salary": 45000
        }
    ]

    print("Creating JSON...")
    create_json(file_name, employees)

    print("\nReading JSON...")
    print(read_json(file_name))

    print("\nUpdating Employee...")
    updated = update_record(
        file_name,
        1,
        {"salary": 55000}
    )

    print("Updated:", updated)

    print("\nPretty Print")
    pretty_print(file_name)

    print("\nDeleting Employee...")
    deleted = delete_record(file_name, 2)

    print("Deleted:", deleted)

    print("\nPretty Print After Delete")
    pretty_print(file_name)

    print("\nValidate JSON")
    print(validate_json(file_name))


if __name__ == "__main__":
    main()
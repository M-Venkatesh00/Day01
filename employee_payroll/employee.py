"""
employee.py

Employee management functions for Employee Payroll Calculator.
"""

from helper import (
    display_all,
    display_employee,
    generate_employee_id,
)
from storage import (
    add_employee,
    delete_employee,
    get_employee,
    load_data,
    update_employee,
)
from validator import (
    validate_employee_id,
    validate_name,
    validate_percentage,
    validate_salary,
)


def add_new_employee() -> None:
    """
    Add a new employee.
    """
    employees = load_data()

    try:
        employee = {
            "id": generate_employee_id(employees),
            "name": validate_name(input("Enter Employee Name: ")),
            "basic_salary": validate_salary(
                input("Enter Basic Salary: ")
            ),
            "hra": validate_salary(
                input("Enter HRA: ")
            ),
            "da": validate_salary(
                input("Enter DA: ")
            ),
            "bonus": validate_salary(
                input("Enter Bonus: ")
            ),
            "tax_percentage": validate_percentage(
                input("Enter Tax Percentage: ")
            ),
        }

        add_employee(employee)

        print("\nEmployee added successfully.")

    except ValueError as error:
        print(error)


def update_employee_salary() -> None:
    """
    Update salary details of an employee.
    """
    try:
        employee_id = validate_employee_id(
            input("Enter Employee ID: ")
        )

        employee = get_employee(employee_id)

        if employee is None:
            print("Employee not found.")
            return

        updated = {
            "basic_salary": validate_salary(
                input("New Basic Salary: ")
            ),
            "hra": validate_salary(
                input("New HRA: ")
            ),
            "da": validate_salary(
                input("New DA: ")
            ),
            "bonus": validate_salary(
                input("New Bonus: ")
            ),
            "tax_percentage": validate_percentage(
                input("New Tax Percentage: ")
            ),
        }

        update_employee(employee_id, updated)

        print("Salary updated successfully.")

    except ValueError as error:
        print(error)


def delete_existing_employee() -> None:
    """
    Delete employee.
    """
    try:
        employee_id = validate_employee_id(
            input("Enter Employee ID: ")
        )

        if delete_employee(employee_id):
            print("Employee deleted successfully.")
        else:
            print("Employee not found.")

    except ValueError as error:
        print(error)


def search_existing_employee() -> None:
    """
    Search employee.
    """
    try:
        employee_id = validate_employee_id(
            input("Enter Employee ID: ")
        )

        employee = get_employee(employee_id)

        if employee:
            display_employee(employee)
        else:
            print("Employee not found.")

    except ValueError as error:
        print(error)


def display_all_employees() -> None:
    """
    Display all employees.
    """
    employees = load_data()
    display_all(employees)
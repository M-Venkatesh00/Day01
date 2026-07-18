"""
helper.py

Helper functions for Employee Payroll Calculator.
"""

from typing import Dict, List


def print_header(title: str) -> None:
    """
    Print a formatted title.
    """
    print("\n" + "=" * 50)
    print(title.center(50))
    print("=" * 50)


def generate_employee_id(employees: List[Dict]) -> int:
    """
    Generate the next employee ID.
    """
    if not employees:
        return 1

    return max(emp["id"] for emp in employees) + 1


def format_currency(amount: float) -> str:
    """
    Format currency.
    """
    return f"₹{amount:,.2f}"


def display_employee(employee: Dict) -> None:
    """
    Display one employee.
    """
    print("-" * 50)
    print(f"Employee ID   : {employee['id']}")
    print(f"Name          : {employee['name']}")
    print(f"Basic Salary  : {format_currency(employee['basic_salary'])}")
    print(f"HRA           : {format_currency(employee['hra'])}")
    print(f"DA            : {format_currency(employee['da'])}")
    print(f"Bonus         : {format_currency(employee['bonus'])}")
    print(f"Tax %         : {employee['tax_percentage']}%")
    print("-" * 50)


def display_all(employees: List[Dict]) -> None:
    """
    Display all employees.
    """
    if not employees:
        print("\nNo employees found.")
        return

    for employee in employees:
        display_employee(employee)


def calculate_gross(employee: Dict) -> float:
    """
    Calculate gross salary.
    """
    return (
        employee["basic_salary"]
        + employee["hra"]
        + employee["da"]
        + employee["bonus"]
    )


def calculate_tax(employee: Dict) -> float:
    """
    Calculate tax.
    """
    gross = calculate_gross(employee)
    return gross * employee["tax_percentage"] / 100


def calculate_net(employee: Dict) -> float:
    """
    Calculate net salary.
    """
    return calculate_gross(employee) - calculate_tax(employee)


def payroll_summary(employee: Dict) -> None:
    """
    Display payroll summary.
    """
    gross = calculate_gross(employee)
    tax = calculate_tax(employee)
    net = calculate_net(employee)

    print("\nPayroll Summary")
    print("-" * 40)
    print(f"Employee : {employee['name']}")
    print(f"Gross Salary : {format_currency(gross)}")
    print(f"Tax          : {format_currency(tax)}")
    print(f"Net Salary   : {format_currency(net)}")
    print("-" * 40)


def display_menu() -> None:
    """
    Display application menu.
    """
    print_header("Employee Payroll Calculator")

    print("1. Add Employee")
    print("2. Update Employee Salary")
    print("3. Delete Employee")
    print("4. Search Employee")
    print("5. Display All Employees")
    print("6. Payroll Summary")
    print("7. Exit")
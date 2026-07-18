"""
payroll.py

Payroll calculation functions.
"""

from storage import get_employee
from helper import format_currency


def calculate_gross_salary(employee: dict) -> float:
    """
    Calculate gross salary.

    Gross = Basic + HRA + DA + Bonus
    """
    return (
        employee["basic_salary"]
        + employee["hra"]
        + employee["da"]
        + employee["bonus"]
    )


def calculate_tax(employee: dict) -> float:
    """
    Calculate tax amount.
    """
    gross = calculate_gross_salary(employee)
    return gross * employee["tax_percentage"] / 100


def calculate_net_salary(employee: dict) -> float:
    """
    Calculate net salary.
    """
    gross = calculate_gross_salary(employee)
    tax = calculate_tax(employee)
    return gross - tax


def display_payroll_summary(employee_id: int) -> None:
    """
    Display payroll summary for one employee.
    """
    employee = get_employee(employee_id)

    if employee is None:
        print("Employee not found.")
        return

    gross = calculate_gross_salary(employee)
    tax = calculate_tax(employee)
    net = calculate_net_salary(employee)

    print("\n" + "=" * 50)
    print("PAYROLL SUMMARY".center(50))
    print("=" * 50)

    print(f"Employee ID   : {employee['id']}")
    print(f"Employee Name : {employee['name']}")
    print(f"Basic Salary  : {format_currency(employee['basic_salary'])}")
    print(f"HRA           : {format_currency(employee['hra'])}")
    print(f"DA            : {format_currency(employee['da'])}")
    print(f"Bonus         : {format_currency(employee['bonus'])}")

    print("-" * 50)

    print(f"Gross Salary  : {format_currency(gross)}")
    print(f"Tax           : {format_currency(tax)}")
    print(f"Net Salary    : {format_currency(net)}")

    print("=" * 50)
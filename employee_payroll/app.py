"""
app.py

Main application for the Employee Payroll Calculator.
"""

from employee import (
    add_new_employee,
    update_employee_salary,
    delete_existing_employee,
    search_existing_employee,
    display_all_employees,
)
from payroll import display_payroll_summary
from validator import validate_employee_id
from helper import display_menu


def main() -> None:
    """
    Main menu for the Employee Payroll Calculator.
    """
    while True:
        display_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_new_employee()

        elif choice == "2":
            update_employee_salary()

        elif choice == "3":
            delete_existing_employee()

        elif choice == "4":
            search_existing_employee()

        elif choice == "5":
            display_all_employees()

        elif choice == "6":
            try:
                employee_id = validate_employee_id(
                    input("Enter Employee ID: ")
                )
                display_payroll_summary(employee_id)

            except ValueError as error:
                print(error)

        elif choice == "7":
            print("\nThank you for using Employee Payroll Calculator.")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()
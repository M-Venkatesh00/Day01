"""
exception_demo.py

Demonstrates Python exception handling including:
- ZeroDivisionError
- ValueError
- FileNotFoundError
- KeyError
- IndexError
- Custom Exception
- try
- except
- else
- finally
- raise

Author: Your Name
"""

from typing import Dict, List


class InvalidAgeError(Exception):
    """Custom exception raised when age is invalid."""


def divide_numbers(a: float, b: float) -> None:
    """
    Demonstrates ZeroDivisionError handling.
    """
    try:
        result = a / b
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    else:
        print(f"Result: {result}")
    finally:
        print("Division operation completed.\n")


def convert_to_integer(value: str) -> None:
    """
    Demonstrates ValueError handling.
    """
    try:
        number = int(value)
        print(f"Integer value: {number}")
    except ValueError:
        print("Error: Invalid integer input.")
    finally:
        print("Conversion completed.\n")


def read_file(file_name: str) -> None:
    """
    Demonstrates FileNotFoundError handling.
    """
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            print(file.read())
    except FileNotFoundError:
        print(f"Error: '{file_name}' not found.")
    finally:
        print("File operation completed.\n")


def access_dictionary(data: Dict[str, str], key: str) -> None:
    """
    Demonstrates KeyError handling.
    """
    try:
        print(data[key])
    except KeyError:
        print(f"Error: Key '{key}' does not exist.")
    finally:
        print("Dictionary operation completed.\n")


def access_list(items: List[int], index: int) -> None:
    """
    Demonstrates IndexError handling.
    """
    try:
        print(items[index])
    except IndexError:
        print("Error: List index out of range.")
    finally:
        print("List operation completed.\n")


def validate_age(age: int) -> None:
    """
    Demonstrates custom exception using raise.
    """
    try:
        if age < 18:
            raise InvalidAgeError("Age must be at least 18.")
        print("Age is valid.")
    except InvalidAgeError as error:
        print(f"Custom Exception: {error}")
    finally:
        print("Age validation completed.\n")


def main() -> None:
    """
    Run all exception handling examples.
    """
    print("===== Exception Handling Demo =====\n")

    print("1. ZeroDivisionError")
    divide_numbers(10, 2)
    divide_numbers(10, 0)

    print("2. ValueError")
    convert_to_integer("100")
    convert_to_integer("abc")

    print("3. FileNotFoundError")
    read_file("sample.txt")

    print("4. KeyError")
    employee = {
        "name": "Alice",
        "department": "IT"
    }
    access_dictionary(employee, "name")
    access_dictionary(employee, "salary")

    print("5. IndexError")
    numbers = [10, 20, 30]
    access_list(numbers, 1)
    access_list(numbers, 10)

    print("6. Custom Exception")
    validate_age(25)
    validate_age(15)


if __name__ == "__main__":
    main()
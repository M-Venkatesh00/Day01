"""
advanced_functions.py

Demonstrates advanced Python function concepts including:
- Positional Arguments
- Keyword Arguments
- Default Arguments
- Variable Arguments (*args)
- Keyword Variable Arguments (**kwargs)
- Lambda Functions
- LEGB Rule
- Nested Functions
- Closures
- Higher-Order Functions

Author: Your Name
"""

from typing import Any, Callable


# ---------------------------------------------------------
# 1. Positional Arguments
# ---------------------------------------------------------
def add_numbers(a: int, b: int) -> int:
    """
    Return the sum of two numbers.
    """
    return a + b


# ---------------------------------------------------------
# 2. Keyword Arguments
# ---------------------------------------------------------
def introduce(name: str, age: int) -> str:
    """
    Return an introduction string.
    """
    return f"My name is {name} and I am {age} years old."


# ---------------------------------------------------------
# 3. Default Arguments
# ---------------------------------------------------------
def calculate_interest(
    principal: float,
    rate: float = 5.0,
    years: int = 1
) -> float:
    """
    Calculate simple interest.
    """
    return (principal * rate * years) / 100


# ---------------------------------------------------------
# 4. Variable Arguments (*args)
# ---------------------------------------------------------
def find_sum(*numbers: int) -> int:
    """
    Return the sum of any number of integers.
    """
    return sum(numbers)


# ---------------------------------------------------------
# 5. Keyword Variable Arguments (**kwargs)
# ---------------------------------------------------------
def display_details(**details: Any) -> None:
    """
    Print all keyword arguments.
    """
    for key, value in details.items():
        print(f"{key}: {value}")


# ---------------------------------------------------------
# 6. Lambda Function
# ---------------------------------------------------------
square = lambda x: x ** 2


# ---------------------------------------------------------
# 7. Higher-Order Function
# ---------------------------------------------------------
def apply_function(
    func: Callable[[int], int],
    value: int
) -> int:
    """
    Apply a function to a value.
    """
    return func(value)


# ---------------------------------------------------------
# 8. Nested Function
# ---------------------------------------------------------
def greet(name: str) -> str:
    """
    Demonstrates nested functions.
    """

    def format_name() -> str:
        return name.title()

    return f"Hello, {format_name()}!"


# ---------------------------------------------------------
# 9. Closure
# ---------------------------------------------------------
def multiplier(factor: int) -> Callable[[int], int]:
    """
    Return a closure that multiplies a number.
    """

    def multiply(number: int) -> int:
        return number * factor

    return multiply


# ---------------------------------------------------------
# 10. LEGB Rule Demonstration
# ---------------------------------------------------------
global_variable = "Global Variable"


def legb_demo() -> None:
    """
    Demonstrate LEGB rule.
    """
    enclosing_variable = "Enclosing Variable"

    def inner():
        local_variable = "Local Variable"

        print(local_variable)
        print(enclosing_variable)
        print(global_variable)

    inner()


# ---------------------------------------------------------
# 11. Recursive Function
# ---------------------------------------------------------
def factorial(number: int) -> int:
    """
    Calculate factorial recursively.
    """
    if number <= 1:
        return 1
    return number * factorial(number - 1)


# ---------------------------------------------------------
# 12. Function Returning Multiple Values
# ---------------------------------------------------------
def calculate_statistics(numbers: list[float]) -> tuple:
    """
    Return minimum, maximum and average.
    """
    minimum = min(numbers)
    maximum = max(numbers)
    average = sum(numbers) / len(numbers)

    return minimum, maximum, average


# ---------------------------------------------------------
# 13. Anonymous Function with map()
# ---------------------------------------------------------
def square_numbers(numbers: list[int]) -> list[int]:
    """
    Return squares using map() and lambda.
    """
    return list(map(lambda x: x ** 2, numbers))


# ---------------------------------------------------------
# 14. Filter Example
# ---------------------------------------------------------
def filter_even(numbers: list[int]) -> list[int]:
    """
    Return only even numbers.
    """
    return list(filter(lambda x: x % 2 == 0, numbers))


# ---------------------------------------------------------
# 15. Reduce Example
# ---------------------------------------------------------
from functools import reduce


def multiply_numbers(numbers: list[int]) -> int:
    """
    Multiply all numbers in a list.
    """
    return reduce(lambda x, y: x * y, numbers)


# ---------------------------------------------------------
# 16. Function with Optional Parameter
# ---------------------------------------------------------
def create_email(
    username: str,
    domain: str = "gmail.com"
) -> str:
    """
    Create an email address.
    """
    return f"{username}@{domain}"


# ---------------------------------------------------------
# 17. Function Returning Another Function
# ---------------------------------------------------------
def power(exponent: int) -> Callable[[int], int]:
    """
    Return a function that raises numbers to a given power.
    """

    def calculate(base: int) -> int:
        return base ** exponent

    return calculate


# ---------------------------------------------------------
# Main Function
# ---------------------------------------------------------
def main() -> None:
    """
    Demonstrate all functions.
    """

    print("1.", add_numbers(10, 20))

    print("2.", introduce(age=22, name="Alice"))

    print("3.", calculate_interest(10000))

    print("4.", find_sum(1, 2, 3, 4, 5))

    print("5.")
    display_details(name="Bob", city="Hyderabad", role="Developer")

    print("6.", square(5))

    print("7.", apply_function(square, 6))

    print("8.", greet("john"))

    double = multiplier(2)
    print("9.", double(10))

    print("10.")
    legb_demo()

    print("11.", factorial(5))

    minimum, maximum, average = calculate_statistics([10, 20, 30, 40])

    print("12.")
    print("Minimum:", minimum)
    print("Maximum:", maximum)
    print("Average:", average)

    print("13.", square_numbers([1, 2, 3, 4, 5]))

    print("14.", filter_even([1, 2, 3, 4, 5, 6, 7, 8]))

    print("15.", multiply_numbers([1, 2, 3, 4]))

    print("16.", create_email("alice"))

    cube = power(3)
    print("17.", cube(4))


if __name__ == "__main__":
    main()
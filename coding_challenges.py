"""
coding_challenges.py

Solutions to 10 coding challenges.

Easy:
1. Reverse String
2. Palindrome Check
3. Fibonacci Series
4. Prime Number Check
5. Count Vowels

Medium:
6. Two Sum
7. Character Frequency
8. Remove Duplicates
9. Merge Dictionaries
10. Find Second Largest Number

Author: Your Name
"""

from typing import Dict, List


# -----------------------------------------------------------
# Easy Problems
# -----------------------------------------------------------

def reverse_string(text: str) -> str:
    """
    Reverse a string.
    """
    return text[::-1]


def is_palindrome(text: str) ->bool:
    """
    Check whether a string is a palindrome.
    """
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def fibonacci(n: int) -> List[int]:
    """
    Return Fibonacci series up to n terms.
    """
    if n <= 0:
        return []

    if n == 1:
        return [0]

    series = [0, 1]

    while len(series) < n:
        series.append(series[-1] + series[-2])

    return series


def is_prime(number: int) -> bool:
    """
    Check whether a number is prime.
    """
    if number < 2:
        return False

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False

    return True


def count_vowels(text: str) -> int:
    """
    Count vowels in a string.
    """
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)


# -----------------------------------------------------------
# Medium Problems
# -----------------------------------------------------------

def two_sum(numbers: List[int], target: int) -> List[int]:
    """
    Return indices of two numbers whose sum equals target.
    """
    lookup = {}

    for index, value in enumerate(numbers):
        difference = target - value

        if difference in lookup:
            return [lookup[difference], index]

        lookup[value] = index

    return []


def character_frequency(text: str) -> Dict[str, int]:
    """
    Count frequency of each character.
    """
    frequency = {}

    for char in text:
        frequency[char] = frequency.get(char, 0) + 1

    return frequency


def remove_duplicates(numbers: List[int]) -> List[int]:
    """
    Remove duplicates while preserving order.
    """
    unique = []

    for number in numbers:
        if number not in unique:
            unique.append(number)

    return unique


def merge_dictionaries(dict1: Dict, dict2: Dict) -> Dict:
    """
    Merge two dictionaries.
    """
    return dict1 | dict2


def second_largest(numbers: List[int]) -> int:
    """
    Return the second largest number.
    """
    unique_numbers = list(set(numbers))

    if len(unique_numbers) < 2:
        raise ValueError("List must contain at least two unique values.")

    unique_numbers.sort()

    return unique_numbers[-2]


# -----------------------------------------------------------
# Main Function
# -----------------------------------------------------------

def main() -> None:
    """
    Demonstrate all coding challenge solutions.
    """

    print("===== Coding Challenges =====\n")

    print("1. Reverse String")
    print(reverse_string("Python"))

    print("\n2. Palindrome")
    print(is_palindrome("Madam"))

    print("\n3. Fibonacci")
    print(fibonacci(10))

    print("\n4. Prime Number")
    print(is_prime(29))

    print("\n5. Count Vowels")
    print(count_vowels("Artificial Intelligence"))

    print("\n6. Two Sum")
    print(two_sum([2, 7, 11, 15], 9))

    print("\n7. Character Frequency")
    print(character_frequency("programming"))

    print("\n8. Remove Duplicates")
    print(remove_duplicates([1, 2, 2, 3, 4, 4, 5]))

    print("\n9. Merge Dictionaries")
    print(
        merge_dictionaries(
            {"name": "Alice"},
            {"salary": 50000}
        )
    )

    print("\n10. Second Largest")
    print(second_largest([12, 45, 78, 32, 78, 60]))


if __name__ == "__main__":
    main()
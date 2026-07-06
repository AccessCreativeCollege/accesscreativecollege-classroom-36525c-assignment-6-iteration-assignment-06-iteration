import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from task import count_up_to, sum_of_numbers, count_down, fizzbuzz_list, count_even_numbers, repeat_string


def test_file_imports_without_errors():
    """task.py must import without crashing."""
    try:
        import task
    except Exception as e:
        pytest.fail(
            f"task.py failed to import with error: {e}\n"
            "Fix any syntax errors before running other tests."
        )


def test_count_up_to_basic():
    """count_up_to() must return a list from 1 to n inclusive."""
    assert count_up_to(5) == [1, 2, 3, 4, 5], (
        "count_up_to(5) should return [1, 2, 3, 4, 5].\n"
        "Use range(1, n+1) to include n in the range."
    )
    assert count_up_to(1) == [1], (
        "count_up_to(1) should return [1]."
    )


def test_count_up_to_returns_list():
    """count_up_to() must return a list."""
    result = count_up_to(3)
    assert isinstance(result, list), (
        f"count_up_to() should return a list but got {type(result).__name__}.\n"
        "Create an empty list, append each number in the loop, then return it."
    )


def test_count_up_to_larger():
    """count_up_to() must work for larger values."""
    assert count_up_to(10) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], (
        "count_up_to(10) should return [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]."
    )


def test_sum_of_numbers_basic():
    """sum_of_numbers() must return the sum from 1 to n."""
    assert sum_of_numbers(5) == 15, (
        "sum_of_numbers(5) should return 15 (1+2+3+4+5).\n"
        "Start with a total of 0 and add each number in the loop."
    )
    assert sum_of_numbers(1) == 1, (
        "sum_of_numbers(1) should return 1."
    )


def test_sum_of_numbers_larger():
    """sum_of_numbers() must work for larger values."""
    assert sum_of_numbers(10) == 55, (
        "sum_of_numbers(10) should return 55."
    )
    assert sum_of_numbers(100) == 5050, (
        "sum_of_numbers(100) should return 5050."
    )


def test_count_down_basic():
    """count_down() must return a list counting down from n to 1."""
    assert count_down(5) == [5, 4, 3, 2, 1], (
        "count_down(5) should return [5, 4, 3, 2, 1].\n"
        "Use range(n, 0, -1) to count down."
    )
    assert count_down(1) == [1], (
        "count_down(1) should return [1]."
    )


def test_count_down_returns_list():
    """count_down() must return a list."""
    result = count_down(3)
    assert isinstance(result, list), (
        f"count_down() should return a list but got {type(result).__name__}."
    )


def test_fizzbuzz_list_basic():
    """fizzbuzz_list() must return correct FizzBuzz values."""
    assert fizzbuzz_list(5) == ["1", "2", "Fizz", "4", "Buzz"], (
        "fizzbuzz_list(5) should return [\"1\", \"2\", \"Fizz\", \"4\", \"Buzz\"]."
    )


def test_fizzbuzz_list_fizzbuzz():
    """fizzbuzz_list() must correctly identify FizzBuzz at 15."""
    result = fizzbuzz_list(15)
    assert result[14] == "FizzBuzz", (
        f"fizzbuzz_list(15)[14] should be 'FizzBuzz' but got '{result[14]}'.\n"
        "Check divisibility by both 3 and 5 before checking them individually."
    )


def test_fizzbuzz_list_returns_list():
    """fizzbuzz_list() must return a list."""
    result = fizzbuzz_list(5)
    assert isinstance(result, list), (
        f"fizzbuzz_list() should return a list but got {type(result).__name__}."
    )
    assert len(result) == 5, (
        f"fizzbuzz_list(5) should return a list of 5 items but got {len(result)}."
    )


def test_count_even_numbers_basic():
    """count_even_numbers() must count even numbers in a list."""
    assert count_even_numbers([1, 2, 3, 4, 5]) == 2, (
        "count_even_numbers([1, 2, 3, 4, 5]) should return 2 (2 and 4 are even).\n"
        "Use % 2 == 0 to check if a number is even."
    )
    assert count_even_numbers([2, 4, 6]) == 3, (
        "count_even_numbers([2, 4, 6]) should return 3."
    )
    assert count_even_numbers([1, 3, 5]) == 0, (
        "count_even_numbers([1, 3, 5]) should return 0 (no even numbers)."
    )
    assert count_even_numbers([]) == 0, (
        "count_even_numbers([]) should return 0 for an empty list."
    )


def test_repeat_string_basic():
    """repeat_string() must repeat text n times using a loop."""
    assert repeat_string("ha", 3) == "hahaha", (
        "repeat_string('ha', 3) should return 'hahaha'.\n"
        "Start with an empty string and add the text in each iteration."
    )
    assert repeat_string("abc", 1) == "abc", (
        "repeat_string('abc', 1) should return 'abc'."
    )
    assert repeat_string("x", 5) == "xxxxx", (
        "repeat_string('x', 5) should return 'xxxxx'."
    )


def test_repeat_string_zero():
    """repeat_string() with 0 repetitions should return an empty string."""
    assert repeat_string("ha", 0) == "", (
        "repeat_string('ha', 0) should return '' (empty string)."
    )

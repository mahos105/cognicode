"""
Auto-generated test cases for function: fibonacci
Generated using: Groq LLM (openai/gpt-oss-20b)
Generated on: 2025-10-18 10:18:25
Source file: math_utils.py
Function signature: def fibonacci(n: int) -> int
"""

import pytest
import sys
import os
from typing import Any, Dict, List
from unittest.mock import Mock, patch, MagicMock

# Add the directory containing the source file to Python path
sys.path.insert(0, r"C:\Users\rickh\OneDrive\Desktop\Cogni\examples")

# Import the function to be tested
from math_utils import fibonacci

import pytest

# --------------------------------------------------------------------------- #
# Normal cases – typical values that are expected to work correctly
# --------------------------------------------------------------------------- #
@pytest.mark.parametrize(
    "n, expected",
    [
        (5, 5),      # 0,1,1,2,3,5
        (10, 55),    # 0,1,1,2,3,5,8,13,21,34,55
        (15, 610),   # 0,1,1,2,3,5,8,13,21,34,55,89,144,233,377,610
        (20, 6765),  # 0,1,1,2,3,5,8,13,21,34,55,89,144,233,377,610,987,1597,2584,4181,6765
    ],
)
def test_fibonacci_normal_cases(n: int, expected: int):
    """Test that fibonacci returns the correct value for typical inputs."""
    result = fibonacci(n)
    assert result == expected, f"fibonacci({n}) should be {expected}, got {result}"


# --------------------------------------------------------------------------- #
# Edge cases – boundary conditions and values that exercise the base cases
# --------------------------------------------------------------------------- #
@pytest.mark.parametrize(
    "n, expected",
    [
        (0, 0),      # base case
        (1, 1),      # base case
        (2, 1),      # first recurrence
        (3, 2),      # second recurrence
        (4, 3),      # third recurrence
        (5, 5),      # repeated from normal tests
        (10, 55),    # repeated from normal tests
        (20, 6765),  # repeated from normal tests
        (25, 75025), # larger value to test recursion depth
        (30, 832040),# even larger value to test recursion depth
    ],
)
def test_fibonacci_edge_cases(n: int, expected: int):
    """Test fibonacci for boundary values and larger inputs that still fit in recursion limits."""
    result = fibonacci(n)
    assert result == expected, f"fibonacci({n}) should be {expected}, got {result}"


# --------------------------------------------------------------------------- #
# Error cases – inputs that should raise a ValueError
# --------------------------------------------------------------------------- #
@pytest.mark.parametrize(
    "n",
    [
        -1,
        -5,
        -10,
    ],
)
def test_fibonacci_error_cases(n: int):
    """Test that fibonacci raises ValueError for negative inputs."""
    with pytest.raises(ValueError, match="negative"):
        fibonacci(n)
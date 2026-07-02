"""Mathematical utility functions."""

import math
from typing import List, Optional, Tuple


def factorial(n: int) -> int:
    """Compute the factorial of a non-negative integer."""
    if not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def fibonacci(n: int) -> List[int]:
    """Return the first n Fibonacci numbers."""
    if not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n <= 0:
        return []
    if n == 1:
        return [0]
    sequence = [0, 1]
    for _ in range(2, n):
        sequence.append(sequence[-1] + sequence[-2])
    return sequence


def is_prime(n: int) -> bool:
    """Check if a number is prime."""
    if not isinstance(n, int):
        raise TypeError("n must be an integer")
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


def gcd(a: int, b: int) -> int:
    """Compute the greatest common divisor of two integers."""
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Both arguments must be integers")
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    """Compute the least common multiple of two integers."""
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Both arguments must be integers")
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


def _validate_numeric_list(numbers: List, func_name: str) -> None:
    """Validate that all elements in a list are numeric."""
    for i, x in enumerate(numbers):
        if not isinstance(x, (int, float)):
            raise TypeError(
                f"All elements must be numeric for {func_name}, "
                f"got {type(x).__name__} at index {i}"
            )


def mean(numbers: List[float]) -> float:
    """Compute the arithmetic mean of a list of numbers."""
    if not numbers:
        raise ValueError("Cannot compute mean of empty list")
    _validate_numeric_list(numbers, "mean")
    return sum(numbers) / len(numbers)


def median(numbers: List[float]) -> float:
    """Compute the median of a list of numbers."""
    if not numbers:
        raise ValueError("Cannot compute median of empty list")
    _validate_numeric_list(numbers, "median")
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    return sorted_nums[mid]


def standard_deviation(numbers: List[float]) -> float:
    """Compute the population standard deviation of a list of numbers."""
    if not numbers:
        raise ValueError("Cannot compute standard deviation of empty list")
    _validate_numeric_list(numbers, "standard_deviation")
    avg = mean(numbers)
    variance = sum((x - avg) ** 2 for x in numbers) / len(numbers)
    return math.sqrt(variance)


def clamp(value: float, min_val: float, max_val: float) -> float:
    """Clamp a value between min_val and max_val."""
    if min_val > max_val:
        raise ValueError("min_val must be <= max_val")
    return max(min_val, min(max_val, value))


def linear_interpolate(start: float, end: float, t: float) -> float:
    """Linearly interpolate between start and end by factor t."""
    return start + (end - start) * t


def quadratic_roots(a: float, b: float, c: float) -> Optional[Tuple[float, float]]:
    """Find roots of quadratic equation ax^2 + bx + c = 0."""
    if a == 0:
        raise ValueError("Coefficient 'a' must not be zero for a quadratic equation")
    discriminant = b**2 - 4 * a * c
    if discriminant < 0:
        return None
    sqrt_disc = math.sqrt(discriminant)
    root1 = (-b + sqrt_disc) / (2 * a)
    root2 = (-b - sqrt_disc) / (2 * a)
    return (root1, root2)

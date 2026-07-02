"""Comprehensive tests for math_utils module."""

import pytest

from src.math_utils import (
    clamp,
    factorial,
    fibonacci,
    gcd,
    is_prime,
    lcm,
    linear_interpolate,
    mean,
    median,
    quadratic_roots,
    standard_deviation,
)


class TestFactorial:
    def test_zero(self):
        assert factorial(0) == 1

    def test_positive(self):
        assert factorial(1) == 1
        assert factorial(5) == 120
        assert factorial(10) == 3628800

    def test_negative_raises(self):
        with pytest.raises(ValueError, match="non-negative"):
            factorial(-1)

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="must be an integer"):
            factorial(3.5)


class TestFibonacci:
    def test_zero(self):
        assert fibonacci(0) == []

    def test_one(self):
        assert fibonacci(1) == [0]

    def test_basic(self):
        assert fibonacci(5) == [0, 1, 1, 2, 3]
        assert fibonacci(8) == [0, 1, 1, 2, 3, 5, 8, 13]

    def test_negative(self):
        assert fibonacci(-1) == []

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="must be an integer"):
            fibonacci(3.5)


class TestIsPrime:
    def test_primes(self):
        assert is_prime(2) is True
        assert is_prime(3) is True
        assert is_prime(7) is True
        assert is_prime(11) is True
        assert is_prime(97) is True

    def test_non_primes(self):
        assert is_prime(0) is False
        assert is_prime(1) is False
        assert is_prime(4) is False
        assert is_prime(9) is False
        assert is_prime(100) is False

    def test_negative(self):
        assert is_prime(-5) is False

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="must be an integer"):
            is_prime(3.5)


class TestGcd:
    def test_basic(self):
        assert gcd(12, 8) == 4
        assert gcd(54, 24) == 6

    def test_coprime(self):
        assert gcd(7, 13) == 1

    def test_one_zero(self):
        assert gcd(5, 0) == 5
        assert gcd(0, 5) == 5

    def test_both_zero(self):
        assert gcd(0, 0) == 0

    def test_negative_values(self):
        assert gcd(-12, 8) == 4
        assert gcd(12, -8) == 4

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="must be integers"):
            gcd(3.5, 2)


class TestLcm:
    def test_basic(self):
        assert lcm(4, 6) == 12
        assert lcm(3, 5) == 15

    def test_one_zero(self):
        assert lcm(0, 5) == 0
        assert lcm(5, 0) == 0

    def test_same_number(self):
        assert lcm(7, 7) == 7

    def test_non_integer_raises(self):
        with pytest.raises(TypeError, match="must be integers"):
            lcm(3.5, 2)
        with pytest.raises(TypeError, match="must be integers"):
            lcm(2, 3.5)


class TestMean:
    def test_basic(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_single_element(self):
        assert mean([5]) == 5.0

    def test_floats(self):
        assert abs(mean([1.5, 2.5, 3.5]) - 2.5) < 1e-9

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty list"):
            mean([])

    def test_non_numeric_raises(self):
        with pytest.raises(TypeError, match="All elements must be numeric"):
            mean([1, 2, "three"])


class TestMedian:
    def test_odd_count(self):
        assert median([1, 3, 5]) == 3

    def test_even_count(self):
        assert median([1, 2, 3, 4]) == 2.5

    def test_single_element(self):
        assert median([7]) == 7

    def test_unsorted(self):
        assert median([3, 1, 2]) == 2

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty list"):
            median([])

    def test_non_numeric_raises(self):
        with pytest.raises(TypeError, match="All elements must be numeric"):
            median([1, "two", 3])


class TestStandardDeviation:
    def test_basic(self):
        result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        assert abs(result - 2.0) < 0.01

    def test_all_same(self):
        assert standard_deviation([5, 5, 5, 5]) == 0.0

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="empty list"):
            standard_deviation([])

    def test_non_numeric_raises(self):
        with pytest.raises(TypeError, match="All elements must be numeric"):
            standard_deviation([1, 2, None])


class TestClamp:
    def test_within_range(self):
        assert clamp(5, 0, 10) == 5

    def test_below_min(self):
        assert clamp(-5, 0, 10) == 0

    def test_above_max(self):
        assert clamp(15, 0, 10) == 10

    def test_at_boundary(self):
        assert clamp(0, 0, 10) == 0
        assert clamp(10, 0, 10) == 10

    def test_invalid_range(self):
        with pytest.raises(ValueError, match="min_val must be <= max_val"):
            clamp(5, 10, 0)


class TestLinearInterpolate:
    def test_at_zero(self):
        assert linear_interpolate(0, 10, 0) == 0

    def test_at_one(self):
        assert linear_interpolate(0, 10, 1) == 10

    def test_midpoint(self):
        assert linear_interpolate(0, 10, 0.5) == 5

    def test_negative_range(self):
        assert linear_interpolate(-10, 10, 0.5) == 0


class TestQuadraticRoots:
    def test_two_real_roots(self):
        roots = quadratic_roots(1, -5, 6)
        assert roots is not None
        assert abs(roots[0] - 3.0) < 1e-9
        assert abs(roots[1] - 2.0) < 1e-9

    def test_one_repeated_root(self):
        roots = quadratic_roots(1, -2, 1)
        assert roots is not None
        assert abs(roots[0] - 1.0) < 1e-9
        assert abs(roots[1] - 1.0) < 1e-9

    def test_no_real_roots(self):
        roots = quadratic_roots(1, 0, 1)
        assert roots is None

    def test_a_is_zero_raises(self):
        with pytest.raises(ValueError, match="must not be zero"):
            quadratic_roots(0, 2, 1)

"""Find prime numbers using an optimized trial-division algorithm.

This module provides helpers for checking whether a single integer is prime
and for collecting prime numbers within an inclusive range.

Example:
    Run the module directly to print primes from 1 through 100::

        python main.py

    Import and use the functions from another module::

        from main import find_primes, is_prime

        print(is_prime(29))       # True
        print(find_primes(20))    # [2, 3, 5, 7, 11, 13, 17, 19]
"""

from math import isqrt


def is_prime(number: int) -> bool:
    """Check whether an integer is a prime number.

    A prime number is an integer greater than 1 that has no positive divisors
    other than 1 and itself. This implementation first handles small values,
    removes even numbers, and tests only odd divisors up to the integer square
    root of ``number``.

    Args:
        number: The integer to test for primality.

    Returns:
        ``True`` if ``number`` is prime; ``False`` if it is less than 2 or
        composite.

    Raises:
        TypeError: If ``number`` is not an integer or is not compatible with
            integer arithmetic and comparison operations.

    Examples:
        >>> is_prime(2)
        True
        >>> is_prime(29)
        True
        >>> is_prime(30)
        False
        >>> is_prime(1)
        False
    """
    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False

    for divisor in range(3, isqrt(number) + 1, 2):
        if number % divisor == 0:
            return False

    return True


def get_primes(limit: int) -> list[int]:
    """Find all prime numbers in the inclusive range from 1 to ``limit``.

    Args:
        limit: The highest integer to include in the search. Negative limits,
            zero, and 1 produce an empty list.

    Returns:
        A list containing every prime number between 1 and ``limit``, in
        ascending numerical order.

    Examples:
        >>> get_primes(10)
        [2, 3, 5, 7]
        >>> get_primes(20)
        [2, 3, 5, 7, 11, 13, 17, 19]
    """
    return [number for number in range(1, limit + 1) if is_prime(number)]


def find_primes(limit: int) -> list[int]:
    """Return primes through ``limit``.

    This compatibility wrapper delegates to :func:`get_primes`.

    Args:
        limit: The highest integer to include in the search.

    Returns:
        A list of prime numbers from 1 through ``limit``.
    """
    return get_primes(limit)


if __name__ == "__main__":
    print(get_primes(100))
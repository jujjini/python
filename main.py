"""Functions for finding prime numbers."""

from math import isqrt


def is_prime(number: int) -> bool:
    """Return whether number is prime."""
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
    """Return primes from 1 through limit."""
    return [number for number in range(1, limit + 1) if is_prime(number)]


def find_primes(limit: int) -> list[int]:
    """Compatibility alias for get_primes."""
    return get_primes(limit)


if __name__ == "__main__":
    print(get_primes(100))
import unittest
from main import is_prime, get_primes


class TestPrimeFunctions(unittest.TestCase):

    def test_prime(self):
        self.assertTrue(is_prime(7))

    def test_not_prime(self):
        self.assertFalse(is_prime(10))

    def test_zero(self):
        self.assertFalse(is_prime(0))

    def test_negative(self):
        self.assertFalse(is_prime(-5))

    def test_get_primes(self):
        self.assertEqual(
            get_primes(10),
            [2, 3, 5, 7]
        )

    def test_empty_result(self):
        self.assertEqual(get_primes(1), [])


if __name__ == "__main__":
    unittest.main()
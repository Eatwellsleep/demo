"""工具模块测试 / Tests for utils module (标准库 unittest / stdlib only)."""

import unittest

from src.utils import (
    average,
    celsius_to_fahrenheit,
    is_even,
    slugify,
)


class TestUtils(unittest.TestCase):
    def test_is_even(self):
        self.assertTrue(is_even(4))
        self.assertFalse(is_even(3))

    def test_average(self):
        self.assertEqual(average([2, 4, 6]), 4.0)

    def test_average_empty(self):
        with self.assertRaises(ValueError):
            average([])

    def test_celsius_to_fahrenheit(self):
        self.assertEqual(celsius_to_fahrenheit(0), 32.0)
        self.assertEqual(celsius_to_fahrenheit(100), 212.0)

    def test_slugify(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")
        self.assertEqual(slugify("  Git  Demo  "), "git-demo")


if __name__ == "__main__":
    unittest.main()

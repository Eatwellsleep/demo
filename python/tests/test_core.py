"""核心模块测试 / Tests for core module (标准库 unittest / stdlib only)."""

import unittest

from src.core import add, greet


class TestCore(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("World"), "Hello, World! Welcome to demo.")

    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)


if __name__ == "__main__":
    unittest.main()

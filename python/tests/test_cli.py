"""命令行工具测试 / Tests for the CLI (标准库 unittest / stdlib only)."""

import io
import unittest
from contextlib import redirect_stdout

from main import build_parser, main, run


class TestCli(unittest.TestCase):
    def parse(self, argv):
        return build_parser().parse_args(argv)

    def test_run_greet(self):
        args = self.parse(["greet", "World"])
        self.assertEqual(run(args), "Hello, World! Welcome to demo.")

    def test_run_add(self):
        args = self.parse(["add", "2", "3"])
        self.assertEqual(run(args), "2.0 + 3.0 = 5.0")

    def test_run_average(self):
        args = self.parse(["average", "2", "4", "6"])
        self.assertIn("4.0", run(args))

    def test_main_prints_result(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = main(["slug", "Hello, World!"])
        self.assertEqual(code, 0)
        self.assertIn("hello-world", buf.getvalue())

    def test_unknown_command_exits(self):
        with self.assertRaises(SystemExit):
            main(["not-a-command"])


if __name__ == "__main__":
    unittest.main()

"""demo 命令行小工具 / Demo command-line tool.

基于标准库 argparse，提供问候、加法、偶数判断、均值、温度换算与 slug 等子命令。

运行示例 / Examples:
    python main.py greet Eatwellsleep
    python main.py add 2 3
    python main.py average 2 4 6
    python main.py fahrenheit 0
    python main.py slug "Hello, World!"
"""

import argparse
import sys
from typing import List

from src.core import add, greet
from src.utils import (
    average,
    celsius_to_fahrenheit,
    is_even,
    slugify,
)


def build_parser() -> argparse.ArgumentParser:
    """构建命令行参数解析器 / Build the CLI argument parser."""
    parser = argparse.ArgumentParser(
        description="一个演示用命令行小工具 / A demo CLI tool.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_greet = sub.add_parser("greet", help="输出问候语 / Print a greeting")
    p_greet.add_argument("name", help="被问候者名字 / Name to greet")

    p_add = sub.add_parser("add", help="两数相加 / Add two numbers")
    p_add.add_argument("a", type=float)
    p_add.add_argument("b", type=float)

    p_even = sub.add_parser("even", help="判断是否为偶数 / Check even number")
    p_even.add_argument("n", type=int)

    p_avg = sub.add_parser("average", help="求列表平均值 / Average numbers")
    p_avg.add_argument("numbers", type=float, nargs="+")

    p_fahr = sub.add_parser("fahrenheit", help="摄氏度转华氏度 / Celsius to Fahrenheit")
    p_fahr.add_argument("celsius", type=float)

    p_slug = sub.add_parser("slug", help="生成 slug 短标签 / Make a slug")
    p_slug.add_argument("text")

    return parser


def run(args: argparse.Namespace) -> str:
    """根据子命令返回结果字符串 / Return result for the given subcommand."""
    if args.command == "greet":
        return greet(args.name)
    if args.command == "add":
        result = add(args.a, args.b)
        return f"{args.a} + {args.b} = {result}"
    if args.command == "even":
        return f"is_even({args.n}) = {is_even(args.n)}"
    if args.command == "average":
        return f"average({args.numbers}) = {average(args.numbers)}"
    if args.command == "fahrenheit":
        return f"{args.celsius}°C -> {celsius_to_fahrenheit(args.celsius):.1f}°F"
    if args.command == "slug":
        return f'slug("{args.text}") = "{slugify(args.text)}"'
    raise ValueError(f"未知命令 / Unknown command: {args.command}")


def main(argv: List[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    print(run(args))
    return 0


if __name__ == "__main__":
    sys.exit(main())

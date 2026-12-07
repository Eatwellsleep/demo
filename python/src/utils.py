"""常用工具函数示例 / Utility function examples.

仅使用 Python 标准库 / Python standard library only.
"""

from typing import List


def is_even(n: int) -> bool:
    """判断是否为偶数 / Return True if n is even."""
    return n % 2 == 0


def average(numbers: List[float]) -> float:
    """返回列表平均值；空列表抛 ValueError。

    Return the average of a list; raise ValueError when empty.
    """
    if not numbers:
        raise ValueError("cannot average an empty list / 空列表无法求平均值")
    return sum(numbers) / len(numbers)


def celsius_to_fahrenheit(c: float) -> float:
    """摄氏度转华氏度 / Convert Celsius to Fahrenheit."""
    return c * 9 / 5 + 32


def slugify(text: str) -> str:
    """把字符串转成小写、连字符分隔的短标签（示例版）。

    Turn text into a lowercase, hyphen-separated slug (demo version).
    """
    cleaned = "".join(ch.lower() if ch.isalnum() else "-" for ch in text.strip())
    return "-".join(part for part in cleaned.split("-") if part)

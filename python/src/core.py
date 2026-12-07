"""核心示例模块 / Core example module.

提供可复用的示例函数，便于在主脚本和测试中调用。
"""


def greet(name: str) -> str:
    """返回问候语 / Return a greeting message.

    Args:
        name: 被问候者的名字 / Name to greet.

    Returns:
        拼接好的问候字符串 / Greeting string.
    """
    return f"Hello, {name}! Welcome to demo."


def add(a: int, b: int) -> int:
    """返回两数之和 / Return the sum of two numbers."""
    return a + b

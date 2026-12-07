"""demo Python 示例主脚本 / Entry point for the Python demo.

运行 / Run:
    python main.py
"""

from src.core import add, greet
from src.utils import (
    average,
    celsius_to_fahrenheit,
    is_even,
    slugify,
)


def main() -> None:
    print(greet("Eatwellsleep"))
    print(f"2 + 3 = {add(2, 3)}")
    print(f"is_even(4) = {is_even(4)}")
    print(f"average([2, 4, 6]) = {average([2, 4, 6])}")
    print(f"0°C -> {celsius_to_fahrenheit(0):.1f}°F")
    print(f'slugify("Hello, World!") = "{slugify("Hello, World!")}"')


if __name__ == "__main__":
    main()

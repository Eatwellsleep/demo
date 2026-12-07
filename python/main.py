"""demo Python 示例主脚本 / Entry point for the Python demo.

运行 / Run:
    python main.py
"""

from src.core import add, greet


def main() -> None:
    print(greet("Eatwellsleep"))
    print(f"2 + 3 = {add(2, 3)}")


if __name__ == "__main__":
    main()

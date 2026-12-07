# Python 示例 / Python Demo

一个基于标准库的命令行小工具骨架，包含主入口、核心模块、工具函数与单元测试（无需安装第三方依赖）。

## 目录结构 / Structure

```text
python/
├── main.py              # 命令行入口（argparse 子命令）/ CLI entry point
├── requirements.txt     # 依赖列表 / Dependencies
├── src/
│   ├── core.py          # 核心示例函数（问候、加法）/ Core functions
│   └── utils.py         # 工具函数（偶数、均值、单位换算、slug）/ Utility functions
└── tests/
    ├── test_core.py     # 核心模块测试 / Core tests
    ├── test_utils.py    # 工具模块测试 / Utils tests
    └── test_cli.py      # 命令行测试 / CLI tests
```

## 命令行用法 / CLI Usage

```bash
python main.py greet Eatwellsleep      # 问候 / Greeting
python main.py add 2 3                 # 加法 / Add
python main.py even 4                  # 偶数判断 / Check even
python main.py average 2 4 6           # 平均值 / Average
python main.py fahrenheit 0            # 摄氏度转华氏度 / Celsius → Fahrenheit
python main.py slug "Hello, World!"    # 生成 slug / Make slug
```

查看全部子命令：

```bash
python main.py --help
```

## 测试 / Test

```bash
python -m unittest discover -s tests -v
```

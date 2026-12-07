# Python 示例 / Python Demo

一个最小可运行的 Python 脚本骨架，包含主入口、核心模块、工具函数与单元测试（仅用标准库，无需安装第三方依赖）。

## 目录结构 / Structure

```text
python/
├── main.py              # 主入口 / Entry point
├── requirements.txt     # 依赖列表 / Dependencies
├── src/
│   ├── core.py          # 核心示例函数（问候、加法）/ Core functions
│   └── utils.py         # 工具函数示例（偶数、均值、单位换算、slug）/ Utility functions
└── tests/
    ├── test_core.py     # 核心模块单元测试 / Core tests
    └── test_utils.py    # 工具模块单元测试 / Utils tests
```

## 运行 / Run

```bash
python main.py
```

## 测试 / Test

```bash
python -m unittest discover -s tests -v
```

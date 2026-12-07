# demo

![Python tests](https://github.com/Eatwellsleep/demo/actions/workflows/python-tests.yml/badge.svg)

**English:** A demonstration repository containing two starter skeletons: a static frontend page and a Python command-line tool.

**中文：** 一个演示仓库，包含两套起步骨架：静态前端页面与 Python 命令行小工具。

## 项目简介 / Overview

- English: This repo holds two independent examples under `web/` and `python/`, used to practice repository structure, documentation, and basic workflows.
- 中文：本仓库在 `web/` 与 `python/` 下各放一个独立示例，用于练习仓库结构、文档编写与基本开发流程。

## 目录结构 / Directory Structure

```text
demo/
├── README.md              # 项目说明文档 / Project documentation
├── LICENSE                # MIT 开源许可证 / MIT license
├── .gitignore             # 忽略规则 / Ignore rules
├── .github/
│   └── workflows/
│       └── python-tests.yml  # CI：自动运行单元测试 / CI: run tests
├── web/                   # 静态前端（HTML + CSS + JS）/ Static frontend
│   ├── index.html
│   ├── css/style.css
│   ├── js/main.js
│   └── README.md
└── python/                # Python 命令行工具 / Python CLI tool
    ├── main.py
    ├── requirements.txt
    ├── src/core.py
    ├── src/utils.py
    ├── tests/test_core.py
    ├── tests/test_utils.py
    ├── tests/test_cli.py
    └── README.md
```

## 快速开始 / Getting Started

### 静态前端 / Static frontend

直接用浏览器打开 `web/index.html`，或启动本地静态服务：

```bash
python -m http.server 8000 --directory web
# 访问 http://localhost:8000
```

### Python 命令行工具 / Python CLI

```bash
cd python
python main.py greet Eatwellsleep   # 查看更多子命令: python main.py --help
# 运行测试 / Run tests
python -m unittest discover -s tests -v
```

## 使用说明 / Usage

- `web/`：原生 HTML/CSS/JS，含点击计数、待办清单与明暗主题切换，无需构建工具。
- `python/`：基于标准库 argparse 的命令行工具，含核心函数、工具函数与 `unittest` 测试，暂不依赖第三方库。
- CI：推送或发起 PR 到 `main` 时，GitHub Actions 会在 Python 3.11 / 3.12 / 3.13 下自动运行测试。

## 开发规范 / Development

- 提交信息请清晰描述本次改动 / Write clear commit messages.
- 新增功能请同步更新文档 / Update the documentation when adding features.

## 许可证 / License

本项目基于 [MIT License](LICENSE) 开源 / Released under the MIT License.

## 作者 / Author

- [@Eatwellsleep](https://github.com/Eatwellsleep)

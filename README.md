# demo

**English:** A demonstration repository containing two starter skeletons: a static frontend page and a minimal Python package.

**中文：** 一个演示仓库，包含两套起步骨架：静态前端页面与最小 Python 包。

## 项目简介 / Overview

- English: This repo holds two independent examples under `web/` and `python/`, used to practice repository structure, documentation, and basic workflows.
- 中文：本仓库在 `web/` 与 `python/` 下各放一个独立示例，用于练习仓库结构、文档编写与基本开发流程。

## 目录结构 / Directory Structure

```text
demo/
├── README.md              # 项目说明文档 / Project documentation
├── LICENSE                # MIT 开源许可证 / MIT license
├── .gitignore             # 忽略规则 / Ignore rules
├── web/                   # 静态前端（HTML + CSS + JS）/ Static frontend
│   ├── index.html
│   ├── css/style.css
│   ├── js/main.js
│   └── README.md
└── python/                # Python 脚本骨架 / Python script skeleton
    ├── main.py
    ├── requirements.txt
    ├── src/core.py
    ├── src/utils.py
    ├── tests/test_core.py
    ├── tests/test_utils.py
    └── README.md
```

## 快速开始 / Getting Started

### 静态前端 / Static frontend

直接用浏览器打开 `web/index.html`，或启动本地静态服务：

```bash
python -m http.server 8000 --directory web
# 访问 http://localhost:8000
```

### Python 示例 / Python demo

```bash
cd python
python main.py
# 运行测试 / Run tests
python -m unittest discover -s tests -v
```

## 使用说明 / Usage

- `web/`：原生 HTML/CSS/JS，含点击计数与待办清单两个示例，无需构建工具。
- `python/`：含主入口、核心函数、工具函数与标准库 `unittest` 测试，暂不依赖第三方库。

## 开发规范 / Development

- 提交信息请清晰描述本次改动 / Write clear commit messages.
- 新增功能请同步更新文档 / Update the documentation when adding features.

## 许可证 / License

本项目基于 [MIT License](LICENSE) 开源 / Released under the MIT License.

## 作者 / Author

- [@Eatwellsleep](https://github.com/Eatwellsleep)

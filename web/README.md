# 静态前端示例 / Static Frontend Demo

无需构建工具与依赖，原生 HTML + CSS + JavaScript 实现，包含点击计数、待办清单与明暗主题切换三个小示例。

## 目录结构 / Structure

```text
web/
├── index.html          # 页面结构 / Markup
├── css/
│   └── style.css        # 样式（含暗色主题变量）/ Styles (dark theme vars)
└── js/
    └── main.js          # 交互逻辑（计数、待办、主题）/ Interaction logic
```

## 功能 / Features

- 点击计数 / Click counter
- 待办清单（点击条目标记完成）/ Todo list (click to toggle done)
- 明暗主题切换，选择保存在浏览器本地 / Light/dark toggle, persisted in localStorage

## 运行 / Run

直接用浏览器打开 `index.html`，或启动本地静态服务：

```bash
# 任选其一 / Choose one
npx serve web
# 或
python -m http.server 8000 --directory web
```

然后访问 http://localhost:8000

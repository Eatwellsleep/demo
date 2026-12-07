# 静态前端示例 / Static Frontend Demo

无需构建工具与依赖，原生 HTML + CSS + JavaScript 实现，包含点击计数与待办清单两个小示例。

## 目录结构 / Structure

```text
web/
├── index.html          # 页面结构 / Markup
├── css/
│   └── style.css        # 样式 / Styles
└── js/
    └── main.js          # 交互逻辑（计数 + 待办）/ Interaction logic
```

## 运行 / Run

直接用浏览器打开 `index.html`，或启动本地静态服务：

```bash
# 任选其一 / Choose one
npx serve web
# 或
python -m http.server 8000 --directory web
```

然后访问 http://localhost:8000

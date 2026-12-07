// 静态前端示例：点击计数
// Static frontend example: click counter

let count = 0;

const btn = document.getElementById("counter-btn");
const countEl = document.getElementById("count");

btn.addEventListener("click", () => {
  count += 1;
  countEl.textContent = String(count);
});

// 静态前端示例：待办清单
// Static frontend example: todo list

const todoForm = document.getElementById("todo-form");
const todoInput = document.getElementById("todo-input");
const todoList = document.getElementById("todo-list");

todoForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const text = todoInput.value.trim();
  if (!text) return;

  const item = document.createElement("li");
  item.className = "todo-item";
  item.textContent = text;

  item.addEventListener("click", () => {
    item.classList.toggle("done");
  });

  todoList.appendChild(item);
  todoInput.value = "";
});

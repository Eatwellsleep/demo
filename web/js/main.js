// 静态前端示例：点击计数
// Static frontend example: click counter

let count = 0;

const btn = document.getElementById("counter-btn");
const countEl = document.getElementById("count");

btn.addEventListener("click", () => {
  count += 1;
  countEl.textContent = String(count);
});

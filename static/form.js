const themeButton = document.querySelector(".theme");
themeButton.setAttribute("aria-pressed", root.dataset.theme === "dark");
themeButton.addEventListener("click", () => {
  const dark = root.dataset.theme !== "dark";
  root.dataset.theme = dark ? "dark" : "light";
  themeButton.setAttribute("aria-pressed", dark);
  try {
    localStorage.setItem("theme", root.dataset.theme);
  } catch { /* Браузер запретил сохранение настроек. */ }
});

const form = document.querySelector("form.panel");

if (form) {
  const progress = form.querySelector("progress");
  const counter = form.querySelector("#counter");
  const submit = form.querySelector("button");
  const fields = [...form.querySelectorAll("[required]")];
  const names = new Set(fields.map(field => field.name));
  const missing = form.querySelector("#missing");
  progress.max = names.size;

  function updateProgress() {
    const filled = [...names].filter(name => {
      const field = form.elements.namedItem(name);
      return field.value && (!field.validity || field.validity.valid);
    });
    progress.value = filled.length;
    submit.disabled = filled.length !== names.size;
    counter.textContent = filled.length + " из " + names.size;
    const prompts = [];
    if (!filled.includes("country")) prompts.push("Выберите гражданство.");
    if (!filled.includes("arrival")) {
      prompts.push(form.elements.arrival.validity.rangeOverflow
        ? "Дата въезда не может быть в будущем."
        : "Укажите дату въезда.");
    }
    for (const question of form.querySelectorAll(".question")) {
      const unanswered = !question.querySelector("input:checked");
      question.classList.toggle("unanswered", unanswered && filled.length > 0);
    }
    if (form.querySelector(".unanswered")) prompts.push("Ответьте на отмеченные вопросы.");
    missing.textContent = filled.length ? prompts.join(" ") : "Заполните оба поля и ответьте на четыре вопроса.";
  }

  updateProgress();
  form.querySelector(".progress").hidden = false;
  window.addEventListener("pageshow", updateProgress);
  form.addEventListener("change", updateProgress);
  form.addEventListener("input", event => {
    updateProgress();
    const group = event.target.closest(".question, .fields > label");
    if (group && event.target.validity.valid) {
      group.querySelector("small")?.remove();
    }
    if (!form.querySelector("small")) {
      form.querySelector("[role=alert]")?.remove();
    }
  });
}

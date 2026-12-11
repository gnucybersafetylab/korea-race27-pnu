"use strict";
const menuButton = document.querySelector(".menu-toggle");
const menu = document.querySelector(".site-menu");
if (menuButton && menu) {
  document.documentElement.classList.add("js");
  menuButton.hidden = false;
  const closeMenu = () => {
    menuButton.setAttribute("aria-expanded", "false");
    menu.classList.remove("is-open");
  };
  menuButton.addEventListener("click", () => {
    const expanded = menuButton.getAttribute("aria-expanded") === "true";
    menuButton.setAttribute("aria-expanded", String(!expanded));
    menu.classList.toggle("is-open", !expanded);
  });
  menu.addEventListener("keydown", (event) => {
    if (event.key === "Escape") { closeMenu(); menuButton.focus(); }
  });
  document.addEventListener("click", (event) => {
    if (!event.target.closest(".site-nav")) closeMenu();
  });
}
const poster = document.querySelector("#poster-dialog");
if (poster && typeof poster.showModal === "function") {
  document.querySelectorAll("[data-poster]").forEach((link) => {
    link.addEventListener("click", (event) => { event.preventDefault(); poster.showModal(); });
  });
  poster.addEventListener("click", (event) => { if (event.target === poster) poster.close(); });
}
document.querySelectorAll("[data-copy]").forEach((button) => {
  button.addEventListener("click", async () => {
    const result = button.parentElement.querySelector(".copy-result");
    try {
      await navigator.clipboard.writeText(button.dataset.copy);
      result.textContent = document.documentElement.lang === "en" ? "Copied. Replace the university and team placeholders." : "복사했습니다. 소속대학과 팀명을 수정해 주세요.";
    } catch {
      result.textContent = document.documentElement.lang === "en" ? "Select the format above and copy it manually." : "위 형식을 선택해 직접 복사해 주세요.";
    }
  });
});
document.querySelectorAll("[data-dday]").forEach((el) => {
  const remaining = new Date(el.dataset.dday).getTime() - Date.now();
  if (Number.isNaN(remaining)) return;
  const en = document.documentElement.lang === "en";
  if (remaining < 0) {
    el.textContent = el.dataset.done || (en ? "Closed" : "마감");
    el.classList.add("is-closed");
  } else {
    const days = Math.floor(remaining / 86400000);
    el.textContent = days === 0 ? "D-Day" : "D-" + days;
  }
  el.hidden = false;
});

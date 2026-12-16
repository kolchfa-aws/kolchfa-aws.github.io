// Small-screen menu: one hamburger button that shows every section.
// The theme's greedy navigation hides only the items that don't fit, which
// makes the remaining visible items look like the whole site.
document.addEventListener("DOMContentLoaded", function () {
  const toggle = document.querySelector(".mobile-nav__toggle");
  const menu = document.getElementById("mobile-links");
  if (!toggle || !menu) return;

  const setOpen = (open) => {
    menu.hidden = !open;
    toggle.setAttribute("aria-expanded", String(open));
    toggle.classList.toggle("is-open", open);
  };

  toggle.addEventListener("click", (event) => {
    event.stopPropagation();
    setOpen(menu.hidden);
  });

  document.addEventListener("click", (event) => {
    if (!menu.hidden && !menu.contains(event.target)) setOpen(false);
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && !menu.hidden) {
      setOpen(false);
      toggle.focus();
    }
  });
});

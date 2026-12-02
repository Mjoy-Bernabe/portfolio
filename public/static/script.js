// Solid header after scrolling
const header = document.getElementById("site-header");
const onScroll = () => header.classList.toggle("scrolled", window.scrollY > 40);
window.addEventListener("scroll", onScroll, { passive: true });
onScroll();

// Mobile menu
const menuBtn = document.querySelector(".menu-btn");
const nav = header.querySelector("nav");
menuBtn.addEventListener("click", () => {
  const open = nav.classList.toggle("open");
  menuBtn.setAttribute("aria-expanded", open);
});
nav.addEventListener("click", (e) => { if (e.target.tagName === "A") { nav.classList.remove("open"); menuBtn.setAttribute("aria-expanded", false); } });

// Typing effect for the hero roles
const typed = document.getElementById("typed");
const roles = JSON.parse(typed.dataset.roles);
if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
  let r = 0, i = roles[0].length, deleting = true;
  const tick = () => {
    const word = roles[r];
    i += deleting ? -1 : 1;
    typed.textContent = word.slice(0, i);
    let wait = deleting ? 40 : 80;
    if (!deleting && i === word.length) { deleting = true; wait = 1600; }
    else if (deleting && i === 0) { deleting = false; r = (r + 1) % roles.length; }
    setTimeout(tick, wait);
  };
  setTimeout(tick, 1600);
}

// Reveal on scroll
const items = document.querySelectorAll(".reveal");
if ("IntersectionObserver" in window) {
  const io = new IntersectionObserver((entries) => {
    entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
  }, { threshold: 0.12 });
  items.forEach((el) => io.observe(el));
} else items.forEach((el) => el.classList.add("in"));

// Contact form -> opens the visitor's email app (no server needed)
const form = document.getElementById("contact-form");
form.addEventListener("submit", (e) => {
  e.preventDefault();
  const d = new FormData(form);
  const body = `${d.get("message")}\n\n— ${d.get("name")} (${d.get("email")})`;
  document.getElementById("form-note").hidden = false;
  window.location.href = `mailto:${form.dataset.to}?subject=${encodeURIComponent("Portfolio message from " + d.get("name"))}&body=${encodeURIComponent(body)}`;
});

// If a skill logo fails to load, just hide it
document.addEventListener("error", (e) => {
  if (e.target.tagName === "IMG" && e.target.closest(".chip")) e.target.remove();
}, true);

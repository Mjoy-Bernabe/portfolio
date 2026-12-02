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

// Send contact form through the server, with an email-app fallback.
const form = document.getElementById("contact-form");
form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const note = document.getElementById("form-note");
  const button = form.querySelector('button[type="submit"]');
  const values = Object.fromEntries(new FormData(form));
  const mailto = `mailto:${form.dataset.to}?subject=${encodeURIComponent("Portfolio message from " + values.name)}&body=${encodeURIComponent(`${values.message}\n\n— ${values.name} (${values.email})`)}`;

  button.disabled = true;
  note.textContent = "Sending your message…";
  note.hidden = false;

  try {
    const response = await fetch("/contact", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(values),
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "The message could not be sent.");
    form.reset();
    note.textContent = "Thanks! Your message has been sent.";
  } catch (error) {
    note.replaceChildren(document.createTextNode(`${error.message} You can `));
    const link = document.createElement("a");
    link.href = mailto;
    link.textContent = "email me directly";
    note.append(link, document.createTextNode(" instead."));
  } finally {
    button.disabled = false;
  }
});

// If a skill logo fails to load, just hide it
document.addEventListener("error", (e) => {
  if (e.target.tagName === "IMG" && e.target.closest(".chip")) e.target.remove();
}, true);

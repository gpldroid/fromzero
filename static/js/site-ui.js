(() => {
  "use strict";

  const scrollButtons = document.querySelectorAll("[data-scroll]");
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  scrollButtons.forEach((button) => {
    button.addEventListener("click", () => {
      const target = button.dataset.scroll === "bottom"
        ? document.documentElement.scrollHeight
        : 0;
      window.scrollTo({
        top: target,
        behavior: reduceMotion.matches ? "auto" : "smooth"
      });
    });
  });

  const contactSuccess = document.querySelector("[data-contact-success]");
  if (contactSuccess && new URLSearchParams(window.location.search).get("sent") === "1") {
    contactSuccess.hidden = false;
  }

  const mobileMenu = document.querySelector(".mobile-menu");
  if (mobileMenu) {
    const summary = mobileMenu.querySelector("summary");
    const links = mobileMenu.querySelectorAll(".nav-links a");

    links.forEach((link) => {
      link.addEventListener("click", () => {
        mobileMenu.open = false;
      });
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && mobileMenu.open) {
        mobileMenu.open = false;
        summary?.focus();
      }
    });

    document.addEventListener("click", (event) => {
      if (mobileMenu.open && !mobileMenu.contains(event.target)) {
        mobileMenu.open = false;
      }
    });
  }
})();

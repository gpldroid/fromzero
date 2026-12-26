(() => {
  "use strict";
  const panel = document.getElementById("guide-search");
  const input = document.getElementById("guide-query");
  const list = document.getElementById("guide-list");
  const count = document.getElementById("guide-count");
  const empty = document.getElementById("guide-empty");
  if (!panel || !input || !list || !count || !empty) return;
  const normalize = (value) => value.normalize("NFKC").toLocaleLowerCase().replace(/[\u064B-\u065F\u0670]/g, "").trim();
  const cards = Array.from(list.querySelectorAll("[data-guide]"), (element) => ({
    element, text: normalize(element.textContent || "")
  }));
  const filter = () => {
    const terms = normalize(input.value).split(/\s+/).filter(Boolean);
    let visible = 0;
    cards.forEach(({ element, text }) => {
      const match = terms.every((term) => text.includes(term));
      element.hidden = !match;
      if (match) visible++;
    });
    count.textContent = "النتائج: " + visible + " من " + cards.length;
    empty.hidden = visible !== 0;
  };
  input.value = new URLSearchParams(window.location.search).get("q") || "";\n  input.addEventListener("input", filter);
  panel.hidden = false;
  filter();
})();

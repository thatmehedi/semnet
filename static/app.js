const searchInput = document.getElementById("searchInput");
const sections = document.querySelectorAll("[data-section]");
const jumpBar = document.getElementById("jumpBar");
const noResults = document.getElementById("noResults");

function updateView() {
  const query = searchInput.value.trim().toLowerCase();
  let totalMatches = 0;

  sections.forEach((section) => {
    const items = Array.from(section.querySelectorAll(".filter-item"));
    const limit = parseInt(section.dataset.limit || "8", 10);
    const expanded = section.dataset.expanded === "true";
    const label = section.dataset.label || "items";
    const unit = label === "folders" ? "folders" : "items";

    const matched = items.filter((item) => item.dataset.name.includes(query));
    const maxShown = query || expanded ? matched.length : Math.min(limit, matched.length);

    items.forEach((item) => item.classList.add("hidden"));
    matched.slice(0, maxShown).forEach((item) => item.classList.remove("hidden"));

    section.classList.toggle("hidden", matched.length === 0);

    const countEl = section.querySelector("[data-count]");
    if (countEl) {
      countEl.textContent = matched.length + " " + unit;
    }

    const jumpPill = document.querySelector(`[data-jump="${section.id}"]`);
    if (jumpPill) {
      jumpPill.classList.toggle("hidden", matched.length === 0);
      const jumpCount = jumpPill.querySelector("[data-jump-count]");
      if (jumpCount) {
        jumpCount.textContent = matched.length;
      }
    }

    const moreBar = section.querySelector("[data-more-bar]");
    if (moreBar) {
      const showBar = !query && matched.length > limit;
      moreBar.classList.toggle("hidden", !showBar);
      const btn = moreBar.querySelector("[data-toggle-all]");
      const hint = moreBar.querySelector("[data-hint]");
      if (btn) {
        btn.textContent = expanded ? "Show less" : `Show all ${matched.length} ${label}`;
      }
      if (hint) {
        hint.textContent = `Showing ${maxShown} of ${matched.length}`;
      }
    }

    totalMatches += matched.length;
  });

  if (jumpBar) {
    jumpBar.classList.toggle("hidden", totalMatches === 0);
  }

  if (sections.length > 0) {
    noResults.classList.toggle("hidden", totalMatches > 0);
  }
}

document.querySelectorAll("[data-toggle-all]").forEach((btn) => {
  btn.addEventListener("click", () => {
    const section = btn.closest("[data-section]");
    section.dataset.expanded = section.dataset.expanded === "true" ? "false" : "true";
    updateView();
  });
});

if (searchInput) {
  searchInput.addEventListener("input", updateView);
}
updateView();

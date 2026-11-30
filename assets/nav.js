const SITE_PAGES = [
  { file: "overview.html", title: "Overview" },
  { file: "index.html", title: "Outputs" },
  { file: "funnel.html", title: "Selection funnel" },
  { file: "cohort.html", title: "Cohort and follow-up" },
  { file: "events.html", title: "Events per outcome" },
  { file: "calibration.html", title: "Calibration" },
  { file: "balance.html", title: "Covariate balance" },
  { file: "propensity.html", title: "Propensity overlap" },
  { file: "effects.html", title: "Effect estimates" },
  { file: "run.html", title: "Training run" },
];
const HUB_PAGE_COUNT = 2;

(function renderNavigation() {
  const currentFile = location.pathname.split("/").pop() || "index.html";
  const currentIndex = SITE_PAGES.findIndex((page) => page.file === currentFile);

  function link(page, text) {
    const anchor = document.createElement("a");
    anchor.href = page.file;
    anchor.textContent = text;
    return anchor;
  }

  const brand = link(SITE_PAGES[1], "bonsai-causal");
  brand.className = "brand";
  const entries = SITE_PAGES.filter((page, index) => index < HUB_PAGE_COUNT || index === currentIndex).map((page) => {
    const anchor = link(page, page.title);
    if (page.file === currentFile) anchor.setAttribute("aria-current", "page");
    return anchor;
  });
  document.querySelector(".site-nav").replaceChildren(brand, ...entries);

  if (currentIndex < HUB_PAGE_COUNT) return;
  document.addEventListener("DOMContentLoaded", () => {
    const step = document.createElement("p");
    step.className = "page-step";
    const previous = SITE_PAGES[currentIndex - 1];
    const next = SITE_PAGES[currentIndex + 1];
    step.append(link(previous, `← ${previous.title}`), next ? link(next, `${next.title} →`) : "");
    document.querySelector("main").append(step);
  });
})();

const SVG_NAMESPACE = "http://www.w3.org/2000/svg";

function svgElement(tag, attributes, parent) {
  const element = document.createElementNS(SVG_NAMESPACE, tag);
  for (const [key, value] of Object.entries(attributes)) element.setAttribute(key, value);
  if (parent) parent.appendChild(element);
  return element;
}

function niceBounds(values, step, padding) {
  const low = Math.floor((Math.min(...values) - padding) / step) * step;
  const high = Math.ceil((Math.max(...values) + padding) / step) * step;
  return [low, high];
}

function placeTooltipIn(card, tooltip, clientX, clientY) {
  const cardBox = card.getBoundingClientRect();
  const anchorX = clientX - cardBox.left;
  const anchorY = clientY - cardBox.top;
  const placeLeft = anchorX + 16 + tooltip.offsetWidth > cardBox.width;
  tooltip.style.left = `${placeLeft ? anchorX - 16 - tooltip.offsetWidth : anchorX + 16}px`;
  tooltip.style.top = `${Math.max(4, Math.min(anchorY - 20, cardBox.height - tooltip.offsetHeight - 4))}px`;
}

async function loadOwnCsv(event, onRows, status) {
  const file = event.target.files[0];
  if (!file) return;
  onRows(BonsaiCsv.parse(await file.text()));
  status.textContent = `Showing ${file.name}.`;
}

const HISTOGRAM_ARMS = [["exposed", "Exposed", "var(--exposed)"], ["control", "Control", "var(--control)"]];
const HISTOGRAM_MARGIN = { top: 14, right: 20, bottom: 44, left: 64 };
const HISTOGRAM_TICKS_PER_SIDE = 4;

function niceStep(maximum, tickCount) {
  const rough = maximum / tickCount;
  const magnitude = 10 ** Math.floor(Math.log10(rough));
  return [1, 2, 5, 10].map((factor) => factor * magnitude).find((step) => step >= rough);
}

function formatCount(value) {
  return value.toLocaleString("en", { maximumFractionDigits: 1 });
}

// bins: ordered [{ low, high, exposed, control }]; high is null for an open-ended last bin
function drawMirroredHistogram(svg, bins, { height = 420, minWidth = 560, axisTitle, formatEdge = String, formatValue = formatCount, tickEvery = 1 }) {
  const margin = HISTOGRAM_MARGIN;
  const width = Math.max(svg.clientWidth, minWidth);
  const plotRight = width - margin.right;
  const plotBottom = height - margin.bottom;
  const middle = (margin.top + plotBottom) / 2;
  const largest = Math.max(...bins.flatMap((bin) => [bin.exposed, bin.control]), Number.MIN_VALUE);
  const step = niceStep(largest, HISTOGRAM_TICKS_PER_SIDE);
  const yMax = Math.ceil(largest / step) * step;
  const binWidth = (plotRight - margin.left) / bins.length;
  const edgeX = (index) => margin.left + index * binWidth;
  const barLength = (value) => (value / yMax) * (middle - margin.top);

  svg.setAttribute("viewBox", `0 0 ${width} ${height}`);
  svg.setAttribute("height", height);
  svg.replaceChildren();
  const band = svgElement("rect", {
    y: margin.top, height: plotBottom - margin.top, width: binWidth, fill: "var(--hover-wash)", visibility: "hidden",
  }, svg);

  for (let tick = step; tick <= yMax + step * 1e-6; tick += step) {
    for (const direction of [-1, 1]) {
      const y = middle + direction * barLength(tick);
      svgElement("line", { x1: margin.left, x2: plotRight, y1: y, y2: y, stroke: "var(--grid)" }, svg);
      svgElement("text", { x: margin.left - 8, y: y + 4, "text-anchor": "end", class: "tick-label" }, svg).textContent = formatValue(tick);
    }
  }
  svgElement("text", { x: margin.left - 8, y: middle + 4, "text-anchor": "end", class: "tick-label" }, svg).textContent = "0";

  bins.forEach((bin, index) => {
    for (const [arm, , color] of HISTOGRAM_ARMS) {
      const length = barLength(bin[arm]);
      svgElement("rect", {
        x: edgeX(index) + 0.5, width: Math.max(binWidth - 1, 1),
        y: arm === "exposed" ? middle - length : middle, height: length, fill: color,
      }, svg);
    }
    const isOpenEnded = bin.high === null;
    if (isOpenEnded) {
      svgElement("text", { x: edgeX(index) + binWidth / 2, y: plotBottom + 18, "text-anchor": "middle", class: "tick-label" }, svg)
        .textContent = `${formatEdge(bin.low)}+`;
    } else if (index % tickEvery === 0) {
      svgElement("text", { x: edgeX(index), y: plotBottom + 18, "text-anchor": "middle", class: "tick-label" }, svg).textContent = formatEdge(bin.low);
    }
    if (index === bins.length - 1 && !isOpenEnded && bins.length % tickEvery === 0) {
      svgElement("text", { x: plotRight, y: plotBottom + 18, "text-anchor": "middle", class: "tick-label" }, svg).textContent = formatEdge(bin.high);
    }
  });
  svgElement("line", { x1: margin.left, x2: plotRight, y1: middle, y2: middle, stroke: "var(--text-primary)" }, svg);
  svgElement("text", { x: plotRight - 4, y: margin.top + 12, "text-anchor": "end", class: "row-label arm-label" }, svg).textContent = "Exposed";
  svgElement("text", { x: plotRight - 4, y: plotBottom - 6, "text-anchor": "end", class: "row-label arm-label" }, svg).textContent = "Control";
  svgElement("text", { x: (margin.left + plotRight) / 2, y: height - 8, "text-anchor": "middle", class: "axis-title" }, svg).textContent = axisTitle;

  return {
    edgeX,
    plotRight,
    binIndexAt(clientX) {
      const index = Math.floor((clientX - svg.getBoundingClientRect().left - margin.left) / binWidth);
      return index >= 0 && index < bins.length ? index : null;
    },
    showBand(index) {
      band.setAttribute("x", edgeX(index));
      band.setAttribute("visibility", "visible");
    },
    hideBand() {
      band.setAttribute("visibility", "hidden");
    },
  };
}

// rows: [[term, exposed text, control text]]
function fillArmTooltip(tooltip, title, subtitle, rows) {
  const titleNode = document.createElement("div");
  titleNode.className = "code";
  titleNode.textContent = title;
  const subtitleNode = document.createElement("div");
  subtitleNode.className = "name";
  subtitleNode.textContent = subtitle;
  const details = document.createElement("dl");
  details.style.gridTemplateColumns = "repeat(3, auto)";
  details.appendChild(document.createElement("dt"));
  for (const [, label] of HISTOGRAM_ARMS) {
    const header = details.appendChild(document.createElement("dd"));
    header.className = "cohort";
    header.textContent = label;
  }
  for (const [term, ...values] of rows) {
    details.appendChild(document.createElement("dt")).textContent = term;
    for (const value of values) details.appendChild(document.createElement("dd")).textContent = value;
  }
  tooltip.replaceChildren(titleNode, subtitleNode, details);
  tooltip.hidden = false;
}

function renderArmLegend(legend) {
  legend.replaceChildren(...HISTOGRAM_ARMS.map(([, label, color]) => {
    const entry = document.createElement("span");
    const swatch = document.createElement("i");
    swatch.style.background = color;
    entry.append(swatch, label);
    return entry;
  }));
}

// Wires one card: draws on resize, shows the hover band and the tooltip. Returns the render function.
function histogramCard({ card, svg, tooltip, getBins, getOptions, describe, afterDraw }) {
  let geometry = null;
  function hide() {
    tooltip.hidden = true;
    if (geometry) geometry.hideBand();
  }
  function render() {
    const bins = getBins();
    if (bins.length === 0) return;
    geometry = drawMirroredHistogram(svg, bins, getOptions());
    if (afterDraw) afterDraw(bins, geometry);
  }
  svg.addEventListener("pointermove", (event) => {
    const index = geometry ? geometry.binIndexAt(event.clientX) : null;
    if (index === null) { hide(); return; }
    geometry.showBand(index);
    const { title, subtitle, rows } = describe(index);
    fillArmTooltip(tooltip, title, subtitle, rows);
    placeTooltipIn(card, tooltip, event.clientX, event.clientY);
  });
  svg.addEventListener("pointerleave", hide);
  new ResizeObserver(render).observe(card);
  return render;
}

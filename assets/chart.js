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

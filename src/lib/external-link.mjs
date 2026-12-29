export function isExternalHref(href) {
  if (typeof href !== "string" || !/^https?:\/\//i.test(href)) return false;
  try {
    return new URL(href).hostname.toLowerCase() !== "glidernet.org";
  } catch {
    return true;
  }
}

export function externalLinkAttrs(href) {
  return isExternalHref(href)
    ? { target: "_blank", rel: "noopener noreferrer" }
    : {};
}

export function rehypeExternalLinks() {
  return (tree) => {
    visit(tree);
  };
}

export function rehypeReceiverSectionRows() {
  return (tree) => {
    visitTables(tree);
  };
}

function visitTables(node) {
  if (node?.type === "element" && node.tagName === "table") {
    mergeSectionRows(node);
  }
  for (const child of node?.children || []) visitTables(child);
}

function cellText(cell) {
  let text = "";
  const walk = (node) => {
    if (node?.type === "text") text += node.value || "";
    for (const child of node?.children || []) walk(child);
  };
  walk(cell);
  return text.replace(/\s+/g, " ").trim();
}

function cellHasMediaOrLink(cell) {
  let found = false;
  const walk = (node) => {
    if (node?.type === "element" && (node.tagName === "a" || node.tagName === "img")) found = true;
    for (const child of node?.children || []) walk(child);
  };
  walk(cell);
  return found;
}

function mergeSectionRows(table) {
  const rows = [];
  const collect = (node) => {
    if (node?.type === "element" && node.tagName === "tr") rows.push(node);
    for (const child of node?.children || []) collect(child);
  };
  collect(table);

  for (const row of rows) {
    const cells = (row.children || []).filter(
      (child) => child.type === "element" && (child.tagName === "td" || child.tagName === "th"),
    );
    if (cells.length < 2) continue;
    if (cells.every((cell) => cell.tagName === "th")) continue;
    const filled = cells.filter((cell) => cellText(cell));
    if (filled.length !== 1) continue;
    const labelCell = filled[0];
    if (cellHasMediaOrLink(labelCell)) continue;

    row.properties = { ...(row.properties || {}), className: ["receiver-section"] };
    labelCell.tagName = "th";
    labelCell.properties = {
      ...(labelCell.properties || {}),
      colSpan: cells.length,
      scope: "colgroup",
      className: ["receiver-section-label"],
    };
    row.children = [labelCell];
  }
}

function visit(node) {
  if (node?.type === "element" && node.tagName === "a") {
    const href = node.properties?.href;
    if (isExternalHref(href)) {
      node.properties.target = "_blank";
      node.properties.rel = "noopener noreferrer";
    }
  }
  for (const child of node?.children || []) visit(child);
}

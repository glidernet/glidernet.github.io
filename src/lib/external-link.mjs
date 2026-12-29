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

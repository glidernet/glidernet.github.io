import { readdir, readFile, stat } from "node:fs/promises";
import path from "node:path";

const dist = path.resolve("dist");

async function walk(dir) {
  const out = [];
  for (const name of await readdir(dir)) {
    const full = path.join(dir, name);
    const info = await stat(full);
    if (info.isDirectory()) out.push(...(await walk(full)));
    else out.push(full);
  }
  return out;
}

function routeFromFile(file) {
  let rel = path.relative(dist, file).replaceAll("\\", "/");
  if (rel.endsWith("index.html")) rel = rel.slice(0, -"index.html".length);
  else if (rel.endsWith(".html")) rel = rel.slice(0, -".html".length) + "/";
  if (!rel.startsWith("/")) rel = "/" + rel;
  if (!rel.endsWith("/") && !path.extname(rel)) rel += "/";
  return rel;
}

const files = await walk(dist);
const htmlFiles = files.filter((f) => f.endsWith(".html"));
const routes = new Set(htmlFiles.map(routeFromFile));
const publicFiles = new Set(
  files.map((f) => "/" + path.relative(dist, f).replaceAll("\\", "/")),
);

const problems = [];
const banned = [/www\.glidernet\.org/i, /\bMatrix\b/, /matrix\.org/i, /matrix\.to/i, /\bIRC\b/, /libera\.chat/i, /freenode/i, /webchat/i, /wiki\.glidernet\.org/i, /ognproject\.wdfiles\.com/i, /\/live-and-apps\//, /\/apps\/using-live-data\//, /http:\/\/ddb\.glidernet\.org/i, /ogn\.cloud/i];

for (const file of htmlFiles) {
  const html = await readFile(file, "utf8");
  const route = routeFromFile(file);
  for (const re of banned) {
    if (re.test(html)) problems.push(`${route} contains ${re}`);
  }
  const hrefs = [...html.matchAll(/\b(?:href|src)="([^"]+)"/g)].map((m) => m[1]);
  for (const href of hrefs) {
    if (!href.startsWith("/") || href.startsWith("//")) continue;
    const clean = href.split("#")[0].split("?")[0];
    if (!clean || clean === "/") continue;
    if (clean.startsWith("/pagefind/")) continue;
    const asRoute = clean.endsWith("/") ? clean : clean + "/";
    if (routes.has(asRoute) || publicFiles.has(clean) || publicFiles.has(clean.replace(/\/$/, ""))) continue;
    problems.push(`${route} broken internal link ${href}`);
  }
}

const required = [
  "/",
  "/about/",
  "/apps/",
  "/apps/APRSDroid/",
  "/apps/OGNLive/",
  "/apps/competitions/",
  "/pilots/",
  "/ground-stations/",
  "/ground-stations/receivers/france/",
  "/developers/",
  "/developers/using-ogn-data/",
  "/contribute/",
  "/ogn-data-usage/",
];
for (const route of required) {
  if (!routes.has(route)) problems.push(`missing required route ${route}`);
}

if (!publicFiles.has("/CNAME")) problems.push("CNAME missing from dist");
if (!publicFiles.has("/pagefind/pagefind.js")) problems.push("Pagefind index missing");

if (problems.length) {
  console.error(problems.join("\n"));
  process.exit(1);
}
console.log(`Checked ${htmlFiles.length} HTML pages, ${routes.size} routes, no banned strings or broken internal links.`);

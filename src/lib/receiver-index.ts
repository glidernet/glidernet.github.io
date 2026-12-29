import { readdir, readFile } from "node:fs/promises";
import path from "node:path";

export interface ReceiverHit {
  country: string;
  countryPath: string;
  name: string;
  location: string;
  contact: string;
  statusSrc: string;
  rangeStation: string;
}

const COUNTRY_TITLES: Record<string, string> = {
  argentina: "Argentina",
  australia: "Australia",
  austria: "Austria",
  belgium: "Belgium",
  canada: "Canada",
  chile: "Chile",
  "czech-republic": "Czech Republic",
  denmark: "Denmark",
  estonia: "Estonia",
  finland: "Finland",
  france: "France",
  germany: "Germany",
  hungary: "Hungary",
  iceland: "Iceland",
  india: "India",
  indonesia: "Indonesia",
  israel: "Israel",
  italy: "Italy",
  lithuania: "Lithuania",
  namibia: "Namibia",
  "new-zealand": "New Zealand",
  norway: "Norway",
  poland: "Poland",
  portugal: "Portugal",
  romania: "Romania",
  russia: "Russia",
  serbia: "Serbia",
  slovakia: "Slovakia",
  slovenia: "Slovenia",
  "south-africa": "South Africa",
  spain: "Spain",
  sweden: "Sweden",
  switzerland: "Switzerland",
  "the-netherlands": "The Netherlands",
  uk: "United Kingdom",
  "united-states": "United States",
};

function stripMd(value: string) {
  return value
    .replace(/<[^>]+>/g, " ")
    .replace(/!\[[^\]]*\]\([^)]+\)/g, " ")
    .replace(/\[([^\]]+)\]\([^)]+\)/g, "$1")
    .replace(/[*_`]/g, "")
    .replace(/\s+/g, " ")
    .trim();
}

export async function loadReceiverIndex(): Promise<ReceiverHit[]> {
  const dir = path.resolve("src/content/pages/ground-stations/receivers");
  const files = (await readdir(dir)).filter((name) => name.endsWith(".md"));
  const hits: ReceiverHit[] = [];
  const seen = new Set<string>();

  for (const file of files) {
    const slug = file.replace(/\.md$/, "");
    const country = COUNTRY_TITLES[slug] || slug;
    const countryPath = `/ground-stations/receivers/${slug}/`;
    const text = await readFile(path.join(dir, file), "utf8");
    for (const line of text.split("\n")) {
      if (!line.startsWith("|")) continue;
      const cells = line.split("|").slice(1, -1).map((cell) => cell.trim());
      if (cells.length < 6) continue;
      const nameCell = cells[1] || "";
      const link = nameCell.match(/\[([^\]]+)\]\(/);
      if (!link) continue;
      const key = `${countryPath}#${link[1]}`;
      if (seen.has(key)) continue;
      seen.add(key);
      const statusSrc = line.match(/src="([^"]+)"/)?.[1] || "";
      const rangeStation =
        line.match(/https:\/\/range\.onglide\.com\/\?station=([^&#,\s)]+)/)?.[1] ||
        nameCell.match(/[?&]station=([^&#,\s)]+)/)?.[1] ||
        nameCell.match(/#([^,#)\s]+)/)?.[1] ||
        statusSrc.match(/[?&]station=([^&#]+)/)?.[1] ||
        link[1];
      hits.push({
        country,
        countryPath,
        name: link[1],
        location: stripMd(cells[2] || ""),
        contact: stripMd(cells[5] || ""),
        statusSrc,
        rangeStation,
      });
    }
  }

  return hits;
}

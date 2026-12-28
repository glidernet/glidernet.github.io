#!/usr/bin/env python3
"""Migrate approved wiki.glidernet.org pages into Astro content collections."""

from __future__ import annotations

import json
import os
import re
import shutil
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path("/workspace")
EXTRACT = Path("/tmp/ogn-wiki-extract")
INVENTORY = EXTRACT / "inventory.json"
MD_DIR = EXTRACT / "md"
FILES_DIR = EXTRACT / "files" / "ognproject.wdfiles.com"
CONTENT_DIR = ROOT / "src" / "content" / "pages"
PUBLIC_WIKI = ROOT / "public" / "images" / "wiki"
PUBLIC_LOGOS = ROOT / "public" / "images" / "logos"
MANIFEST = ROOT / "src" / "data" / "pages.json"

DROP_ONLY = True

ROUTE_PREFIX = [
    ("/docs/ground-stations", "/ground-stations"),
    ("/docs/developers", "/developers"),
    ("/docs/trackers", "/pilots/trackers"),
    ("/docs/faq", "/about/faq"),
    ("/live-tracking", "/live-and-apps"),
    ("/community/ideas", "/about/ideas"),
]

# Keep pages whose inventory target is a section root get a dedicated reading URL
# so the section index can stay a clean card list.
KEEP_ROUTE_OVERRIDES = {
    "start": "/",
    "ogn-receiver-installation": "/ground-stations/installation/",
    "dev": "/developers/overview/",
    "ogn-tracker": "/pilots/trackers/",
    "list-of-receivers": "/ground-stations/receivers/",
}

SLUG_ALIASES = {
    "radio_stuff": "radio-stuff",
    "receiver_naming_convention": "receiver-naming-convention",
    "wiki:ogn-gateway-java": "dev-java:ogn-gateway-java",
    "wiki:ogn-gateway-web": "dev-java:ogn-gateway-web",
    "wiki:ogn-java": "dev-java",
    "main:contact": "contact",
    "OgnDemoAircraftBeaconsClient-output": "ogndemoaircraftbeaconsclient-output",
    "OgnDemoAircraftBeaconsClient2-output": "ogndemoaircraftbeaconsclient2-output",
    "OgnDemoReceiverBeaconsClient-output": "ogndemoreceiverbeaconsclient-output",
    "ogn-receiver-installation-member-tutorials": "ogn-receiver-installation-member-tutorials",
}

COUNTRY_TITLES = {
    "argentina": "Argentina",
    "australia": "Australia",
    "austria": "Austria",
    "belgium": "Belgium",
    "canada": "Canada",
    "chile": "Chile",
    "czech-republic": "Czech Republic",
    "denmark": "Denmark",
    "estonia": "Estonia",
    "finland": "Finland",
    "france": "France",
    "germany": "Germany",
    "hungary": "Hungary",
    "iceland": "Iceland",
    "india": "India",
    "indonesia": "Indonesia",
    "israel": "Israel",
    "italy": "Italy",
    "lithuania": "Lithuania",
    "namibia": "Namibia",
    "new-zealand": "New Zealand",
    "norway": "Norway",
    "poland": "Poland",
    "portugal": "Portugal",
    "romania": "Romania",
    "russia": "Russia",
    "serbia": "Serbia",
    "slovakia": "Slovakia",
    "slovenia": "Slovenia",
    "south-africa": "South Africa",
    "spain": "Spain",
    "sweden": "Sweden",
    "switzerland": "Switzerland",
    "the-netherlands": "The Netherlands",
    "uk": "United Kingdom",
    "united-states": "United States",
}

SECTION_LABELS = {
    "about": "About",
    "live-and-apps": "Live & Apps",
    "pilots": "Pilots",
    "ground-stations": "Ground Stations",
    "developers": "Developers",
    "contact": "Contact",
    "contribute": "Contribute",
    "ogn-data-usage": "Data usage",
    "terms": "Terms",
    "privacy": "Privacy",
}


def remap_path(path: str) -> str:
    if not path:
        return "/"
    hash_part = ""
    if "#" in path:
        path, frag = path.split("#", 1)
        hash_part = "#" + frag
    path = path.strip() or "/"
    if not path.startswith("/"):
        path = "/" + path
    if path != "/" and not path.endswith("/"):
        path += "/"
    for old, new in ROUTE_PREFIX:
        if path == old + "/" or path.startswith(old + "/"):
            path = new + path[len(old) :]
            break
    if path != "/" and not path.endswith("/"):
        path += "/"
    return path + hash_part


def file_for_route(route: str) -> Path:
    route = route.split("#")[0]
    if route == "/":
        return CONTENT_DIR / "index.md"
    rel = route.strip("/")
    return CONTENT_DIR / f"{rel}.md"


def yaml_escape(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def section_of(route: str) -> str:
    route = route.split("#")[0]
    if route in ("/", "/about/") or route.startswith("/about/") or route in (
        "/contact/",
        "/terms/",
        "/privacy/",
        "/about/ideas/",
    ):
        if route.startswith("/about/ideas"):
            return "about"
        if route in ("/contact/", "/terms/", "/privacy/"):
            return "about"
        return "about"
    if route.startswith("/live-and-apps"):
        return "live-and-apps"
    if route.startswith("/pilots"):
        return "pilots"
    if route.startswith("/ground-stations"):
        return "ground-stations"
    if route.startswith("/developers"):
        return "developers"
    if route.startswith("/contribute"):
        return "contribute"
    return "about"


def breadcrumb_for(route: str, title: str) -> list[dict]:
    route = route.split("#")[0]
    crumbs = [{"label": "Home", "href": "/"}]
    if route == "/":
        return crumbs
    parts = [p for p in route.strip("/").split("/") if p]
    acc = ""
    for i, part in enumerate(parts):
        acc += "/" + part
        href = acc + "/"
        if i == len(parts) - 1:
            label = title
        elif part in COUNTRY_TITLES:
            label = COUNTRY_TITLES[part]
        elif part == "receivers":
            label = "Receiver Lists"
        elif part == "the-netherlands":
            label = "The Netherlands"
        else:
            label = SECTION_LABELS.get(part, part.replace("-", " ").title())
        crumbs.append({"label": label, "href": href})
    return crumbs


def copy_assets() -> dict[str, str]:
    """Copy wiki files locally. Return map of lowercase filename -> public URL."""
    if PUBLIC_WIKI.exists():
        shutil.rmtree(PUBLIC_WIKI)
    PUBLIC_WIKI.mkdir(parents=True, exist_ok=True)
    PUBLIC_LOGOS.mkdir(parents=True, exist_ok=True)
    name_map: dict[str, str] = {}
    if FILES_DIR.exists():
        for src in FILES_DIR.rglob("*"):
            if not src.is_file():
                continue
            rel = src.relative_to(FILES_DIR)
            dest = PUBLIC_WIKI / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest)
            public = "/images/wiki/" + "/".join(rel.parts)
            name_map[src.name.lower()] = public
            name_map[unquote(src.name).lower()] = public
    logos_src = FILES_DIR / "logos"
    if logos_src.exists():
        for src in logos_src.iterdir():
            if src.is_file():
                shutil.copy2(src, PUBLIC_LOGOS / src.name)
    fav_src = FILES_DIR / "logos"
    public_root = ROOT / "public"
    for name in ("ogn-favicon-128x128.png", "ogn-favicon-64x64.png", "ogn-logo-256x256.png"):
        src = fav_src / name
        if src.exists():
            shutil.copy2(src, public_root / name)
    arch = EXTRACT / "files" / "ognproject.wdfiles.com" / "start" / "OGN_Arch.png"
    if not arch.exists():
        arch = ROOT / "OGN_Arch.png"
    if arch.exists():
        shutil.copy2(arch, public_root / "images" / "OGN_Arch.png")
        dest = PUBLIC_WIKI / "start" / "OGN_Arch.png"
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(arch, dest)
    return name_map


def local_wiki_file(url: str, name_map: dict[str, str]) -> str | None:
    parsed = urlparse(url)
    path = unquote(parsed.path)
    # local--files/<page>/<file> or local--resized-images/<page>/<file>/medium.jpg
    m = re.search(r"local--(?:files|resized-images)/([^/]+)/([^/]+)", path)
    if m:
        page, filename = m.group(1), m.group(2)
        candidate = PUBLIC_WIKI / page / filename
        if candidate.exists():
            return f"/images/wiki/{page}/{filename}"
        # try original filename without resize suffix already handled
        if filename.lower() in name_map:
            return name_map[filename.lower()]
    filename = Path(path).name
    if filename.lower() in name_map:
        return name_map[filename.lower()]
    # search by filename anywhere
    matches = list(PUBLIC_WIKI.rglob(filename))
    if matches:
        rel = matches[0].relative_to(PUBLIC_WIKI)
        return "/images/wiki/" + "/".join(rel.parts)
    return None


def strip_wiki_chrome(text: str) -> str:
    lines = text.splitlines()
    out = []
    i = 0
    # drop title + Source + Last edited
    if lines and lines[0].startswith("# "):
        i = 1
        while i < len(lines) and lines[i].strip() == "":
            i += 1
        if i < len(lines) and lines[i].startswith("Source:"):
            i += 1
        if i < len(lines) and lines[i].startswith("Last edited:"):
            i += 1
    while i < len(lines):
        line = lines[i]
        # Wikidot TOC tables
        if "Fold](javascript:;)" in line or "Unfold](javascript:;)" in line:
            i += 1
            continue
        if line.strip() in {"|  |", "| --- |", "|---|"}:
            # skip empty TOC wrapper rows if nearby javascript
            window = "\n".join(lines[max(0, i - 2) : i + 3])
            if "javascript:;" in window or "Table of Contents" in window:
                i += 1
                continue
        if "Table of Contents" in line and "javascript" in "".join(lines[max(0, i - 3) : i + 1]):
            i += 1
            continue
        out.append(line)
        i += 1
    text = "\n".join(out)
    text = re.sub(r"\[Fold\]\(javascript:;\)|\[Unfold\]\(javascript:;\)", "", text)
    text = re.sub(r"\[\+ Custom your link to the Live\]\(javascript:;\)", "", text)
    text = re.sub(r"\[- Hide\]\(javascript:;\)", "", text)
    text = re.sub(r"\(javascript:;\)", "", text)
    return text.strip() + "\n"


def remove_matrix(text: str) -> str:
    # Drop Matrix and IRC chat sections, links, and leftover mentions.
    text = re.sub(r"# Chat room: \[Matrix\]\([^)]+\) and IRC\n+", "", text)
    text = re.sub(r"# IRC chat\n+", "", text)
    text = re.sub(
        r"You can access the glidernet chat room by Matrix or IRC[^\n]*\n+",
        "",
        text,
    )
    text = re.sub(
        r"You can access the glidernet IRC chat room[^\n]*\n+",
        "",
        text,
    )
    text = re.sub(r"Matrix room:[^\n]*\n+", "", text)
    text = re.sub(r"IRC:\s*\n+", "", text)
    text = re.sub(r"Server: irc\.libera\.chat[^\n]*\n+", "", text)
    text = re.sub(r"Channel: #glidernet[^\n]*\n+", "", text)
    text = re.sub(r"Port: 6697[^\n]*\n+", "", text)
    text = re.sub(r"Webchat:[^\n]*\n+", "", text)
    text = re.sub(r"\[Matrix\]\([^)]+\)", "", text)
    text = re.sub(r"https?://matrix\.to/[^\s)]+", "", text)
    text = re.sub(r"https?://(?:www\.)?matrix\.org[^\s)]*", "", text)
    text = re.sub(r"https?://(?:web\.)?libera\.chat[^\s)]*", "", text)
    text = re.sub(r"#glidernet:hacklab\.fi", "", text)
    text = re.sub(r"\bMatrix\b", "", text)
    text = re.sub(r"\bIRC\b", "", text)
    return text


def decode_obfuscated_email(text: str) -> str:
    # Wikidot reverses the address and writes @ as |, often duplicated after #.
    # moc.mralf|ofni#moc.mralf|ofni -> info@flarm.com
    def repl(match: re.Match) -> str:
        half = match.group(0).split("#", 1)[0]
        return half[::-1].replace("|", "@")

    return re.sub(
        r"[A-Za-z0-9._%+-]+\|[A-Za-z0-9._%+-]+#[A-Za-z0-9._%+-]+\|[A-Za-z0-9._%+-]+",
        repl,
        text,
    )


def rewrite_images(text: str, name_map: dict[str, str]) -> str:
    def img_repl(match: re.Match) -> str:
        alt, url = match.group(1), match.group(2)
        if "ognproject.wdfiles.com" in url or url.startswith("/local--"):
            local = local_wiki_file(url if url.startswith("http") else "https://ognproject.wdfiles.com" + url, name_map)
            if local:
                return f"![{alt}]({local})"
            label = alt or Path(unquote(urlparse(url).path)).name or "image"
            return f"*{label} (image from the retired wiki is not in the local backup)*"
        return match.group(0)

    def link_repl(match: re.Match) -> str:
        label, url = match.group(1), match.group(2)
        if "ognproject.wdfiles.com" in url or url.startswith("/local--"):
            local = local_wiki_file(url if url.startswith("http") else "https://ognproject.wdfiles.com" + url, name_map)
            if local:
                return f"[{label}]({local})"
            return label
        return match.group(0)

    text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", img_repl, text)
    text = re.sub(r"(?<!!)\[([^\]]*)\]\(([^)]+)\)", link_repl, text)
    # bare wdfiles URLs
    def bare(match: re.Match) -> str:
        url = match.group(0)
        local = local_wiki_file(url, name_map)
        return local or ""

    text = re.sub(r"https?://ognproject\.wdfiles\.com/[^\s)>\]]+", bare, text)
    return text


def rewrite_links(text: str, slug_to_route: dict[str, str]) -> str:
    def resolve_slug(raw: str) -> str | None:
        slug = raw.strip("/")
        slug = unquote(slug)
        slug = SLUG_ALIASES.get(slug, slug)
        slug = SLUG_ALIASES.get(slug.lower(), slug)
        if slug in slug_to_route:
            return slug_to_route[slug]
        # case-insensitive
        for key, route in slug_to_route.items():
            if key.lower() == slug.lower():
                return route
        return None

    def repl_md(match: re.Match) -> str:
        label, url = match.group(1), match.group(2)
        original = url
        frag = ""
        if "#" in url:
            url, frag = url.split("#", 1)
            frag = "#" + frag
        url = url.strip()
        if url.startswith("mailto:") or url.startswith("http://") or url.startswith("https://"):
            if "wiki.glidernet.org" in url:
                parsed = urlparse(url)
                slug = parsed.path.strip("/")
                route = resolve_slug(slug) if slug else "/"
                if route:
                    return f"[{label}]({route.split('#')[0]}{frag or (('#' + parsed.fragment) if parsed.fragment else '')})"
                return label
            url = url.replace("https://www.glidernet.org", "https://glidernet.org")
            url = url.replace("http://www.glidernet.org", "https://glidernet.org")
            return f"[{label}]({url}{frag})"
        if url.startswith("/local--"):
            return match.group(0)
        if url.startswith("/"):
            slug = url.strip("/")
            # availability.php leftovers
            if slug.startswith("availability.php"):
                return label
            route = resolve_slug(slug)
            if route:
                return f"[{label}]({route.split('#')[0]}{frag})"
            # dropped wiki pages: keep label only
            return label
        if url.startswith("availability.php"):
            station = ""
            m = re.search(r"station=([^&\s]+)", original)
            if m:
                station = m.group(1)
                return f"[{station} range](http://ognrange.glidernet.org/#{station})"
            return label
        return match.group(0)

    text = re.sub(r"(?<!!)\[([^\]]*)\]\(([^)]+)\)", repl_md, text)
    text = text.replace("https://www.glidernet.org", "https://glidernet.org")
    text = text.replace("http://www.glidernet.org", "https://glidernet.org")
    text = text.replace("www.glidernet.org", "glidernet.org")
    # leftover wiki host
    text = re.sub(r"https?://wiki\.glidernet\.org(/[^\s)>\]]*)?", lambda m: resolve_slug((m.group(1) or "/").strip("/")) or "https://glidernet.org/", text)
    # bare availability.php
    text = re.sub(
        r"(?<!\()availability\.php\?station=([A-Za-z0-9_-]+)",
        r"[range](http://ognrange.glidernet.org/#\1)",
        text,
    )
    return text


def clean_page(text: str, name_map: dict[str, str], slug_to_route: dict[str, str]) -> str:
    text = strip_wiki_chrome(text)
    text = decode_obfuscated_email(text)
    text = remove_matrix(text)
    text = rewrite_images(text, name_map)
    text = rewrite_links(text, slug_to_route)
    text = text.replace("this Wiki", "this website")
    text = text.replace("this wiki", "this website")
    text = text.replace("OGN WIKI", "OGN website")
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def load_md(slug: str, rec: dict) -> str:
    candidates = [
        MD_DIR / f"{slug}.md",
        EXTRACT / rec.get("markdown_file", ""),
        MD_DIR / rec.get("markdown_file", "").replace("md/", ""),
    ]
    for path in candidates:
        if path and path.exists() and path.is_file():
            return path.read_text(encoding="utf-8", errors="replace")
    raise FileNotFoundError(slug)


def nicer_title(rec: dict, route: str) -> str:
    title = rec.get("title") or rec["slug"]
    if route.startswith("/ground-stations/receivers/") and route != "/ground-stations/receivers/":
        country = route.strip("/").split("/")[-1]
        if country in COUNTRY_TITLES:
            return f"{COUNTRY_TITLES[country]} receivers"
    replacements = {
        "Open Glider Network Project": rec.get("title") or "OGN",
        "List Of Receivers France": "France receivers",
    }
    if title.startswith("List Of Receivers "):
        return title.replace("List Of Receivers ", "") + " receivers"
    return replacements.get(title, title)


def write_page(route: str, title: str, body: str, extra: dict | None = None) -> None:
    extra = extra or {}
    path = file_for_route(route)
    path.parent.mkdir(parents=True, exist_ok=True)
    crumbs = breadcrumb_for(route, title)
    section = extra.get("section") or section_of(route)
    description = extra.get("description") or title
    layout = extra.get("layout") or (
        "receivers" if "/receivers/" in route and route != "/ground-stations/receivers/" else "article"
    )
    fm = [
        "---",
        f"title: {yaml_escape(title)}",
        f"description: {yaml_escape(description)}",
        f"path: {yaml_escape(route.split('#')[0])}",
        f"section: {yaml_escape(section)}",
        f"layout: {yaml_escape(layout)}",
        "breadcrumb:",
    ]
    for crumb in crumbs:
        fm.append(f"  - label: {yaml_escape(crumb['label'])}")
        fm.append(f"    href: {yaml_escape(crumb['href'])}")
    fm.append("---")
    path.write_text("\n".join(fm) + "\n\n" + body.lstrip(), encoding="utf-8")


def main() -> None:
    inventory = json.loads(INVENTORY.read_text(encoding="utf-8"))
    keep = [x for x in inventory if x["triage_action"] == "Keep & Migrate"]
    merge = [x for x in inventory if x["triage_action"] == "Merge & Simplify"]
    drop = [x for x in inventory if x["triage_action"] == "Drop / Archive"]
    assert len(keep) == 76, len(keep)
    assert len(merge) == 50, len(merge)
    assert len(drop) == 54, len(drop)

    if CONTENT_DIR.exists():
        shutil.rmtree(CONTENT_DIR)
    CONTENT_DIR.mkdir(parents=True, exist_ok=True)
    (ROOT / "src" / "data").mkdir(parents=True, exist_ok=True)

    name_map = copy_assets()

    slug_to_route: dict[str, str] = {}
    keep_routes: dict[str, str] = {}
    for rec in keep:
        slug = rec["slug"]
        if slug in KEEP_ROUTE_OVERRIDES:
            route = KEEP_ROUTE_OVERRIDES[slug]
        else:
            route = remap_path(rec["target_section"] or f"/{slug}/")
        if route != "/" and not route.endswith("/"):
            route += "/"
        keep_routes[slug] = route
        slug_to_route[slug] = route.split("#")[0]

    merge_targets: dict[str, str] = {}
    for rec in merge:
        target = remap_path(rec["target_section"])
        merge_targets[rec["slug"]] = target
        slug_to_route[rec["slug"]] = target.split("#")[0]

    # aliases
    for alias, slug in SLUG_ALIASES.items():
        if slug in slug_to_route:
            slug_to_route[alias] = slug_to_route[slug]
        elif alias in slug_to_route:
            pass
    slug_to_route["start"] = "/"
    slug_to_route[""] = "/"

    pages: dict[str, dict] = {}

    # Keep pages first
    for rec in keep:
        slug = rec["slug"]
        route = keep_routes[slug]
        if route == "/":
            # homepage is a custom Astro page; still keep a cleaned about-style source if needed
            continue
        raw = load_md(slug, rec)
        body = clean_page(raw, name_map, slug_to_route)
        title = nicer_title(rec, route)
        pages[route] = {
            "title": title,
            "description": rec.get("summary") or title,
            "body": body,
            "sources": [slug],
        }

    # Merge pages into targets
    grouped: dict[str, list] = defaultdict(list)
    for rec in merge:
        grouped[merge_targets[rec["slug"]].split("#")[0]].append(rec)

    for route, recs in grouped.items():
        chunks = []
        sources = []
        for rec in recs:
            raw = load_md(rec["slug"], rec)
            body = clean_page(raw, name_map, slug_to_route)
            heading = nicer_title(rec, route)
            chunks.append(f"## {heading}\n\n{body}")
            sources.append(rec["slug"])
        merged_body = "\n\n".join(chunks)
        if route in pages:
            pages[route]["body"] = pages[route]["body"].rstrip() + "\n\n" + merged_body
            pages[route]["sources"].extend(sources)
        else:
            title = recs[0].get("title") or route.strip("/").split("/")[-1].replace("-", " ").title()
            # friendlier titles for generated merge pages
            friendly = {
                "/developers/clients/": "Client libraries",
                "/ground-stations/installation/other-boards/": "Other board installation",
                "/ground-stations/reliability/": "Receiver reliability",
                "/live-and-apps/": "Live tracking",
                "/pilots/": "Pilots",
                "/about/faq/": "Frequently asked questions",
                "/terms/": "Terms of use",
                "/privacy/": "Privacy policy",
                "/contact/": "Contact",
            }
            pages[route] = {
                "title": friendly.get(route, title),
                "description": recs[0].get("summary") or title,
                "body": merged_body,
                "sources": sources,
            }

    # Contact page: add Google Group instructions if missing
    if "/contact/" in pages:
        extra = """
## Join the OGN Google Group

The Open Glider Network discussion group is the main place to ask questions and follow community news.

1. Open the [Open Glider Network Google Group](https://groups.google.com/forum/#!forum/openglidernetwork).
2. Sign in with a Google account, or create one if needed.
3. Choose **Ask to join group** / **Join group** and wait for approval if the group asks for it.
4. After you are a member you can read threads, search the archive, and post questions.

Please search recent threads before posting. For anything that still needs the core team, email [contact@glidernet.org](mailto:contact@glidernet.org).
"""
        if "groups.google.com/forum" not in pages["/contact/"]["body"]:
            pages["/contact/"]["body"] += "\n" + extra
        pages["/contact/"]["title"] = "Contact"

    # Write pages
    manifest = []
    for route, page in sorted(pages.items()):
        write_page(
            route,
            page["title"],
            page["body"],
            {"description": page["description"]},
        )
        manifest.append(
            {
                "path": route,
                "title": page["title"],
                "description": page["description"],
                "section": section_of(route),
                "sources": page["sources"],
            }
        )

    MANIFEST.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # leftover wiki/wdfiles/www/matrix checks on generated markdown
    problems = []
    for md in CONTENT_DIR.rglob("*.md"):
        text = md.read_text(encoding="utf-8")
        for needle in ("wiki.glidernet.org", "ognproject.wdfiles.com", "www.glidernet.org", "Matrix", "matrix.org", "matrix.to"):
            if needle.lower() in text.lower() and needle != "Matrix":
                problems.append(f"{md}: {needle}")
            elif needle == "Matrix" and re.search(r"\bMatrix\b", text):
                problems.append(f"{md}: Matrix")
    print(f"Wrote {len(pages)} content pages from {len(keep)} keep + {len(merge)} merge")
    print(f"Dropped {len(drop)} pages")
    if problems:
        print("WARNINGS:")
        for p in problems:
            print(" ", p)
    else:
        print("No leftover wiki/wdfiles/www/Matrix strings in content")


if __name__ == "__main__":
    main()

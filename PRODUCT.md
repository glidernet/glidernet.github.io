# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

The site is the public reference for the Open Glider Network. Future work treats these users equally:

- Pilots and clubs checking traffic, privacy choices, and trackers.
- Receiver hosts installing stations and keeping the country receiver lists current.
- Search-and-rescue teams looking for a missing aircraft.
- Developers reading the live feed or publishing positions to OGN.

## Product Purpose

glidernet.org is the official website of the Open Glider Network. It explains the community tracking network and points people to the live map, receiver lists, install guides, privacy choices, data usage rules, and search-and-rescue steps.

Success means both of these are true: a visitor can find that public information, and receiver hosts and developers can complete their tasks from the site without going back to the old wiki.

## Positioning

OGN is a community-run tracking network for gliders, drones, and other aircraft. Ground receivers, open protocols, and a shared live feed let people see traffic that radar often misses, including aircraft without a transponder.

## Operating Context

- Ground receivers decode FLARM and OGN tracker beacons and send reports to the OGN APRS servers.
- The Device Database records how each aircraft wants to be shown.
- Websites and apps display the live feed under the OGN data usage rules: ODbL, Device Database privacy choices, and no redistribution of data older than 24 hours.
- Search and rescue starts with civilian or military rescue services. OGN data can help locate a missing aircraft after that contact.
- The volunteer community uses the Open Glider Network Google Group and `contact@glidernet.org`.
- Anyone can propose a site correction by pull request on `glidernet/glidernet.github.io`.

## Capabilities and Constraints

- The public site is English only.
- The site is a static Astro build, published to GitHub Pages at `https://glidernet.org`.
- Migrated pages live in `src/content/pages/`. Site chrome, the apps directory, and a few landing pages live in `src/pages/`.
- Layout, theme, and other presentation choices beyond the official logo and English-only copy are not locked by this record.

## Brand Commitments

- The product name is Open Glider Network, also called OGN.
- Future work keeps the official OGN logo.
- Future work keeps the site English only.

## Evidence on Hand

- Official logo and favicons under `public/images/logos/` and the copies used by the site chrome.
- Network architecture diagram at `public/images/OGN_Arch.png`.
- Migrated wiki images under `public/images/wiki/`.
- Page copy migrated from the retiring wiki, including receiver lists, install guides, protocol notes, and the search-and-rescue page.
- Data usage rules at `src/pages/ogn-data-usage/index.astro`.
- No testimonials, customer logos, or independent benchmarks are on hand. Future work must not invent them.

## Product Principles

- Treat pilots, clubs, receiver hosts, developers, and search-and-rescue teams as equal audiences of one public reference.
- Make the live map, receiver lists, install guides, privacy choices, data rules, and search-and-rescue steps findable.
- Let receiver hosts and developers finish their tasks from the site.
- Keep the official logo and English-only copy.
- Keep site changes reviewable as pull requests.

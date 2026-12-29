---
name: Open Glider Network
description: Public briefing sheet for the Open Glider Network website
colors:
  primary: "#e52021"
  primary-deep: "#c8191a"
  paper: "#ffffff"
  surface: "#f7f8fa"
  line: "#e5e7eb"
  ink: "#030405"
  ink-2: "#111317"
  muted: "#3f4550"
  selection: "#f8d0d0"
  publish-bg: "#fff5f5"
  publish-line: "#f0b4b4"
  hover-line: "#cfd4dc"
  crumb: "#9aa1ab"
  status-green: "#2e9d4f"
  status-yellow: "#e0b000"
  status-red: "#d23b3b"
typography:
  display:
    fontFamily: "Plus Jakarta Sans, Inter, Segoe UI, sans-serif"
    fontSize: "clamp(1.8rem, 4vw, 2.45rem)"
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: "-0.025em"
  headline:
    fontFamily: "Plus Jakarta Sans, Inter, Segoe UI, sans-serif"
    fontSize: "1.4rem"
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: "-0.025em"
  title:
    fontFamily: "Plus Jakarta Sans, Inter, Segoe UI, sans-serif"
    fontSize: "1.15rem"
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: "-0.025em"
  body:
    fontFamily: "Inter, Segoe UI, Roboto, Helvetica, Arial, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.7
    letterSpacing: "normal"
  lede:
    fontFamily: "Inter, Segoe UI, Roboto, Helvetica, Arial, sans-serif"
    fontSize: "1.15rem"
    fontWeight: 400
    lineHeight: 1.7
    letterSpacing: "normal"
  label:
    fontFamily: "Inter, Segoe UI, Roboto, Helvetica, Arial, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 600
    lineHeight: 1.7
    letterSpacing: "normal"
  mono:
    fontFamily: "IBM Plex Mono, ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
    fontSize: "0.9em"
    fontWeight: 400
    lineHeight: 1.7
    letterSpacing: "normal"
rounded:
  sm: "4px"
  md: "8px"
  lg: "10px"
  xl: "12px"
  pill: "999px"
spacing:
  xs: "0.35rem"
  sm: "0.5rem"
  md: "0.85rem"
  lg: "1.1rem"
  xl: "1.5rem"
  page-bottom: "3.5rem"
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.paper}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: "0.55rem 1rem"
    height: "44px"
  button-primary-hover:
    backgroundColor: "{colors.primary-deep}"
    textColor: "{colors.paper}"
    rounded: "{rounded.md}"
  button-secondary:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: "0.55rem 1rem"
    height: "44px"
  card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink-2}"
    rounded: "{rounded.xl}"
    padding: "1rem 1.05rem"
  app-card:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink-2}"
    rounded: "{rounded.xl}"
    padding: "0.95rem 1rem"
  input:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: "0.55rem 0.75rem"
    height: "44px"
  badge:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "0.1rem 0.55rem"
  badge-publish:
    backgroundColor: "{colors.publish-bg}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "0.1rem 0.55rem"
  nav-link:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    height: "44px"
  nav-link-current:
    textColor: "{colors.primary-deep}"
    typography: "{typography.label}"
---

# Design System: Open Glider Network

## Overview

**Creative North Star: "The Public Briefing Sheet"**

The site reads like a public briefing sheet: one white page, black type, and the facts first. It is plain, readable, and operational. The official logo sits in the header and on the homepage. Everything else stays quiet so a pilot, a receiver host, a developer, or a search-and-rescue team can find the next step.

The page is a single column. Cards, filters, and notes sit on a cool gray surface with a hairline border. Controls are easy to hit: solid red for the one urgent action, clear borders on fields and secondary buttons, and a minimum 44px target. The confirmed control feel is tactile and confident. The current build expresses that through solid fills, visible borders, and large hit areas.

Depth stays mostly flat. Cards get a light lift from the gray surface against the white page. The current stylesheet uses no drop shadows.

**Key Characteristics:**
- White page, near-black type, one red accent taken from the official mark
- Single reading column, with a wider column only for receiver tables and directories
- Light theme only
- Official OGN logo used unchanged
- Hairline borders and a cool gray surface, with no drop shadows in the current build

## Colors

The palette is white paper, cool gray structure, near-black ink, and OGN Mark Red.

### Primary
- **OGN Mark Red** (#e52021): The filled SAR button, and the hover color for links.
- **Deep Mark Red** (#c8191a): Body links, the current navigation item, and the focus ring.

### Neutral
- **White Paper** (#ffffff): Page, header, footer, fields, and app cards.
- **Cool Gray Surface** (#f7f8fa): Start-here cards, filters, notes, table headers, and inline code.
- **Hairline** (#e5e7eb): Borders on cards, fields, tables, and the header.
- **Near-Black Ink** (#030405): Headings, labels, and the strongest text.
- **Body Ink** (#111317): Body copy.
- **Muted Ink** (#3f4550): Supporting text, breadcrumbs, and counts.
- **Selection Wash** (#f8d0d0): Text selection.
- **Publish Wash** (#fff5f5) and **Publish Line** (#f0b4b4): The publisher badge on apps that publish to OGN.
- **Hover Line** (#cfd4dc): Card and country-link borders on hover.
- **Crumb Mark** (#9aa1ab): Breadcrumb separators.

Receiver status uses four legend colors, separate from the brand red: green (#2e9d4f), yellow (#e0b000), red (#d23b3b), and black (#030405).

### Named Rules
**The One Red Rule.** OGN Mark Red and Deep Mark Red carry links, focus, the current page, and the SAR button. They are not a decorative wash across the page.

**The Status Color Rule.** Green, yellow, red, and black on receiver lists mean station status. They are not brand accents.

## Typography

**Display Font:** Plus Jakarta Sans (with Inter, Segoe UI, sans-serif)
**Body Font:** Inter (with Segoe UI, Roboto, Helvetica, Arial, sans-serif)
**Label/Mono Font:** IBM Plex Mono (with ui-monospace, SFMono-Regular, Menlo, Consolas, monospace)

**Character:** Headings are compact and slightly tightened. Body copy is open and easy to read on a phone or a desk.

### Hierarchy
- **Display** (700, clamp(1.8rem, 4vw, 2.45rem), 1.25): The page title. One `h1` per page.
- **Headline** (700, 1.4rem, 1.25): Section headings.
- **Title** (700, 1.15rem, 1.25): Subsections and app-card titles.
- **Body** (400, 1.0625rem, 1.7): Page copy in Body Ink.
- **Lede** (400, 1.15rem, 1.7): The opening paragraph under a page title.
- **Label** (600, 1.0625rem, 1.7): Navigation and strong control labels. Buttons use the display font at weight 700.
- **Mono** (400, 0.9em): Code samples and protocol snippets.

### Named Rules
**The One Title Rule.** Each page has one display title. Later headings step down to headline and title.

## Layout

The site is a single column. The reading column is 760px. Receiver lists, the apps directory, and other wide pages use 980px. The header and footer span up to 1120px.

The header is sticky, about 72px tall, with the logo at 52px. Page padding is 1.5rem 1.1rem 3.5rem. Anchor jumps leave 5.5rem so a heading clears the sticky header.

At 980px and above, the primary navigation sits in a row. Below that, Menu opens a stacked list. At 760px and below, tables stack into labeled blocks, and the architecture diagram scrolls sideways.

Touch targets for navigation, breadcrumbs, country links, fields, and buttons are at least 44px tall. On the wide desktop navigation, links may be 40px tall.

## Elevation & Depth

The system is mostly flat. Cards, filters, notes, and tables separate from the page with a hairline and, where the surface changes, Cool Gray Surface. That gray-on-white step is the light lift on cards. The current build uses no drop shadows. The search dialog dims the page behind it with a translucent ink backdrop.

### Named Rules
**The Flat Sheet Rule.** Resting surfaces stay flat. Separation comes from the hairline and the cool gray surface. A drop shadow is not part of the current build.

## Shapes

Corners are gently rounded. Buttons, fields, country links, and code blocks use 8px. Notes, contents lists, and stacked table rows use 10px. Cards, filters, dialogs, and app cards use 12px. Inline code uses 4px. Badges and status swatches are pills.

Borders are 1px hairlines. The logo has no border and no background plate.

## Components

Controls are tactile and confident: solid fills, clear borders, and large hit areas. Focus is a 2px Deep Mark Red outline, offset by 3px.

### Buttons
- **Shape:** Gently rounded corners (8px), minimum height 44px, padding 0.55rem 1rem, display font at weight 700.
- **Primary:** OGN Mark Red fill, white label. The header SAR button is the primary action.
- **Hover:** Primary hover uses Deep Mark Red and keeps the white label.
- **Secondary:** White fill, Near-Black Ink label, hairline border. Used for Search, Menu, and secondary page actions.

### Chips
- **Style:** Pill badge, hairline border, Cool Gray Surface, weight 600, 0.82rem.
- **Publish:** Publish Wash fill and Publish Line border, for apps that publish to OGN.

### Cards / Containers
- **Corner Style:** 12px on start-here cards, app cards, filters, and the search dialog.
- **Background:** Start-here cards and filters use Cool Gray Surface. App cards use White Paper.
- **Shadow Strategy:** No drop shadow. The gray surface is the lift.
- **Border:** 1px Hairline. Hover darkens the border to Hover Line.
- **Internal Padding:** About 1rem 1.05rem on start-here cards, 0.95rem 1rem on app cards.

### Inputs / Fields
- **Style:** White fill, hairline border, 8px corners, minimum height 44px, body type.
- **Focus:** The global 2px Deep Mark Red outline.
- **Labels:** Visible, weight 700, Near-Black Ink, above the field.

### Navigation
- **Style:** Sticky white header, hairline underneath, logo on the left, Search and the red SAR button on the right.
- **Default:** Near-Black Ink, weight 600, no underline.
- **Current:** Deep Mark Red with an underline.
- **Mobile:** Below 980px, Menu opens a stacked list under the header. Search and SAR stay in the header.

### Receiver status
Country lists show a 40px status image and a legend of green, yellow, red, and black swatches. Section rows such as AIRFIELDS are full-width muted labels.

## Do's and Don'ts

### Do:
- **Do** keep the official OGN logo unchanged in the header and on the homepage.
- **Do** keep the site light only, on White Paper, with Near-Black Ink type.
- **Do** use OGN Mark Red for the SAR button, and Deep Mark Red for links, focus, and the current page.
- **Do** keep reading pages in the 760px column, and use the 980px column for receiver tables and directories.
- **Do** keep interactive targets at least 44px tall, except the wide desktop navigation.
- **Do** separate cards and filters with a hairline and Cool Gray Surface.

### Don't:
- **Don't** recolor, redraw, or place the official logo on a decorative plate.
- **Don't** add a dark theme.
- **Don't** use receiver status colors as brand decoration.
- **Don't** add drop shadows to the current flat sheet.
- **Don't** turn the page into a multi-column layout with sidebars.

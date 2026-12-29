---
title: "SAR - Search And Rescue"
description: "What to do when an aircraft is missing, and how OGN helps SAR."
path: "/search-and-rescue/"
section: "search-and-rescue"
layout: "article"
breadcrumb:
  - label: "Home"
    href: "/"
  - label: "Search and Rescue"
    href: "/search-and-rescue/"
---

## What to do in case of missing aircraft?

- **As soon as you suspect an aircraft is missing: contact civilian or military search and rescue services (RCC) immediately**
- Contact FLARM according to the [Flarm SAR protocol](https://www.flarm.com/wp-content/uploads/2024/04/SAR_Text.pdf)
- Check on <https://live.glidernet.org/#o=1&w=0> if you can locate the missing glider. Show offline aircraft, and see the [OGN Live guide](/apps/OGNLive/) for the map options. If you find the glider you can right click on the label to load its trace of the day.
- KTrax SAR page for locating missing gliders (data kept for 24 hours): <https://ktrax.kisstech.ch/ktrax/?mode=sar>
- Send an e-mail to [contact@glidernet.org](mailto:contact@glidernet.org) + [info@flarm.com](mailto:info@flarm.com) with max. information: glider registration, FLARM radio ID, takeoff airport, takeoff hour (please specify if local or UTC)
- As soon as possible send to [info@flarm.com](mailto:info@flarm.com) as many IGC files as you can get, coming from FLARMs of gliders which have flown in the same area as the missing glider (the same day)
- If the missing glider was equipped with a transponder check on <http://flightradar24.com/> if you can locate it.
- If a missing pilot was equipped with a SPOT device (or similar) try to find its reference
- Check if the missing glider was tracked on [Skylines](https://skylines.aero/tracking/), [Livetrack24](http://www.livetrack24.com/), …
- If possible, try to send a working FLARM device with a rescue helicopter. If by any chance, the missing plane's FLARM is still operating it can be detected in that way.

## Using OGN FlightBook to find a possibly missing flight

OGN FlightBook can be useful when you do not know the tracker ID or when the aircraft is not registered in the OGN device database.

If you know the takeoff airfield and approximate takeoff time, open:

```
https://flightbook.glidernet.org/
```

Then search the flightbook for the correct date, takeoff airfield and time window. Look at all aircraft which departed around the expected time, including unnamed or unregistered aircraft. An unregistered aircraft may not show the registration or competition number, but it can still appear as a flight detected from OGN traffic.

For each possible candidate, check:

- takeoff time and airfield,
- aircraft status: still flying, landed, or no longer received,
- whether it landed back at the departure airfield,
- last known position and last received time,
- full track, especially the direction after departure and the final part of the trace,
- receiver names near the last positions, if shown.

This is a "peek and poke" process: inspect the flights which match the approximate takeoff time and eliminate the ones which clearly landed back or flew a different route. A remaining unknown or unregistered flight with the right takeoff time and plausible route may be important for SAR.

If you find a possible match, record the exact time zone, last known position, last reception time, aircraft/device label shown by FlightBook, and a link or screenshot of the track. Pass this information to the official SAR coordinator. Be clear about the level of certainty: OGN/FlightBook data can be ambiguous, especially for unregistered devices, weak reception, duplicated IDs or aircraft flying close together.

## What to do before facing a situation like this

- Register your FLARM or OGN tracker in <https://ddb.glidernet.org/> and keep it up-to-date.
- If you don't want to be tracked, prefer setting the OGN's "I don't want this device to be tracked" rather than FLARM's (hardware) "No track" option
- Be sure you give the right person your cell phone number
- Fly with a cell phone switched On and with sufficient battery. Keep your cell phone attached to you and not to the glider (in case you have to bail out)
- If you own a SPOT device (or similar) be sure to give a reference to the right person. As with a cell phone, make sure to attach the device to yourself rather than to the glider
- When flying, announce regularly your position as well as your intentions
- Fly safe

## Known from previous SAR operations

- You need to be as fast as possible to collect/send information to maximize the chance to save your friend(s)
- It is still possible to find someone alive after a night following a glider crash. Keep hoping. Persuade rescue teams to continue searching during the night.
- Cell phone operators can help to locate a phone. Rescuers should be able to contact them.
- Primary radar can also help to give a time and location information even for glider not equipped with a transponder
- OGN keeps the data for SAR and can provide IGC files of a missing glider.
- FLARM can reconstruct missing glider's path and provide IGC file from other gliders flying in the same area
- Install, maintain and host OGN receivers to get a good coverage in your area

---
title: "Using OGN data"
description: "Connect to the OGN APRS feed, parse packets, honour DDB privacy, and follow ODbL and the 24-hour rule."
path: "/developers/using-ogn-data/"
section: "developers"
layout: "article"
breadcrumb:
  - label: "Home"
    href: "/"
  - label: "Developers"
    href: "/developers/"
  - label: "Using OGN data"
    href: "/developers/using-ogn-data/"
---

This page summarises how applications read the Open Glider Network feed. The canonical specification is [Using_OGN_Data.md](https://github.com/glidernet/ogn-aprs-protocol/blob/master/Using_OGN_Data.md) in [glidernet/ogn-aprs-protocol](https://github.com/glidernet/ogn-aprs-protocol). Feeders that send positions into OGN should follow [Publishing to OGN](/developers/publishing-to-ogn/).

## Connecting to the feed

The feed is on `aprs.glidernet.org`. Resolve that name on every connect; DNS round robin can return a different server each time.

- Port **14580** is the filtered feed. Put a filter on the login line, for example `r/lat/lon/dist` or `a/latN/lonW/latS/lonE`.
- Port **10152** is the full unfiltered feed.

A read-only consumer logs in with `pass -1`:

```
user MYCALL pass -1 vers MySoftware 1.0 filter r/46.50/6.70/100
```

The server then sends APRS sentences and `#` comment keepalives. Send a `#` keepalive about every 10 minutes. If the stream goes silent for about a minute, resolve `aprs.glidernet.org` again and reconnect with backoff.

A small app can let each client connect directly. As a multi-user app grows toward about 100 simultaneous users, a central proxy that holds one APRS connection is recommended, and above that scale it is required.

## Parsing messages

Use an established parser such as [python-ogn-client](https://github.com/glidernet/python-ogn-client). The TOCALL names the source; the list is in [tocalls.txt](https://github.com/glidernet/ogn-aprs-protocol/blob/master/tocalls.txt).

```
ICA3836BC>OGFLR,qAS,LFLE:/100956h4533.58N/00558.45E'000/000/A=000964 !W85! id053836BC +020fpm +0.0rot 32.5dB 0e +7.5kHz gps1x2
```

- `!Wxy!` adds a third decimal minute of latitude (`x`) and longitude (`y`).
- A path that carries `RELAY*` is a radio-relayed message. The source callsign is still the originating aircraft.
- Match duplicate reports on `(address_type, address)`.
- Build tracks from the `HHMMSS` measurement time, not arrival time.

## Device Database and privacy

Download the DDB from [ddb.glidernet.org/download](https://ddb.glidernet.org/download/) no more often than every 30 minutes, and refresh it at least within 24 hours.

Honour both DDB flags (`tracked`, `identified`) and beacon flags (`no-track`, `stealth`). The stricter source wins.

- No tracking: do not display, log, or redistribute the aircraft.
- No identification: show type, position, altitude, and track only.
- Absent from the DDB: show the aircraft anonymously.

## Licensing, 24-hour rule, and safety

The live feed is licensed under [ODbL](https://opendatacommons.org/licenses/odbl/summary/). The full site rules are on [OGN data usage](/ogn-data-usage/):

- Data provided by OGN are under the ODbL licence.
- When you re-distribute OGN data, you must follow DDB tracking privacy choices.
- You do not re-distribute OGN data older than 24 hours.

The Device Database is licensed under ODC-BY. Attribute the data to the Open Glider Network. OGN data is for information and situational awareness only. It is not certified for collision avoidance, navigation, or air traffic control.

## Migrated wiki notes

The notes below come from the retired wiki page on subscribing to OGN data. Prefer the protocol repository when the two differ.

OGN redistributes aircraft position data using APRS. Clients can connect to the APRS servers directly, or read aggregated data from gateway services.

The APRS servers are available at `aprs.glidernet.org`, port 14580 for server-side filters. See [APRS interaction examples](/developers/aprs-examples/) if you plan to code the APRS dialog directly. OGN extends APRS comment fields; that extension is described on [OGN-flavoured APRS](/developers/aprs-protocol/).

Gateway examples mentioned on the wiki include [live.glidernet.org](https://live.glidernet.org) and community gateways such as [ogn-gateway-java](/developers/clients/). Device descriptors are available from [ddb.glidernet.org/download](https://ddb.glidernet.org/download/).

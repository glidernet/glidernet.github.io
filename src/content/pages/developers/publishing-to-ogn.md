---
title: "Publishing to OGN"
description: "How feeders send positions to OGN with qOR, measurement timestamps, and the test network."
path: "/developers/publishing-to-ogn/"
section: "developers"
layout: "article"
breadcrumb:
  - label: "Home"
    href: "/"
  - label: "Developers"
    href: "/developers/"
  - label: "Publishing to OGN"
    href: "/developers/publishing-to-ogn/"
---

This page summarises how a feeder publishes aircraft positions to OGN. The canonical specification is [Publishing_to_OGN.md](https://github.com/glidernet/ogn-aprs-protocol/blob/master/Publishing_to_OGN.md) in [glidernet/ogn-aprs-protocol](https://github.com/glidernet/ogn-aprs-protocol). Write the protocol in that repository, exercise it on the test network, and only then send it to production.

## Two designs

A tracker can open its own APRS connection, or send positions to the feeder's server, which then forwards them. The preferred design is one server connection that applies the publishing rules. Direct connections are fine for a small setup. Above roughly 100 simultaneous devices, a central server or proxy is required.

## Describe the protocol

A new feeder documents its APRS-IS login, TOCALL, source callsign, software name and version, timestamp rule, and extra fields. Add the TOCALL to [tocalls.txt](https://github.com/glidernet/ogn-aprs-protocol/blob/master/tocalls.txt). Ask for the APRS password by email at [contact@glidernet.org](mailto:contact@glidernet.org).

## Send `qOR`

Each position is one APRS sentence whose path ends at `qOR`. Do not put the login name after `qOR`. The server rewrites `qOR` and appends the login, so clients later see `qAR,MYNAME` or `qAS,MYNAME`.

What the feeder sends:

```
ABC123456>OGNxxx,qOR:/153158h4338.04N/00510.74E'039/000/A=000498 !W85! id07123456 +000fpm +0.0rot
```

What a client receives:

```
ABC123456>OGNxxx,qAR,MYNAME:/153158h4338.04N/00510.74E'039/000/A=000498 !W85! id07123456 +000fpm +0.0rot
```

When a receiver forwards a relayed message, the path carries `RELAY*` before `qOR`.

## Timestamp of the position

The `HHMMSS` field is the UTC measurement time of that fix. Copy the tracker time through unchanged. Do not stamp the sentence with the time the feeder received or sent it. A late position is welcome if the measurement time is still within 24 hours.

## Test network, then production

Both networks use `aprs.glidernet.org`. The test network uses every production port plus 1000. A feeder that publishes on port **14580** uses port **15580** on the test network.

| Network | Host | Port |
| --- | --- | --- |
| Production | `aprs.glidernet.org` | the port you use, **14580** for a feeder |
| Test | `aprs.glidernet.org` | that port **+ 1000**, so **15580** for a feeder |

Test and synthetic data stay on the test servers. After the feeder has published real flight traffic on the test port, email [contact@glidernet.org](mailto:contact@glidernet.org) and ask OGN to validate the content.

## Privacy

A feeder that keeps OGN traffic or a local DDB copy applies the 24-hour rule. When it displays traffic, it follows Device Database privacy choices. See [OGN data usage rules](/ogn-data-usage/).

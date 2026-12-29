---
title: "OGN developers corner"
description: "Developers corner: repositories, data subscription, APIs, Docker images."
path: "/developers/overview/"
section: "developers"
layout: "article"
breadcrumb:
  - label: "Home"
    href: "/"
  - label: "Developers"
    href: "/developers/"
  - label: "OGN developers corner"
    href: "/developers/overview/"
---

This section is dedicated to developers who either work on improvements of the OGN core system or develop their own applications using OGN data. You should be able to find description of the OGN-flavour APRS beacons links to existing APIs, pointers to git repositories with OGN tracker source code etc.

## [OGN Git repository](https://github.com/glidernet)

## OGN Tracker development (software)

[ESP32 DIY OGN Tracker](/pilots/trackers/diy/esp32/#esp32-toolchain)  
[STM32 DIY OGN Tracker](/pilots/trackers/diy/stm32/)

[OGN Tracker based on Spirit1 RF module](/about/history/#the-design)

## Subscribing to OGN data

If you are building your own app and want to use OGN data - simply use one of the available APIs (OGN client libraries) or write your own.

- The [subscribe-to-ogn-data](/developers/using-ogn-data/) page describes different sources that can be used to obtain OGN data.
- The format of OGN APRS beacons is explained [here](/developers/aprs-protocol/).

## APIs in different languages

- [C++](/developers/clients/)

- [Java](/developers/clients/)

- [Perl](/developers/clients/)

- [Python](/developers/clients/)

- [Ruby](/developers/clients/)

- [PHP](/developers/clients/)

## Ready-to-use docker images

A set of ready to use ogn docker images can be found at [docker hub](https://hub.docker.com/u/ogndocker)

## Transmiting data through LoRaWAN and The Things Network ([TTN](/about/infrastructure/#ttn-interface))

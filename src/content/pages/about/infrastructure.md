---
title: "OGN Infrastructure"
description: "OGN servers, APRS server notes, and the TTN interface."
path: "/about/infrastructure/"
section: "about"
layout: "article"
breadcrumb:
  - label: "Home"
    href: "/"
  - label: "About"
    href: "/about/"
  - label: "OGN Infrastructure"
    href: "/about/infrastructure/"
---

This table lists the current OGN servers, where they run, and the services they provide.

| Server | Location | Services | Owner |
| --- | --- | --- | --- |
| ogn1 | Europe/France/Gravelines (ovh.com) | [APRS](http://glidern1.glidernet.org:14501/), [Download](http://download.glidernet.org/) | Seb |
| ogn2 | Europe/Germany/Frankfurt (ovh.com) | [APRS](http://glidern2.glidernet.org:14501/), [Ddb](https://ddb.glidernet.org/), [Grafana interface](http://grafana.glidernet.org/) | Seb |
| ogn3 | Europe/France/Gravelines (ovh.com) | [Live](https://live.glidernet.org/) | Angel |
| ogn4 | Europe/Finland/Espoo | [APRS](http://glidern3.glidernet.org:14501/) | Javier/Heikki |
| ogn6 | Europe/Germany/Hetzner | [APRS](http://glidern5.glidernet.org:14501/) | Heikki |
| ogn7 | USA | [OGNRANGE](https://range.glidernet.org/) | USA via Angel |
| OVH | World wide/Anycast (ovh.com) | glidernet.org DNS servers (dns200.anycast.me & ns200.anycast.me) | Seb |
| Onglide | Europe/UK | [ognrange](http://ognrange.onglide.com) | Mel |
| Ktrax | Europe/Ireland (AWS) | [Ktrax](https://ktrax.kisstech.ch/ktrax) (hosted on AWS EC2) | Kisstech/Gerhard |

## APRS servers

The OGN APRS servers form the backbone of the OGN infrastructure tier. Each APRS link in the table opens the receivers presently connected to that server. Those status pages use port 14501.

The servers run the [APRSC](http://he.fi/aprsc/) software, which receives all messages from the different OGN receivers and relay this information on request to the client tier. Due to load balancing and better redundancy in case of a failure there are currently four servers. They constantly exchange all received messages in order to keep the available data consistent. OGN APRS servers cache packets in memory (for few seconds) to prevent duplicates.

For more information about the APRS server software please visit following [link](http://www.aprs-is.net/Default.aspx).

Applications connect to the feed at `aprs.glidernet.org`. Resolve that name on every connect; DNS round robin can return a different server each time. Port **14580** is the filtered feed, and port **10152** is the full unfiltered feed. Connection details are on [Using OGN data](/developers/using-ogn-data/).

## TTN interface

Successful experiments have been conducted to transmit position data through LoRaWAN and [The Things Network](https://www.thethingsnetwork.org/).  
Using this method it is not possible to transmit positions as often as with OGN-Tracker, still it can well serve as a backup in areas where the OGN coverage is not sufficient.

LoRaWAN in Europe uses the 868MHz ISM frequency band and the LoRa modulation thus the sx1276 radio chip already used in (some) OGN-Trackers and FANET devices is enough to support the connection and data transmission/reception over the LoRaWAN.

Currently the ESP32 OGN-Tracker supports TTN method at a beta-test level. If you want to try it, get the [source code](https://github.com/pjalocha/esp32-ogn-tracker) and compile it with the WITH\_LORAWAN tag. You will need to ask us to register your deivce and we provide in return the application key to be written into the Tracker. In future this part would be automatic.  
In principle any LoRaWAN device can send its position/status/information data if it only uses the right format and application and device keys.

The application ID on the TTN is [ogn](https://console.thethingsnetwork.org/applications/ogn/) and it is integrated with the [TTN Mapper](https://ttnmapper.org/) under the experiment name [ogn](https://ttnmapper.org/experiments/?experiment=ogn) and so the range data is viewable there.

---
title: "APRS servers and developer notes"
description: "Role of the OGN APRS servers and links to connected receivers."
path: "/developers/aprs-servers/"
section: "developers"
layout: "article"
breadcrumb:
  - label: "Home"
    href: "/"
  - label: "Developers"
    href: "/developers/"
  - label: "APRS servers and developer notes"
    href: "/developers/aprs-servers/"
---

## Aprs Server

The OGN APRS servers form the backbone of the OGN infrastructure tier. By clicking on the following links you can see all OGN receivers presently connected to the selected server.

- [glidern1.glidernet.org](http://glidern1.glidernet.org:14501)
- [glidern2.glidernet.org](http://glidern2.glidernet.org:14501)
- [glidern3.glidernet.org](http://glidern3.glidernet.org:14501)
- [glidern4.glidernet.org](http://glidern4.glidernet.org:14501)
- [glidern5.glidernet.org](http://glidern5.glidernet.org:14501)

The servers run the [APRSC](http://he.fi/aprsc/) software, which receives all messages from the different OGN receivers and relay this information on request to the client tier. Due to load balancing and better redundancy in case of a failure there are currently four servers. They constantly exchange all received messages in order to keep the available data consistent. OGN APRS servers cache packets in memory (for few seconds) to prevent duplicates.

For more information about the APRS server software please visit following [link](http://www.aprs-is.net/Default.aspx).

Also see [OGN infrastructure](/about/infrastructure/) details.


## aprs-server-list

- [glidern1.glidernet.org](http://glidern1.glidernet.org:14501)
- [glidern2.glidernet.org](http://glidern2.glidernet.org:14501)
- [glidern3.glidernet.org](http://glidern3.glidernet.org:14501)
- [glidern4.glidernet.org](http://glidern4.glidernet.org:14501)
- [glidern5.glidernet.org](http://glidern5.glidernet.org:14501)


## TTN interface

Successful experiments have been conducted to transmit position data through LoRaWAN and [The Things Network](https://www.thethingsnetwork.org/).  
Using this method it is not possible to transmit positions as often as with OGN-Tracker, still it can well serve as a backup in areas where the OGN coverage is not sufficient.

LoRaWAN in Europe uses the 868MHz ISM frequency band and the LoRa modulation thus the sx1276 radio chip already used in (some) OGN-Trackers and FANET devices is enough to support the connection and data transmission/reception over the LoRaWAN.

Currently the ESP32 OGN-Tracker supports TTN method at a beta-test level. If you want to try it, get the [source code](https://github.com/pjalocha/esp32-ogn-tracker) and compile it with the WITH\_LORAWAN tag. You will need to ask us to register your deivce and we provide in return the application key to be written into the Tracker. In future this part would be automatic.  
In principle any LoRaWAN device can send its position/status/information data if it only uses the right format and application and device keys.

The application ID on the TTN is [ogn](https://console.thethingsnetwork.org/applications/ogn/) and it is integrated with the [TTN Mapper](https://ttnmapper.org/) under the experiment name [ogn](https://ttnmapper.org/experiments/?experiment=ogn) and so the range data is viewable there.


## OGN packets pre-processing

![under_construction.png](/images/wiki/ogn-p/under_construction.png)

# What kind of issues does OGN-P addresses

## position ambiguity issue

Concerns FLARM packets received by OGN stations.

ex1)  
![pos-issue1.png](/images/wiki/ogn-p/pos-issue1.png)  
ex2)  
![pos-issue2.png](/images/wiki/ogn-p/pos-issue2.png)

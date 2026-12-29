---
title: "Opt In / Opt Out"
description: "How pilots opt in or out of tracking and identification."
path: "/pilots/privacy/"
section: "pilots"
layout: "article"
breadcrumb:
  - label: "Home"
    href: "/"
  - label: "Pilots"
    href: "/pilots/"
  - label: "Opt In / Opt Out"
    href: "/pilots/privacy/"
---

If you want your FLARM to be tracked and identified in OGN you can do it by fully registering your device (Opt-In).  
Note that you can prevent the OGN network from tracking your FLARM WITHOUT breaking the Anti-Collision functions of FLARM.

## What does [live.glidernet.org](http://live.glidernet.org) show

**When you just plugin your device?**

With standard FLARM installed in the normal FLARM operation mode; **you will be visible** on the OGN-network, **but not identifiable** on [live.glidernet.org](http://live.glidernet.org). Your "call sign" is chosen at random (each day) and will start with an underscore "\_". (Same concerns OGN trackers)

E.g.:

![unknown-device.png](/images/wiki/opt-in-opt-out/unknown-device.png)

**FULL Opt-In**  
To become fully visible on the OGN website!

1. Use your FLARM in normal mode and do not set the "no-tracking" flag (new from FLARM v 6x)
2. You may set your FLARM address to the ICAO address of your aircraft if you have such address assigned (optional but can help to reduce the risk of duplicated ID's)
3. Add your device details to [OGN Devices Database](https://ddb.glidernet.org). You will need your FLARM-ID. Please see [this page](/pilots/find-your-id/) on how to get your FLARM-ID. You can choose which information you want to make visible (e.g. registration number, call-sign,..)

To clarify:  
You can either use your internal (factory) FLARM ID (which is based on the serial number of your FLARM unit) or your ICAO address (if your aircraft has such assigned). In either case enter the ID you use into the [OGN Devices Database](https://ddb.glidernet.org).  
Please also note that once your data is inserted to database it normally takes up to 15 min for the data to become visible in OGN.

**Opt-Out**  
OGN understands your privacy and if you do not want your device to be tracked, please read below.

There is an easy and safe way to prevent tracking. PLEASE do NOT turn off your FLARM because of OGN.

With the new FLARM's v.6.x firmware you can set the no-tracking flag on your FLARM device configuration - this tells OGN not to show your position nor track.

(To find out how to set this mode in your FLARM please refer to your device's manual).

OGN ground receivers fully respect the new FLARM's no-tracking flag and such packets are immidiately rejected by the OGN ground station, as soon as the no-tracking flag is processed. Such data is not relayed the the OGN infrastructure (nor logged anywhere!).

**Important note:** Please remember that if you set the "no-tracking" flag on your device OGN will by no means be able to assist in case of emergency (SAR). Therefore if you do not wish to be "seen" in the OGN display application ([live.glidernet.org](http://live.glidernet.org)) we strongly recommend not to use this flag, but to register your device in the [OGN Devices Database](https://ddb.glidernet.org) where you can check the "I do not want to be tracked" option - in such case your position will not be displayed on [live.glidernet.org](http://live.glidernet.org), however it will be logged on the OGN servers and in case of emergency OGN will be able to help!

## OGN-Platform and FLARM Device Options

## Statements of the FLARM company concerning data use

Please note that FLARM informs their customers about possible secondary use cases of Flarms in the corresponding Operating manuals.  
The official [Flarm Operating Manual v5.00](http://flarm.com/wp-content/uploads/2015/02/FLARM_OperatingManual_Legacy_v5.00_EN.pdf) (and [here](https://www.dropbox.com/s/fnkxw4342mv6plc/FLARM_OperatingManual_v5.00E.pdf?dl=0)) states on page 12:

> FLARM radio communications take place in a license-free band in which there is general freedom to transmit and receive. This means that the band is also available to a number of other uncoordinated users. FLARM has no exclusive right to the use of this band and there is no guarantee that FLARM will not be subject to interference by third parties.

and

> The transmitter has no effect on what the receiver in the other aircraft does with the data. It is possible that this data may be captured and stored by other aircraft, or by ground stations, or used for other purposes. This opens up a range of possibilities, some of which may be in the pilot's own interest, (e.g. automated generation of an sailplane launch logging system, aircraft tracking, last position recovery), while others may not be (e.g. detecting tailing of other aircraft, airspace infringements, failure to take avoiding action prior to a collision). When FLARM makes a transmission, the signal also bears a unique identification code that can trace to the pilot or aircraft registration. The user can - even though this is not recommended - configure the unit so that identification is generated randomly and alters at one-minute intervals, making a back-trace difficult.

The Flarm Operating Manual version 1 (only German version available), released on July 29, 2004, stated:

> Der Sender hat keine Kontrolle darüber, was ein Empfänger mit den empfangenen Daten macht. Es ist grundsätzlich möglich, dass diese Daten gespeichert werden. Damit ist eine Vielzahl von Möglichkeiten gegeben, die teilweise im Interesse des Piloten liegen (z.B. automatische Startlisten, Flugtracking, Last Position Recovery), die aber auch gegen ihn verwendet werden können (z.B. Nachfliegen, Luftraum- und Höhenverletzungen, Verhalten bei Kollisionen). FLARM versendet mit jeder Mitteilung eine Identifikation.

Please be aware as well, that OGN receivers form a passive system and do not interfere with FLARM by any means.

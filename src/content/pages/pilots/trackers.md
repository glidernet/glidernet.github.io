---
title: "OGN Tracker"
description: "OGN Tracker overview, hardware choices and interoperability (Aug 2026)."
path: "/pilots/trackers/"
section: "pilots"
layout: "article"
breadcrumb:
  - label: "Home"
    href: "/"
  - label: "Pilots"
    href: "/pilots/"
  - label: "OGN Tracker"
    href: "/pilots/trackers/"
---

## Introduction

An OGN tracker is an aircraft tracking device designed to make an aircraft visible through the Open Glider Network. It transmits position and status information that can be received by OGN ground receivers and forwarded to the OGN servers.

OGN trackers are used for live tracking, club fleet monitoring, competitions, automatic logbook services and search-and-rescue support. They can be useful for gliders, paragliders, powered aircraft, drones and other flying objects, depending on local regulations and the installation.

An OGN tracker should be understood primarily as a tracking and electronic conspicuity device. It is not automatically a replacement for certified avionics or collision-avoidance equipment. The exact capabilities depend on the hardware, firmware and manufacturer or project documentation.

## The idea in a nutshell

The original goal behind OGN trackers was to create a device that is:

- compatible with the network of OGN ground receivers,
- suitable for gliders, paragliders, drones and other aircraft,
- optimized for position reporting and long reception range,
- affordable enough for clubs and private pilots,
- based on the open [OGN tracking protocol (OGNTP)](/developers/ogn-tracking-protocol/),
- open enough for community experimentation and improvement.

Some tracker designs can also receive or forward traffic from nearby aircraft, support local display output, record flights or interoperate with other electronic conspicuity systems. These features are implementation-specific and should be checked in the documentation for the particular device or firmware.

## Current hardware choices

OGN trackers can be amateur-built, community-developed or commercially manufactured. This is intentional: the OGN ecosystem includes open hardware and software work, but also ready-made devices for pilots and clubs that do not want to build their own equipment.

For someone who wants to get a functional tracker today, the recommended starting point is normally an off-the-shelf LoRa/GNSS module which can be flashed with OGN-compatible firmware. These modules already include most of the difficult hardware: MCU, radio, GNSS, power circuitry, display or enclosure options.

Older DIY tracker designs are still useful as historical documentation and for people who want to study or experiment with the hardware. They should no longer be presented as the normal path for a new practical tracker.

## Flashable tracker modules

Some low-cost off-the-shelf LoRa/GNSS modules can be flashed with suitable firmware and used as a basis for OGN-compatible trackers. This is now the preferred practical route for new builds.

At the moment, the most practical ready-to-flash candidates appear to be Wio Tracker, T-Echo and ThinkNode-M5, with Wio Tracker currently the strongest candidate. HELTEC CubeCell is also a supported platform with its own firmware. Other modules can be useful, but often need additional wiring, enclosure work, hardware adaptation or firmware-target work.

Firmware support, radio band, GNSS performance, antenna connection, battery hardware, enclosure quality and legal use differ between modules. Check the dedicated hardware-platform page before buying parts.

See [flashable tracker modules](/pilots/trackers/modules/).

## Typical technical requirements

A practical tracker should normally:

- have a GNSS receiver for position and time,
- transmit within the legal power and frequency limits for the region,
- have a suitable antenna and installation position,
- be small and lightweight,
- run from internal batteries or aircraft power,
- avoid reflections when mounted near the instrument panel,
- be robust enough for vibration, temperature and normal aircraft use.

Depending on the design, an OGN tracker may also include:

- microSD card logging,
- IGC or other flight-log recording,
- USB charging or data access,
- BLE or Wi-Fi connection to a phone, tablet, PNA or flight computer, including traffic output to applications such as XCSoar or SkyDemon where supported,
- serial input/output such as TTL, RS-232, RJ-12 or RJ-45 wiring,
- barometric pressure sensor,
- accelerometer,
- external switch input, for example transmit-off or mode selection.

## Multi-protocol operation and interoperability

The OGN tracker concept has evolved from devices transmitting only OGNTP packets into a wider electronic conspicuity platform. Depending on the hardware and firmware, modern OGN-compatible trackers may transmit or receive several protocols and may provide traffic data to other cockpit devices or applications.

The goal is interoperability: an aircraft should be visible through the OGN network where OGN receivers are present, while also participating in other compatible electronic conspicuity ecosystems where technically and legally possible.

This does not mean that every tracker supports every protocol or communicates directly with every other device. OGNTP, FLARM, FANET, PilotAware, ADS-L and other systems have different packet formats, radio details and operating rules. Capabilities depend on the radio hardware, firmware version, regional frequency rules and the documentation of the specific device.

OGN-Tracker interoperability is achieved in several ways:

- by transmitting more than one packet format where the firmware and local radio rules allow it,
- by listening on selected M-band and O-band channels during different parts of the transmission cycle,
- by using compatible framing and synchronization where this is possible,
- by relaying suitable received traffic toward other trackers or nearby OGN receivers,
- by forwarding decoded traffic into navigation applications through BLE, Wi-Fi or serial interfaces where supported by the hardware.

Even where direct device-to-device compatibility is not available, interoperability can still happen at the network level. OGN ground receivers based on SDR hardware and software processing can receive and decode several systems, then forward the decoded traffic into the OGN network.

Relevant technical documents:

- [OGN tracking protocol](/developers/ogn-tracking-protocol/)
- [ADS-L, including altitude-based hopping](/pilots/trackers/ads-l/)
- OGN-Tracker interoperability document (PDF)

## Historical DIY OGN Tracker

The original [Build yourself a DIY OGN Tracker](/pilots/trackers/diy/) project belongs to an earlier phase of OGN tracker development, when ready LoRa/GNSS modules such as T-Beam-style boards, Wio Tracker, T-Echo or ThinkNode-M5 were not available or not mature enough.

That construction is now obsolete for most users who simply want a functional OGN-compatible tracker. It should be kept as a historical record and as useful background for developers, but new users should normally start with [flashable tracker modules](/pilots/trackers/modules/) instead.

## I do not want to build one myself. Can I buy one?

Yes. Some community members and companies have offered ready-made OGN trackers. Availability, supported protocols, firmware features and certification status can change, so contact the supplier directly before buying or installing a device.

| Supplier or project | Notes |
| --- | --- |
| [ibisek.com / OGN Cube](https://ogn.ibisek.com/index.php/en) | Ready-made OGN Cube tracker family; check current availability. |
| [Avionix Engineering OGN/IGC Tracker](https://www.avionix-shop.eu/product/14989635/ogn-igc-tracker) | Commercial tracker; check current product page and stock status. |
| *Please add your site/contact here if you are offering ready-to-buy OGN Trackers* |  |

## A bit of history

Information collected during previous years of OGN tracker development has been moved [here](/about/history/).

## Frequently Asked Questions

See [OGN tracker FAQ](/pilots/trackers/).

### OGN & Unmanned Aircraft Systems

## Introduction

- what's the need  
- what are the problems today with drones:  
- they may easily penetrate controlled airspace (TMA/CTR) - ILS slope of a runway!  
- ATCOs can't see them !

## Proposal

- Extend DYI Tracker (e.g. based on)

- Give ATCO's tools to hijack drone which is seen in unauthorized airspace and send it a command / vector to remove such airspace ( and / or descend )

- [FLARM modules](https://www.flarm.com/en/integration/atom-system-on-chip/) can be integrated into UAVs.


### OGN-Tracker Frequently Asked Questions

## Principle of operation

OGN-Tracker provides visibility on the OGN network: it transmits signal containing time, position, altitude, ground speed, ground track, vertical speed, ground turning rate and GPS DOP.  
It can as well transmit device status like battery level, temperature, pressure, and basic information about the aircraft like the registration, aircraft type, pilot name, base airfield, etc.

The OGN-Tracker transmits its signal on the 868MHz ISM band. The exact transmittion frequencies are 868.2 and 868.4MHz. The modulation used is GFSK 50kbps, Manchester encoding, +/-50kHz deviation, the occupied bandwidth is about 250kHz and the packets are 5ms long.

### What signal the OGN-Tracker transmits ?

## Hardware

The essential parts are:

- CPU
- GPS reciever
- RF transmitter/receiver

### CPU

The first implemention used STM32 CPU, it has been ported to ESP32. In principle any CPU of this or similar type can be used as long as it provides access to SPI port to control the RF chip, serial port to read the GPS and I2C to read the pressure sensor

### RF chip

The first implementation of the OGN-Tracker used SPIRIT1 RF, later implementations used RFM69 modules as these became easily available and then RFM95 which provided LoRa functionality.  
In principle most generic FSK capable RF chips can be used to produce the OGN-Tracker signal.

### GPS receiver

Any NMEA capable GPS receiver can be used.

### MAVlink port of a drone

In place of the GPS reciever MAVlink port of an drone can be used to provide position and other information to the OGN-Tracker to transmit.

## Software

| Project | Overview | Protocols |
| --- | --- | --- |
| [GATAS](https://github.com/gatasConspicuity/gatas) | Electronic conspicuity firmware aimed at general aviation. | OGN, FLARM, ADS-L and FANET (transmit and receive); ADS-B. |
| [SoftRF by Moshe Braner](https://github.com/moshe-braner/SoftRF) | A SoftRF version for DIY tracking and traffic awareness. | OGN, FLARM, ADS-L, FANET and PilotAware; ADS-B reception with supported hardware. |
| [ogn-tracker](https://github.com/pjalocha/ogn-tracker) | OGN tracker firmware for ESP32 and other supported modules. | OGN, ADS-L and FANET transmission; OGN tracker reception. |
| [GxAirCom](https://github.com/gereic/GXAirCom) | DIY tracking, variometer and messaging firmware. | FANET and FLARM; can forward FANET data to OGN as a ground station. |

Available protocols and transmit or receive support depend on the hardware, firmware version and configuration. Check each project's documentation for details.

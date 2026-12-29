---
title: "Ogn Tracker Modules"
description: "Flashable modules for OGN tracker firmware and buying checklist (Aug 2026)."
path: "/pilots/trackers/modules/"
section: "pilots"
layout: "article"
breadcrumb:
  - label: "Home"
    href: "/"
  - label: "Pilots"
    href: "/pilots/"
  - label: "Trackers"
    href: "/pilots/trackers/"
  - label: "Ogn Tracker Modules"
    href: "/pilots/trackers/modules/"
---

## Flashable tracker modules

This page is intended to collect off-the-shelf modules that can be bought for a moderate price and flashed with suitable firmware to make OGN-compatible trackers.

For new practical trackers this is now the recommended direction. The older hand-built DIY OGN Tracker construction is kept for historical reference and for hardware experimentation, but it is no longer the simplest way to obtain a working tracker.

This list should be treated as a starting point, not as a purchase recommendation. Module availability, RF band options, board revisions and firmware support change quickly. Before buying, check the exact hardware revision, selected frequency band, supported firmware target and local radio regulations.

### OGN tracker firmware

The current OGN tracker firmware families are:

| Platform | Firmware |
| --- | --- |
| nRF52 devices | [github.com/pjalocha/nrf52-ogn-tracker](https://github.com/pjalocha/nrf52-ogn-tracker) |
| ESP32 devices | [github.com/pjalocha/ogn-tracker](https://github.com/pjalocha/ogn-tracker) |
| HELTEC CubeCell devices | [github.com/pjalocha/cubecell-ogn-tracker](https://github.com/pjalocha/cubecell-ogn-tracker) |

Both nRF52 and ESP32 tracker firmware can provide traffic data over BLE for navigation applications such as XCSoar or SkyDemon, depending on the selected firmware configuration and application support.

### What makes a module interesting for OGN tracker firmware?

A useful tracker module normally combines:

- MCU with enough flash, RAM and low-power support,
- sub-GHz RF transceiver suitable for the required modulation and regional frequency band,
- GNSS receiver,
- battery input and charging,
- antenna connector or good built-in antenna arrangement,
- USB or serial flashing/debug interface,
- enclosure, display or buttons when useful for portable use.

The important point is firmware support. A board sold for Meshtastic, LoRaWAN or general IoT tracking is not automatically an OGN tracker. It becomes useful for OGN only when suitable OGN-compatible firmware exists and has been tested on that exact hardware.

### Best ready-to-flash candidates

These are the most interesting modules at the moment because they are complete or nearly complete portable tracker devices: RF, GNSS, battery support, enclosure/display options and a practical flashing path.

| Module | Platform | Typical hardware | Why it is interesting | OGN firmware |
| --- | --- | --- | --- | --- |
| [Seeed Wio Tracker L1](https://www.seeedstudio.com/Wio-Tracker-L1-p-6453.html) | nRF52 | nRF52840, SX1262, GNSS, battery support, display option, buzzer | Best current candidate: integrated tracker-style hardware that can be bought and flashed with OGN software. Interesting features include very long battery life, around 40 hours, and a buzzer for audible alerts. | [nRF52 OGN tracker firmware](https://github.com/pjalocha/nrf52-ogn-tracker) |
| [LILYGO T-Echo / T-Echo Plus](https://lilygo.cc/products/t-echo-lilygo) | nRF52 | nRF52840, SX1262, GNSS, e-paper display, battery support | Complete LoRa/GNSS tracker-style device with display, battery support and enclosure options. | [nRF52 OGN tracker firmware](https://github.com/pjalocha/nrf52-ogn-tracker) |
| [Elecrow ThinkNode-M5](https://www.elecrow.com/thinknode-m5-meshtastic-lora-signal-transceiver-esp32-s3-1-54-screen-gps-function.html) | ESP32 | ESP32-S3, SX1262, GNSS, e-paper display, battery, enclosure | Ready-to-carry LoRa/GNSS device with screen and battery; can be flashed with ESP32 OGN tracker firmware. | [ESP32 OGN tracker firmware](https://github.com/pjalocha/ogn-tracker) |

### Other modules and development boards

These modules may be useful, but normally need more work before they become a practical aircraft tracker: wiring, battery, enclosure, antenna arrangement, firmware target selection or testing.

| Module | Platform | Typical hardware | Notes | OGN firmware |
| --- | --- | --- | --- | --- |
| HELTEC CubeCell GPS / CubeCell 6502 based boards | CubeCell | ASR6502/CubeCell with GPS and integrated sub-GHz radio | Supported by dedicated CubeCell firmware; check the exact GPS variant, antenna arrangement, power supply and enclosure before using it as an aircraft tracker. | [CubeCell OGN tracker firmware](https://github.com/pjalocha/cubecell-ogn-tracker) |
| [Heltec Wireless Tracker / HTIT Tracker](https://heltec.org/project/wireless-tracker/) | ESP32 | ESP32-S3, SX1262, GNSS, small display | Low-cost integrated LoRa/GNSS development board, but may need more packaging and setup work than the ready-to-carry devices above. | [ESP32 OGN tracker firmware](https://github.com/pjalocha/ogn-tracker) |
| [M5Stack Cap LoRa-1262](https://docs.m5stack.com/en/cap/Cap_LoRa-1262) | ESP32 host dependent | SX1262, GNSS, M5Stack host interface | Modular option for experiments using M5Stack host devices; not a complete tracker by itself. | [ESP32 OGN tracker firmware](https://github.com/pjalocha/ogn-tracker) |
| [RAK/WisBlock tracking modules](https://store.rakwireless.com/collections/wisnode-track) | module dependent | Various LoRa/GNSS tracker modules and kits | Modular hardware family with GPS tracker options; exact board and firmware target need to be checked. | *to be documented/tested* |
| *add more modules here* |  |  |  |  |

### Information to collect for each module

For each candidate module, collect:

- exact board name and hardware revision,
- MCU type,
- RF transceiver type,
- supported RF bands and selected ordering option,
- GNSS module and antenna arrangement,
- battery capacity and charging method,
- display, buttons and enclosure,
- firmware repository or build target,
- tested OGN/ADS-L/FANET/PilotAware-related features,
- known limitations,
- approximate price and date checked.

### Buying checklist

Before buying a module, verify:

- it is available in the correct regional RF band,
- the RF chip and board wiring are supported by the intended firmware,
- the GNSS antenna has a reasonable view of the sky in the planned installation,
- the device can be powered safely in the aircraft,
- the antenna connector and enclosure are suitable for the intended use,
- the firmware complies with local radio rules.

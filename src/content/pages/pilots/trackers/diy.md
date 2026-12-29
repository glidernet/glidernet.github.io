---
title: "Cheap Do-It-Yourself OGN tracker"
description: "Index of cheap DIY OGN trackers (ESP32, STM32, community builds)."
path: "/pilots/trackers/diy/"
section: "pilots"
layout: "article"
breadcrumb:
  - label: "Home"
    href: "/"
  - label: "Pilots"
    href: "/pilots/"
  - label: "Trackers"
    href: "/pilots/trackers/"
  - label: "Cheap Do-It-Yourself OGN tracker"
    href: "/pilots/trackers/diy/"
---

## Introduction

You can quite easily create a "Do It Yourself" OGN tracker from commonly available (and cheap) parts. What this DYI tracker will have "on board" is only limited by your budget time you want to spent and your imagination. Think whether or not you need a barometric pressure sensor, accelerometers, sd card port. igc logging, etc..) in your tracker(s).  
What is common, however no matter what extra hardware you install they will all do the most important job - i.e. they will broadcast your position radio beacons using [OGNTP](/developers/ogn-tracking-protocol/) protocol. They will as well relay positions of other aircraft. And the basic hardware will cost you just **~25$**

Once you build your hardware you just install dyi-tracker firmware on it - and you're ready to go.

If you don't like too much soldering and want to build your tracker as quickly as possible, consider [DYI OGN Tracker based on ESP-32](/pilots/trackers/diy/esp32/). That seems to be an easiest options today. If you like playing with soldering iron a bit more (and want to spend even less) consider [STM32 OGN DYI Tracker](/pilots/trackers/diy/stm32/).

## [ESP-32 DYI OGN Tracker](/pilots/trackers/diy/esp32/)

The above information, although still correct, has become "old" as we have now modules available which contain all the parts ready and soldered, while the rest is "just software".  
Have a look at the TTGO T-Beam modules for about 25-30 EUR price, the software described under the above link fits those.

Check as well HELTEC ASR6502 modules with GPS, they can as well be programmed to work as OGN-Trackerts.

## [STM32 DYI OGN Tracker](/pilots/trackers/diy/stm32/)

The above decriptions is the "oldest" DIY OGN-Tracker (but no the oldest OGN-Tracker ever) built from STM32 CPU board and RFM69 modules.

## [Trackers built by OGN community members](/pilots/trackers/diy/)

### OGN Trackers built by our community members

### Ben's tracker

Ben built his tracker based on this design, with his permission, here are the photos and the detailed OGN tracker build.pdf on how he did it.

![Ben_Tracker_1.jpg](/images/wiki/ogn-tracker-diy-other-examples/Ben_Tracker_1.jpg) ![Ben_Tracker_2.jpg](/images/wiki/ogn-tracker-diy-other-examples/Ben_Tracker_2.jpg)

### Tracker with Display

![lcd_in_a_case.jpg](/images/wiki/ogn-tracker-diy-other-examples/lcd_in_a_case.jpg)

- Sunlight readable LCD showing own GPS status alt, speed, course, and some info about planes around equipped with OGN tracker
- Case printed on 3D printer
- See <https://github.com/peclik/ogn-airtracker>

### Jacek's design

![DIY-Tracker_Jacek.jpg](/images/wiki/ogn-tracker-diy-other-examples/DIY-Tracker_Jacek.jpg)

### Sylwester's SPIRIT1 OGN tracker

One of the first OGN trackers. Sylwester tested SPIRIT1 RF module. More info [here](/about/history/#the-design)

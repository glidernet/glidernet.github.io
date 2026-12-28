---
title: "Receiver Installation"
description: "Starting point for installing a new OGN station."
path: "/ground-stations/installation/"
section: "ground-stations"
layout: "article"
breadcrumb:
  - label: "Home"
    href: "/"
  - label: "Ground Stations"
    href: "/ground-stations/"
  - label: "Receiver Installation"
    href: "/ground-stations/installation/"
---

Great! So you think about installing new OGN station at your location. Before you start, please take a few minutes and look into the following links. They will be helpful!:

## Official instructions

- [Finding a good location for my new OGN receiver](/ground-stations/hardware/)
- [Some basics about the radio stuff](/ground-stations/hardware/)
- [Choosing the right name for my receiver: OGN receiver naming convention](/ground-stations/naming/)
- [What hardware do I need ?](/ground-stations/hardware/#hardware)
- [Software installation instructions](/ground-stations/hardware/#receiver-software-installation)
- [FAQ](/about/faq/)

## Additionally, some tutorials prepared by our community members

Note: these tutorials might not always be up to date, however they are still a valuable source of information and will give you inspiration and ideas of some possible technical solutions.

---

## OGN stations commercially available:

Look at: <https://avionix.eu/solutions/openair-multitrack/> for available OGN stations, ADS-B, ADS-L (OGNTP, Flarm, FANET, PAW) with MLAT, just plug and play.  
or: <https://airsquitter.com/> ADS-B Receiver with MLAT FLARM

**Once your receiver is installed, please do not forget to update the [list of receivers](/ground-stations/receivers/) page.**

## Pi 3G Mobile Data

Please find bellow what i tested on a Pi2 with recent (december 2016) Raspbian image.  
It is based on network manager and can be configured from command line.

You can change SFR by what you want.  
websfr is my operator APN.

```
apt-get install network-manager

# comment all in /etc/network/interfaces except lo related

nmcli connection edit type gsm con-name SFR
> print
> set gsm.apn websfr
> save
> yes

reboot
```


## OGN Receiver Installation, Member Tutorials

# ENG: Installation and configuration of the OGN receiver on the Raspberry Pi 5

- [Detailed and up-to-date instruction](https://chochol.io/en/smart-home/ogn-receiver-installation-and-configuration-on-raspberry-pi/) for installing and configuring the receiver on the Raspberry Pi 5. Author: Filip Chochol, 2024-05

# PL: Instalacja i konfiguracja odbiornika OGN na Raspberry Pi 5

- [Szczegółowa i aktualna instrukcja](https://chochol.io/hardware/ogn-instalacja-i-konfiguracja-odbiornika-na-raspberry-pi/) instalacji i konfiguracji odbiornika na Raspberry Pi 5. Autor: Filip Chochół, 2024-05

# FR: Tutoriels en français pour l'installation d'un recepteur

- *part%201.pdf (image from the retired wiki is not in the local backup)* Achat du matériel (*buying the hardware*, caution: deprecated!)
- *part%202.pdf (image from the retired wiki is not in the local backup)* Préparation logiciel (*preparing the software*, caution: deprecated!)
- [Base station manufacturing and installation guide](http://live.glidernet.org/doc) by Philoo. This instruction is based on RPi, but the basics will also apply for other mini-boards. It nicely presents how to build a home-made antenna in practice, following Pawel's design) .

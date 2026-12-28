---
title: "Firewall Rules"
description: "Network flows used by a receiver."
path: "/ground-stations/firewall/"
section: "ground-stations"
layout: "article"
breadcrumb:
  - label: "Home"
    href: "/"
  - label: "Ground Stations"
    href: "/ground-stations/"
  - label: "Firewall Rules"
    href: "/ground-stations/firewall/"
---

If you want to protect your receiver by a firewall, please find below a list of flows used by the receiver:

*Warning: this flow list may change in the future, please keep in sync your firewall configuration.  
You can subscribe to this page notification changes to be kept informed.*

# Main flows

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | Description | Source | Destination | Protocol | | --- | --- | --- | --- | | Upload of positions | Your receiver | OGN APRS servers:  51.178.19.212  51.68.189.96  85.188.1.173  148.251.228.229  18.229.56.7 | APRS:  TCP/14580 | | OGN DDB download (\*) | Your receiver | OGN DDB server:  51.68.189.96 | HTTP | | Software update | Your receiver | OGN download server:  51.178.19.212 | HTTP | | Name resolution | Your receiver | Your DNS server | DNS | | Time synchronisation | Your receiver | Your NTP server | NTP | |

(\*) Only required if you enabled DDB whitelisting.

You may also need to add flows to be able to keep your system updated.

# Seb's read only image

If you are using [Seb's read only image](https://github.com/snip/OGN-receiver-RPI-image) you need to add the following flows:

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | Description | Source | Destination | Protocol | | --- | --- | --- | --- | | Auto OGN receiver upgrade | Your receiver | Seb's admin server:  download.glidernet.org | http | | Auto script upgrade | Your receiver | GitHub raw server:  raw.githubusercontent.com | https | | Time synchronisation | Your receiver | Default Raspbian NTP servers | NTP | | Remote admin | Your receiver | Seb's admin server:  51.178.19.212 | SSH | |

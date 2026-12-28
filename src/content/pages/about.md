---
title: "About OGN"
description: "Motivation and system architecture: receivers, servers, DDB, clients, SAR."
path: "/about/"
section: "about"
layout: "article"
breadcrumb:
  - label: "Home"
    href: "/"
  - label: "About OGN"
    href: "/about/"
---

# Motivation

We do it because we are passionate about aviation (and soaring in particular) and because it makes lot of fun!  
Among us there are people of different professions and skills. What brings us all together is our passion for gliding! Everyone can join and everyone who joins brings in something that makes **OGN** better and better!

With constantly increasing reception coverage we hope to improve safety in the areas where glider traffic interacts with "big" aviation, leading into occasional incidents. Since normally controllers cannot see gliders on their radar screens (unless they are equipped with transponders which is not very common), OGN can propose a good alternative!  
Last, but not least OGN data can help in [SAR](http://en.wikipedia.org/wiki/Search_and_rescue) actions.

# System's architecture

The present OGN architecture is set up in several tiers (layers), which interact in various ways.

![ogn-topology.png](/images/wiki/about/ogn-topology.png)

# OGN Receiver tier

OGN Receiver consist of an antenna, a DVB-T stick and some sort of computer (Raspberry Pi, ODROID, BananaPi, …). Please refer to the [OGN receiver hardware](/ground-stations/hardware/#hardware) section for details. The OGN receiver's antenna receives the messages broadcasted by FLARMs and OGN trackers within its reception range, the DVB-T stick processes them and the computer sends them via TCP network connection to one of the two OGN servers. The Automatic Packet Reporting System ([APRS](http://en.wikipedia.org/wiki/Automatic_Packet_Reporting_System)) protocol is used to exchxange data between the receiver-, infrastructure- and client-tier. There is no direct communication between OGN receivers.. All information between receivers is is exchanged via the OGN infrastructure tier.

For a detailed description of the APRS messages sent by OGN receivers, please refer to [subscribing to OGN data](/developers/using-ogn-data/) and [decoding the data](/developers/aprs-protocol/) section.

As the reception area of two or more OGN ground stations may overlap, the stations must synchronize all received messages in order to avoid multiple separate reports of the same device. The receivers achieve this by constantly monitoring messages received by neighboring OGN receivers. To limit bandwidth usage this monitoring activity is only done and required within a definable radius around each station. By keeping each receiver aware of traffic in its vicinity, duplicate reports about the same device are prevented.

# OGN Infrastructure tier

The OGN APRS servers form the backbone of the OGN infrastructure tier. By clicking on the following links you can see all OGN receivers presently connected to the selected server.

- [glidern1.glidernet.org](http://glidern1.glidernet.org:14501)
- [glidern2.glidernet.org](http://glidern2.glidernet.org:14501)
- [glidern3.glidernet.org](http://glidern3.glidernet.org:14501)
- [glidern4.glidernet.org](http://glidern4.glidernet.org:14501)
- [glidern5.glidernet.org](http://glidern5.glidernet.org:14501)

The servers run the [APRSC](http://he.fi/aprsc/) software, which receives all messages from the different OGN receivers and relay this information on request to the client tier. Due to load balancing and better redundancy in case of a failure there are currently four servers. They constantly exchange all received messages in order to keep the available data consistent. OGN APRS servers cache packets in memory (for few seconds) to prevent duplicates.

For more information about the APRS server software please visit following [link](http://www.aprs-is.net/Default.aspx).

Also see [OGN infrastructure](/about/infrastructure/) details.

## OGN Devices Database

You can influence how your glider is displayed in OGN by submitting a record into the [devices database](http://ddb.glidernet.org). You'll need your tracking device ID. By subscribing your device you can add airplane information that's displayed on live.glidernet.org, or you can opt-out from being tracked.

# Client tier

All available information on the OGN servers can publicly be accessed from the client tier without prior user identification. This is used by different client applications to process, visualize and analyze the APRS messages in various ways.

## Live web pages

- [Gliderradar](https://www.gliderradar.com) Live 2D map with filters and analytic tools
- [Live 2D with Baro and receiver aircraft list](http://glidertracker.org/#lat=1105585&lon=6428048&z=5) Tracking with baro and receiver aircraft list
- [KTrax Live Tracking](http://www.kisstech.ch/ktrax/) Tracking site integrated with logbook and range analyser
- [navplan.ch](https://navplan.ch/#/traffic) provides live OGN traffic visualization in Switzerland
- [GlideAndSeek](https://glideandseek.com) Live 2D that can display task from Soaringspot.com
- [Airgaze](https://airgaze.eu/map/) Watch gliding traffic and weather in webcams real-time
- [Live Web Page](http://live.glidernet.org/) visualizes aircraft and receiver positions using map overlays. Only live (certain minimal system inherent time lag given) data with a short-term flight history (flight track) is provided.
- [SafeSky Live](https://live.safesky.app/) Live traffic from SafeSky, OGN and other traffic feed providers

[+ Custom your link to the Live]

[- Hide]

URL is <http://live.glidernet.org/>#  
switches are:  
c=latitude,longitude **center coordonates**  
&w=0 **hide the warning window**  
&z= **zoom level**  
&o=1 **show offline aircrafts**  
&m= **map type (s:sattelite, h:hybrid, r:roadmap, t:relief)**  
&b=lat\_max,lat\_min,lon\_max,lon\_min **bounds**  
&s=1 **auto set to map**  
&l= **layers (v:wind, p:pressure, z:airspaces, a:airports, r:recievers)**  
&u=i **imperial units**  
&p= **path lenght (default: 5 min, p=2: 10 min, p=3 all points)**  
&n=0 **hide side panel**  
&t=URL of task file (JSON format)

Task example file :  
{"tasks": [  
{"name": "15m", "color": "0000FF", "legs": [ [47.3,1.55],["L",3000],[48.2,2.3],["C",30000],[47.5,-1.3],["C",50000],[47.3,1.5],["L",1000] ] },  
{"name": "standard","color": "00FF00","legs": [ [47.2,1.55],["Q180",3000],[46.5,2.3],["Q",10000],[46.5,-0.2],["Q",10000],[47,-0.2],["Q",10000],[47.2,1.5],["Q180",3000] ] },  
{"name": "open","color": "000000","legs": [ [47.25,1.6],["L",3000],[48,3],["C",500],[46,3],["C",500],[47.22,1.6],["L",1000] ],"wlist": ["DD1111", "DD2222", "DD3333", "DD4444"]}  
]}  
There is a program, <http://www.spsys.demon.co.uk/software/cup2ogn.exe> that will  
generate such a file either a .CUC (SeeYou competition scoring file), or  
a .CUP file (with or without a task, but with is better).

example: <http://live.glidernet.org/#c=44.84593,5.83412&z=6&o=1&b=46.3069,42.5792,11.0471,0.5003&l=pr&w=0&p=2&t=http://cunimb.fr/tasks_example.txt>

## Flight logs

- [OGN's Flight Logbook](https://logbook.glidernet.org/) provides a flight log of airflieds with a receiver. If your airfield is missing, you have to ask in the group for the airfield.
- [KTrax Logbook](http://www.kisstech.ch/logbook/) Takeoffs and landings with launch method detection
- [Ibisek Logbook](https://logbook.ibisek.com/) Another nice logbook.
- [ognLogBook](https://ognlogbook.com/) A logbook focused on countries of eastern Europe.
- [SkyHop](https://skyhop.org/archive.html) An online logbook that use OGN data.

## Analytical tools

- [OGN Range Tool](http://ognrange.glidernet.org) processes all APRS messages into reception range diagrams for each OGN receiver. This tool provides an overview, what areas are already within OGN network coverage. No individual flight are displayed in this tool.
- [FLARM Live Range analyzer](http://www.kisstech.ch/flarm-liverange/) uses signal strength data from ground receiver stations of the OGN to analyze and visualize the transmit performance of the FLARM/OGN Tracker installation in your aircraft, also has SAR list.

## For Android users

- [APRSDroid](/live-and-apps/using-live-data/) can be easily configured and used with OGN.
- [OGN viewer](https://play.google.com/store/apps/details?id=com.meisterschueler.ognviewer) Live App for OGN
- [Live viewer](https://play.google.com/store/apps/details?id=indysoft.xc_guide) Live App by XCguide used by the paragliders folks
- [Radar2](https://play.google.com/store/apps/details?id=adn.Radar2.Free) Tracker & Anticollision App - **NEW**
- [SafeSky Android App](https://play.google.com/store/apps/details?id=app.safesky.fis) SafeSky App including live OGN traffic

## For iPhone users

- [Glider tracker viewer](https://apps.apple.com/de/app/aufwind-glider-tracker/id1526313985?l=en) Live App for OGN
- [SafeSky IOS App](https://apps.apple.com/app/safesky/id1555828604) SafeSky App including live OGN traffic

## SAR

For SAR and debugging purposes all APRS data is stored. This stored data is not publicly available.

## PC software

- [XAstir](http://xastir.sourceforge.net) program can be used to connect directly to one of the OGN servers and visualize APRS messages. Functionality comparable to the live web page. [XAstir](http://xastir.org/index.php/Main_Page)

## Own code

If you are a developer and would like to access the OGN data from your own software, please have a look at the [Subscribing to OGN Data](/developers/using-ogn-data/).

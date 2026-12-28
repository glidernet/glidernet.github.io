---
title: "Competition tracking"
description: "Live competition tracking tools and task setup (updated Aug 2026)."
path: "/live-and-apps/competitions/"
section: "live-and-apps"
layout: "article"
breadcrumb:
  - label: "Home"
    href: "/"
  - label: "Live & Apps"
    href: "/live-and-apps/"
  - label: "Competition tracking"
    href: "/live-and-apps/competitions/"
---

This section explains how you can use OGN to track a gliding competition live.

## Prerequisites

To successfully track a competition, you should have

1. good OGN coverage of the competition area and
2. preferably an OGN-station at the airfield of the competition.

You can check the OGN-coverage of your competition area using the [OGN range analysis](http://ognrange.onglide.com/).

## Tracking tools

Following tools can be used for online tracking:

1. [live.glidernet.org](http://live.glidernet.org/)
2. [cloudracing.de](https://cloudracing.de)
3. [glideandseek.com](https://glideandseek.com/)
4. [glidertracker.org](http://glidertracker.org/)
5. [KTrax](http://ktrax.kisstech.ch/ktrax/)
6. [ogn.cloud](https://ogn.cloud)
7. [Onglide (All competitions scored live)](https://www.onglide.com)
8. [PureTrack.io](https://puretrack.io)

The following sections explain how to use these tools to create a competition tracking.

---

### glideandseek.com

[Glide and Seek](https://glideandseek.com) automatically shows up to two tasks simultaneously from SoaringSpot with no need to create .tsk files or have access to file hosting.

**This is just a brief guide, more details including how to create a contest participants filter can be found in the [Glide and Seek Integration Guide](https://glideandseek.com/about/integration-guide.html)**  
**If you have any questions or want help getting setup to display competition tracking on Glide and Seek please contact us at [support@glideandseek.com](mailto:support@glideandseek.com)**

All that's required is to either pass the tasks into the url as query parameters or paste them into the tasks section of the menu.

![glideandseek-two-tasks.jpg](/images/wiki/wiki-competition-tracking/glideandseek-two-tasks.jpg)

#### Task query parameters

Use a combination of either taskOneUrl or taskTwoUrl to create a link that will automatically show the tasks on the map.

Example: <https://glideandseek.com/?taskOneUrl=https://www.soaringspot.com/en_gb/11th-fai-junior-world-gliding-championships-szeged-2019/tasks/club/task-5-on-2019-08-02&taskTwoUrl=https://www.soaringspot.com/en_gb/11th-fai-junior-world-gliding-championships-szeged-2019/tasks/standard/task-5-on-2019-08-02>

#### Task Menu

While in [glideandseek.com](https://glideandseek.com), open the task menu in the sidebar and paste up to two SoaringSpot task urls into the boxes. They will then automatically appear on the map.

![glideandseek-menu.png](/images/wiki/wiki-competition-tracking/glideandseek-menu.png)

#### Task integration with soarscore.com

[soarscore.com](https://soarscore.com) automatically lists all tasks on SoaringSpot and provides direct links to show them on [glideandseek.com](https://glideandseek.com)

![glideandseek-soarscore.jpg](/images/wiki/wiki-competition-tracking/glideandseek-soarscore.jpg)

---

### glidertracker.org

For competition tracking it is essential to integrate the task as an overlay onto the 'normal' tracking page of glidertracker.org. To do so, you need a task file acessible online via http.

#### Creation of the task tile

To create a task file, you can use various tools. I recommend [www.prosoar.de](<https://www.prosoar.de>)

1. Go to [ProSoar.de](http://www.prosoar.de/)
2. Klick on 'Wegpunkte' and upload the turn point file of the competition you want to track
3. Click on 'Aufgabe'
4. Click on 'Neu / Laden' to create a new task and select the type of task
5. By clicking on the map select the turn points of the task one after another. Double clicking on the last turn point creates a finish turn point.
6. By clicking on the turn point in the left hand menu, you can modify the type of turn point, size of turn point, etc.
7. When you are done creating your task, click on 'Speichern/Export' to download your task. You need to download the task in XCsoar format (.tsk)
8. Save the .tsk file to you hard disk

#### Make the .tsk file accessible online

Next step is to make the .tsk file accessible online. You can use various ways to achieve this

1. Make the task file accessible via the web page of the competition
2. Paste the content of the .tsk file to <https://pastebin.com/> (This will be used for this tutorial)
3. Upload your task to GitHub
4. Upload the .tsk file to your personal http server
5. Upload the .tsk file to your DropBox account and share it
6. etc..

#### Create the task overlay

Next you need to tell the glider tracker from where to load the task file, which you have previously created and published online

1. Go to <http://www.glidertracker.org/>
2. Add the http-location of your task file to the url
3. In pastebin, click on raw view and copy the url of the paste (e.g. <https://pastebin.com/raw/Znv0zBGL>)
4. Add the task-url to the glider tracker url: <http://www.glidertracker.org/#tsk=https://pastebin.com/raw/Znv0zBGL>
5. You should now see the task as an overlay on the map

#### Create a filter for the contest participants

To only show the participants of the contest on the map overlay, you can create a filter.

1. Create a .csv file, which contains on the contest participants. This file must have a following format:

```
ID,CALL,CN,TYPE
06DDDDDD,D-2767,1F,LS1f
06DDDDD1,N-2200,33,H301
06DDDDD2,D-4344,44,Discus
```

DDDDDD is the Flarm-ID/OGN Tracker Id of the contest participant, The prefix (e.g. 06 depends on the type of aircraft and FLARM settings)

1. Make the file accessible via url. Please refer to the 'Make the .tsk file accessible online' section, e.g. <https://raw.githubusercontent.com/dspreitz/tasks/master/SGP_filter>
2. Tell glider tracker the url of the filter file by adding &lst=
3. <http://www.glidertracker.org/#tsk=https://pastebin.com/raw/Znv0zBGL&lst=https://raw.githubusercontent.com/dspreitz/tasks/master/SGP_filter>

---

### ogn.cloud

[ogn.cloud](https://ogn.cloud) offers live-scoring for Racing Tasks and AAT tasks. It uses the same filter and task input files as glidertracker.org  
More info can be found on <https://github.com/Turbo87/ogn-web-viewer>

---

### live.glidernet.org

*to be written ….*

---

### Onglide

[<https://www.onglide.com>] live scoring (racing & AAT) for all competitions listed on SoaringSpot.

**no setup required**

Onglide feature fetches the pilot list and task from Soaring Spot and provides speeds and distance display for both Speed and Assigned Area Tasks. Start and Finish times are automatically captured for each pilot, matched to OGN DDB / FlarmNET DDB, and after the first day start/finish times.

A track replay history along with vital statistics (height, height AGL, climb rates, distances, glide angles, etc) are available for each pilot. For AATs you can also see the scored solution and a heat map showing the sector and distance gain/loss. 2D/3D view with terrain, supports multiple languages and metric or imperial (UK) measurements.

Multiple classes are supported and will be automatically downloaded from Soaring Spot. You can switch between tasks via URL or buttons, and you can choose to display gliders from other classes.

Link directly to the tracking for your competition by using the same competition 'name' as on soaring spot eg <https://www.soaringspot.com/en_gb/58-hww/> you would use [www.onglide.com/58-hww](<https://www.onglide.com/58-hww>) .

If you want to do offline scoring of a single or multiple gliders you can use [<https://viewer.onglide.com>] and upload the traces. The viewer runs on your browser and the traces are not uploaded to the server.

Source code is at [<https://github.com/ifly7charlie/onglide>]

---

### KTrax

KTrax supports display of the tasks for the different classes in JSON format.

1. Convert your tasks to JSON (using this tool: [cupToOGN-Task](https://github.com/ubx/cupToOGN-Task)) and upload it to a web server.
2. Use the CGI parameter task\_url in KTrax to point to the tasks.
3. Participants can be filtered with the wlist CGI parameter in KTrax.

Please see Options -> Help on [KTrax](http://ktrax.kisstech.ch/ktrax/) for more information!

---

### Silent Wings Studio (SWS)

This tracking solution uses commercial software: [Silent Wings Studio](http://www.silentwings.no/s/products/studio.html).  
See [SWiface](https://github.com/glidernet/SWiface) and [SWiface-PHP](https://github.com/glidernet/SWiface-PHP) git repositories for code base of OGN to Silent Wings Studio interface.

Silent Wings Studio is used in most of the Sailplane Grand Prix competitions.

Look on an example [Youtube video](https://www.youtube.com/watch?v=mb53CL84m3I) showing the capabilities of this tool.

---

### PureTrack.io

No configuration is needed by contest organisers, other than checking contest regos used in SoaringSpot match OGN. To view contest tasks:

1. Click the menu top left, choose 'contests'.
2. Choose your contest. They are loaded from SoaringSpot automatically.
3. A contest bar appears at the bottom of the page. The latest tasks are automatically loaded, and are cached for 20 minutes.
4. Click the filters button to filter out non-competitors.

PureTrack uses contest regos to filter to competitors only. So the contest rego on SoaringSpot needs to match what's in the OGN database. It can also be corrected in the PureTrack.io aircraft database.

---

### Cloudracing

[Cloudracing](https://cloudracing.de) shows running SoaringSpot competitions with task overlay and live scoring (Racing, AAT & Sailplane Grand Prix) on the web and as an iOS and Android app. **Its Presenter mode turns the tracking into a live show for the briefing hall: the app auto-rotates leader group, score table, pilot spotlight and field overview for the projector and switches between the competition classes.** No configuration is needed by contest organisers:

1. Open the 'Competitions' menu — all competitions currently running on SoaringSpot are listed automatically.
2. Pick your competition and class — the current task and the participant list load automatically.
3. Link directly to the tracking for your competition by using the same competition 'name' as on SoaringSpot, e.g. for <https://www.soaringspot.com/en_gb/58-hww/> you would use <https://cloudracing.de/comp/58-hww>

The live score table shows ranking, speed, distance and task progress with automatic start/finish detection; outlandings are flagged with a retrieve menu (route to the landing point). Sailplane Grand Prix competitions are scored with SGP rules (mass start, place points). Participants are matched via the OGN DDB, so contest registrations on SoaringSpot need to match the OGN database. Custom tasks (XCSoar .tsk) and participant lists (CSV, same format as glidertracker.org) can be loaded as well.

Further features:

1. Competition links: every competition gets its own page under <https://cloudracing.de/comp/<name>> with the current task sheet and the podium of each competition day; the live tracking view can be shared as a direct link, e.g. on the competition website or in the pilots' chat group
2. Arrival forecast: ETA and a virtual ranking by handicapped speed while the task is still running
3. Competition analysis: start-window analysis, weather-neutral climb comparison and current airfield weather (METAR)
4. Weather and thermal layers: rain, clouds, live thermals with climb rates and wind calculation, and a "Thermals 90 min" map of all recently flown thermals
5. Live barogram with flight phases and climb rates, scroll forward and back during a running flight
6. Flight path prediction (experimental): glide range on the remaining task and the fastest route over the measured thermals
7. 3D terrain, buildings and satellite view with tasks and participants directly on the terrain
8. IGC flight analysis with barogram, 3D playback and ghost racing against recorded flights
9. Flight simulator: fly competition tasks yourself with a virtual glider over 3D terrain, including a training mode with thermal centering, final glide and start timing exercises
10. Winterliga (starts 28 September 2026): weekly simulator league through the winter — everyone flies the same task under identical weather, with leaderboard, season ranking and ghost racing against the top tracks, see <https://cloudracing.de/winterliga>

Basic competition tracking is free; weather and thermal layers, 3D view, barogram, the flight simulator and the analysis features are part of a Pro subscription.

---

## Comparision of Tracking Tools

This sections compares the different tracking tools and their features.

|  | [glideandseek.com](https://glideandseek.com) | ogn.cloud | glidertracker.org | live.glidernet.org | KTrax | SWS tracking | [Onglide](https://www.onglide.com) | [PureTrack.io](https://puretrack.io) | [Cloudracing](https://cloudracing.de) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Type of task tracking | 2D Map | 2D map | 2D map | 2D map | 2D map | [3D scenery](http://www.silentwings.no/s/images/studio/sa4.png) | 2D + 3D map | 2D map | 2D + 3D map |
| Task overlay | Yes | Yes | Yes | Yes | Yes (not all kind of turn points supported) | Yes | Yes | Yes | Yes |
| Contest participants filter | Yes - via url | Yes - via url | Yes - via url | Yes, however all participants must be registered in DDB | Yes - via wlist URL parameter | Yes | Yes | Yes, by Comp ID from SoaringSpot | Yes, automatic via SoaringSpot, CSV via import, or build a list via the favorite marker tool |
| Accepts .tsk task files | No (direct SoaringSpot integration instead) | Yes | Yes | Yes | No | Yes Via converter | SoaringSpot | No | Yes |
| Accepts .cup (SeeYou) task files | No | No | No | No | No | Yes | SoaringSpot | No | No |
| Accepts JSON task files | Yes (custom schema: [details](https://glideandseek.com/about)) | No | No | Yes | Yes | Yes | SoaringSpot | No | No |
| [SoaringSpot](https://www.soaringspot.com/en_gb/) Integration via API and key & secret | Yes (no need for key & secret) | No | No | No | No | Yes | Yes (No key needed) | Yes (no API key needed) | Yes (no key needed) |
| Provides live scoring of task | No | Yes | No | No | No | Yes | Yes (Speed, DH & AAT) SGP Starts | No | Yes (Racing, AAT & SGP) |
| Can display multiple tasks for different classes at same time | Yes | No | No | Yes | Yes | Yes | Gliders | Yes | Yes (Pro): Presenter mode draws the tasks of all classes on the map at the same time, each in its class colour. The normal view shows one task at a time, but can additionally display the gliders of the other classes |
| Open Source | No | [Yes](https://github.com/Turbo87/ogn-web-viewer) | No | [Yes](https://github.com/glidernet/ogn-live) | No | No | [Yes](https://github.com/ifly7charlie/onglide) | No | No |

## Software tools for tracking

### CUP to OGN converter

Here you can find a JAVA based CUP to OGN (JSON) task file converter.  
[cupToOGN-Task](https://github.com/ubx/cupToOGN-Task)

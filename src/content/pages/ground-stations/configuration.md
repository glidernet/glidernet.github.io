---
title: "Receiver Configuration File"
description: "Receiver configuration file format and parameter reference (Aug 2026)."
path: "/ground-stations/configuration/"
section: "ground-stations"
layout: "article"
breadcrumb:
  - label: "Home"
    href: "/"
  - label: "Ground Stations"
    href: "/ground-stations/"
  - label: "Receiver Configuration File"
    href: "/ground-stations/configuration/"
---

## Receiver configuration file

The OGN receiver station configuration is kept in a libconfig-style text file, normally one file per receiver site. This file describes the SDR, RF settings, antenna position, APRS receiver name and optional network/debug settings.

Do not confuse this receiver configuration file with /etc/rtlsdr-ogn.conf. The /etc/rtlsdr-ogn.conf file is the service wrapper configuration: it tells the service which binary to run and which receiver configuration file to pass to it.

On many installations the receiver configuration file is a file such as:

```
LFLE.conf
EPZR.conf
myPlace.conf
```

The receiver configuration file is passed as an argument when starting ogn-rf / ogn-decode, or is referenced from the service configuration.

## File format

The file uses the libconfig configuration format. Important rules:

- groups use braces: RF: { ... };,
- assignments end with semicolon: FreqCorr = 0;,
- comments start with #,
- strings should be quoted when they contain punctuation or special characters,
- names are case-sensitive.

Example:

```
RF:
{
  FreqCorr = 0;

  OGN:
  {
    Gain = 22.9;
  };
};
```

For the general syntax, see:

- [libconfig manual](https://hyperrealm.github.io/libconfig/libconfig_manual.html)

## Minimum settings

A basic receiver configuration normally needs:

- SDR frequency correction, often 0 for modern TCXO dongles,
- optional bias-T power when powering a mast-head LNA from the SDR,
- OGN RF gain or automatic gain-control limits,
- antenna latitude, longitude and altitude,
- APRS receiver name,
- optional APRS server override.

Example:

```
RF:
{
  FreqCorr = 0;

  # Optional: only when using an RTL-SDR.com V3 compatible dongle
  # and a preamp powered from the SDR bias-T.
  # BiasTee = 1;

  OGN:
  {
    Gain = 22.9;
  };
};

Position:
{
  Latitude  = +51.4966450;
  Longitude =  -0.1763410;
  Altitude  = 19;
};

APRS:
{
  Call = "London";
};
```

## Parameter reference

This table lists the most commonly used receiver configuration parameters. Defaults can depend on the receiver software version and command-line options, so treat them as practical starting values rather than a guarantee for every installation.

| Section | Parameter | Unit / type | Default | Description |
| --- | --- | --- | --- | --- |
| RF | FreqCorr | ppm | 0 | SDR frequency correction. Older dongles may need measured correction from gsm\_scan. |
| RF | BiasTee | boolean/integer | none/not-active | 0=Disables, 1=Enables SDR bias-T power for a mast-head LNA when supported by the dongle and driver. |
| RF | Device | integer index | 0 (first RTLSDR) | Selects RTL-SDR device by USB enumeration index. |
| RF | DeviceSerial | string | none | Selects RTL-SDR device by serial number; useful when USB enumeration order changes. |
| RF | PipeName | IP:port | localhost:50010 | Method to pass RF data from ogn-rf to ogn-decode, useful for multiple receivers. |
| RF | FreqPlan | integer enum | automatic from the Lat/Lon | Overrides regional frequency plan when required by local instructions. |
| RF.GSM | CenterFreq | MHz | none | GSM center frequency used only for frequency calibration. |
| RF.GSM | Gain | dB | 20.0 | SDR gain used during GSM calibration; too much gain can be harmful. |
| RF.OGN | Gain | dB | automatic | SDR gain for OGN reception |
| RF.OGN | MinNoise | dB | 2.0 | Lower noise limit for automatic gain control in RTLSDR-OGN 0.3.2 and later. |
| RF.OGN | MaxNoise | dB | 6.0 | Upper noise limit for automatic gain control in RTLSDR-OGN 0.3.2 and later. |
| Position | Latitude | degrees | none, must be set | Antenna latitude, signed decimal degrees. |
| Position | Longitude | degrees | none, must be set | Antenna longitude, signed decimal degrees. |
| Position | Altitude | meters AMSL | none, must be set | Antenna altitude above mean sea level, including mast/roof height. |
| APRS | Call | string, max. 9 chars | OGRxxxxxx from MAC | Public receiver name/callsign. Use the receiver naming convention. |
| APRS | Server | host:port | aprs.glidernet.org:14580 | Optional APRS server override. Most stations should use the default. |
| DDB | UseAsWhitelist | boolean/integer | 0 | Strict opt-in mode for the OGN device database. Use only when the privacy/visibility effect is understood. |
| HTTP | Port | TCP port | 8080 | Diagnostic HTTP page port; useful when multiple receivers run on one computer. |

## RF section

The RF section describes the SDR receiver and radio parameters.

### Frequency correction

FreqCorr is the SDR oscillator correction in parts per million:

```
RF:
{
  FreqCorr = 0;
};
```

Modern RTL-SDR dongles with a TCXO normally need little or no correction. For these dongles, start with:

```
FreqCorr = 0;
```

and skip GSM calibration unless reception results suggest a frequency problem.

Older or cheaper dongles can have errors of tens of ppm. A 100 ppm error at 868 MHz is about 86.8 kHz, which is large enough to prevent reliable reception. For those dongles, measure the correction with gsm\_scan as described in the [manual installation guide](/ground-stations/installation/manual/).

### GSM calibration

The GSM subsection is only needed when using GSM signals to measure dongle frequency correction.

```
RF:
{
  GSM:
  {
    # [MHz] GSM center frequency used for calibration
    CenterFreq = 952.8;

    # [dB] receiver gain during GSM calibration
    Gain = 40.0;
  };
};
```

GSM signals are strong, so excessive gain can make the calibration worse. If you use a modern TCXO dongle and FreqCorr = 0 works, this section can usually be omitted.

### Bias-T power

Some RTL-SDR dongles, such as the RTL-SDR Blog V3, can power a mast-head LNA through the coaxial cable. Enable this only when the hardware and driver support it and when the connected RF chain is safe to power this way.

```
RF:
{
  BiasTee = 1;
};
```

See also:

- [manual installation guide, bias-T section](/ground-stations/installation/manual/#optional-rtl-sdrcom-v3-bias-t-support)

### SDR device selection

If several RTL-SDR dongles are connected, select the dongle by index or serial number:

```
RF:
{
  Device = 0;              # 0 = first RTL-SDR, 1 = second RTL-SDR, ...
  # DeviceSerial = "00000001";
};
```

For multiple receiver setups, see:

- [multiple receiver configuration on Raspberry Pi](/ground-stations/multiple-receivers/)

## OGN RF subsection

The RF.OGN subsection controls the receiver gain used for OGN/FLARM/ADS-L-band reception.

### Fixed gain

A fixed gain is configured with RF.OGN.Gain:

```
RF:
{
  OGN:
  {
    Gain = 22.9;
  };
};
```

Valid RTL-SDR tuner gain values are hardware-dependent. Common values include:

```
0.0 0.9 1.4 2.7 3.7 7.7 8.7 12.5 14.4 15.7 16.6
19.7 20.7 22.9 25.4 28.0 29.7 32.8 33.8 36.4
37.2 38.6 40.2 42.1 43.4 43.9 44.5 48.0 49.6
```

Use enough gain for good sensitivity, but not so much that the RTL-SDR frontend overloads. Strong nearby transmitters can make a high gain setting worse rather than better.

### Automatic gain control

Starting from RTLSDR-OGN version 0.3.2, automatic gain control is available. It adjusts the tuner gain to keep the measured input noise inside configured limits:

```
RF:
{
  OGN:
  {
    # [dB] replace with numeric limits chosen for the station
    # MinNoise = ...;
    # MaxNoise = ...;
  };
};
```

Use automatic gain control when the local RF environment changes or when you want the receiver to adapt within defined noise limits. Use fixed gain when you want a simple known setting.

## Regional frequency plan

The receiver software can select regional ISM and GSM band plans from the configured receiver position. This is why correct coordinates are important.

In some regions, such as North America, South America and Israel, FLARM/OGN frequency use differs from the European plan. The manual installation guide notes that those regions may need:

```
RF:
{
  FreqPlan = 2;
};
```

Check the current regional instructions before deploying a receiver outside Europe.

## Position section

The Position section must describe the receiver antenna position, not the building entrance, clubhouse or approximate airfield center.

```
Position:
{
  # [deg] antenna coordinates
  Latitude  = +51.4966450;
  Longitude =  -0.1763410;

  # [m] altitude above mean sea level, including antenna height
  Altitude  = 19;
};
```

Use as accurate a position as practical. The receiver position is used for:

- map display,
- receiver coverage analysis,
- distance and sensitivity estimates,
- automatic regional frequency-plan selection.

Useful tools:

- [elevation finder](https://www.freemaptools.com/elevation-finder.htm)
- [OGN lat/lon and geoid calculator](http://schellenberg.nl/ogn/index-latlon.html)

## APRS section

The APRS section gives the public receiver name and optional server settings.

```
APRS:
{
  Call = "London";
};
```

Choose a receiver name with at most 9 characters where possible. Use simple letters and numbers; avoid spaces and special characters.

For airfields, use an international code such as EPKA when appropriate. For other locations, use a specific location name.

See:

- [receiver naming convention](/ground-stations/naming/)
- [list of receivers](/ground-stations/receivers/)

### Custom APRS server

Most stations should use the default OGN server configuration. If you operate a local APRS server or proxy, configure it explicitly:

```
APRS:
{
  Server = "localhost:14580";
};
```

If you do this, you are responsible for forwarding packets to the OGN network where appropriate.

## DDB section

The optional DDB section controls use of the OGN device database.

To enforce strict opt-in handling:

```
DDB:
{
  UseAsWhitelist = 1;
};
```

Use this only when you understand the privacy and operational effect. A whitelist configuration can prevent reports from devices that are not accepted by the database policy.

## HTTP section

The optional HTTP section changes the receiver diagnostic web page port.

```
HTTP:
{
  Port = 8080;
};
```

This is mainly useful when several receivers run on the same computer.

## Template

The following template shows common fields. Keep only the options you need.

```
RF:
{
  # [ppm] SDR frequency correction.
  # Modern TCXO dongles often use 0.
  FreqCorr = 0;

  # Optional: bias-T power for a mast-head LNA.
  # Only enable when supported and safe for the connected RF chain.
  # BiasTee = 1;

  # Optional: select a specific RTL-SDR.
  # Device = 0;
  # DeviceSerial = "00000001";

  # Optional: multiple receiver pipe name.
  # PipeName = "ogn-rf.fifo";

  OGN:
  {
    # Fixed gain:
    Gain = 22.9;

    # Or, on RTLSDR-OGN 0.3.2 and later, automatic gain control:
    # Replace ... with numeric limits chosen for the station.
    # MinNoise = ...;
    # MaxNoise = ...;
  };

  # Optional: GSM calibration for older/non-TCXO dongles.
  # GSM:
  # {
  #   CenterFreq = 952.8;
  #   Gain = 40.0;
  # };
};

Position:
{
  Latitude  = +51.4966450;
  Longitude =  -0.1763410;
  Altitude  = 19;
};

APRS:
{
  Call = "London";

  # Optional:
  # Server = "localhost:14580";
};

# Optional:
# DDB:
# {
#   UseAsWhitelist = 1;
# };

# Optional:
# HTTP:
# {
#   Port = 8080;
# };
```

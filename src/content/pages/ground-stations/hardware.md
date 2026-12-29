---
title: "Hardware & Software"
description: "Receiver hardware and software: antenna, SDR, parts (Aug 2026)."
path: "/ground-stations/hardware/"
section: "ground-stations"
layout: "article"
breadcrumb:
  - label: "Home"
    href: "/"
  - label: "Ground Stations"
    href: "/ground-stations/"
  - label: "Hardware & Software"
    href: "/ground-stations/hardware/"
---

## OGN receiver hardware and software

An OGN receiver is a ground station which listens for aircraft electronic-conspicuity and tracking signals, decodes them in software and forwards valid position reports to the OGN network.

The usual low-cost receiver is built from:

1. a suitable outdoor antenna for the local ISM band,
2. an RTL-SDR compatible USB receiver,
3. a Linux computer, most often a Raspberry Pi or similar small board,
4. coaxial and USB cabling,
5. optionally a mast-mounted LNA, RF filter and outdoor enclosure.

The most important design goal is not the computer. It is the RF installation: antenna position, antenna quality, cable loss, filtering and receiver overload margin.

## Why the RF installation matters

Aircraft tracking signals in the 868/915 MHz ISM bands are weak. Transmit powers can be low, and aircraft antennas are often small quarter-wave antennas installed in non-ideal locations. Gliders, paragliders and light aircraft also fly much lower than airliners, so antenna height and a clear horizon matter more than for ADS-B reception.

For this reason, a receiver with a good antenna in a clear position can outperform a more expensive receiver installed behind obstacles or with lossy cable.

A practical target is:

- clear view of the horizon,
- vertical polarization,
- low-loss coaxial cable or the SDR/LNA placed close to the antenna,
- filtering when strong nearby transmitters are present,
- reliable power and network connection.

## Minimal receiver build

A simple and effective receiver normally consists of:

| Part | Practical recommendation | Notes |
| --- | --- | --- |
| Antenna | outdoor vertical antenna for the local band | 868 MHz in Europe; 902-928 MHz in North America; check regional rules |
| SDR | RTL-SDR compatible USB receiver with R820T/R820T2 tuner | modern TCXO-based dongles are preferred |
| Computer | Raspberry Pi 3/4 or another Linux computer | slower boards may need protocol or bandwidth compromises |
| Coax | short, low-loss coaxial cable | cable loss before the first LNA directly reduces sensitivity |
| Power | stable 5 V supply for the computer and SDR | voltage drop is common with long USB cables |
| Network | Ethernet, Wi-Fi or mobile internet | station must reach the OGN/APRS servers |

In principle, other SDR hardware can be used when supported by the software stack, but RTL-SDR remains the common low-cost path.

## Proven parts

The following parts have been proven in real OGN receiver installations and are good starting points when building a station. This is not a complete shopping list; it is a short list of known-good choices.

| Part | Why it is useful | Notes |
| --- | --- | --- |
| [OGN groundstation antenna 165 cm](https://shop.segelflugbedarf24.de/Airport-equipment/OGN/OGN-groundstation-antenna-165cm%3A%3A1692.html?language=en) | proven high-performance 868 MHz OGN antenna | the well-known "Chinese antenna"; good practical reference antenna for permanent 868 MHz stations |
| [sysmocom 868 MHz cavity filter](https://shop.sysmocom.de/868-863..870-MHz-cavity-filter-ISM-LoRa-SigFox-Helium/cf866.5-kt30) | strong protection against out-of-band signals near cellular, TV or radio towers | especially useful at difficult RF sites; place after the antenna and before the LNA; not outdoor-rated, so mount in a protected box |
| [Uputronics 868 MHz filtered preamp](https://store.uputronics.com/products/uputronics-filtered-preamps) | filtered LNA powered by bias-T or USB-C; improves sensitivity and helps reject out-of-band intermodulation | place after any external cavity filter and close to the antenna; with bias-T, the coax from LNA to SDR can be much longer; use the correct frequency variant and protect it from weather |
| [RTL-SDR Blog V3 dongle](https://www.rtl-sdr.com/shop/) | TCXO, SMA connector, software-switchable bias-T and good OGN experience | prefer the genuine V3/R820T2 or R860 version; beware of counterfeits |

NOTE: The RTL-SDR Blog V4 is not the recommended default for OGN receiver stations at this time. Although it is a valid SDR product, OGN experience has shown it can perform clearly worse in this application and it may require different driver support. Use the V3 unless the V4 has been specifically tested with the intended OGN receiver software and RF setup.

## Antenna

Use a vertical omnidirectional antenna for the local ISM band. In Europe this is normally 868 MHz. In North America the antenna should cover 902-928 MHz.

A collinear antenna with a realistic gain around 5-9 dBi is a good target for most permanent stations. Avoid antennas with downtilt; choose a radiation pattern which covers the horizon or has slight uptilt.

Be careful with advertised gain. Many cheap antennas overstate it. Judge an antenna partly by its physical size and construction. For example, a very short antenna advertised with high gain around 868 MHz is suspicious.

### Build or buy?

Buying a ready outdoor antenna is usually the easiest route. Building an antenna can work well if you can measure or carefully reproduce a proven design.

#### OGN 165 cm / Chinese 9 dBi antenna

The well-known 165 cm fiberglass "Chinese antenna" was made specifically for OGN ground stations and has performed very well in many installations. It is a practical reference antenna for serious 868 MHz OGN receivers: long enough to have real 9 dBi-class gain, vertically polarized, omnidirectional and suitable for outdoor mast mounting.

It has also been sold in Europe as the OGN groundstation antenna by Segelflugbedarf24. Check current availability before ordering, but this antenna should remain listed because it is a proven OGN-specific choice rather than a generic short "high gain" antenna.

- [OGN groundstation antenna 165 cm](https://shop.segelflugbedarf24.de/Airport-equipment/OGN/OGN-groundstation-antenna-165cm%3A%3A1692.html?language=en)

Useful references:

- Build your own high performance antenna by Pawel
- [5.5 dBi 868 MHz collinear antenna](https://github.com/IRNAS/ttn-irnas-gw/blob/master/Collinear868MHzLoRaantenna.PDF)
- [868 MHz ground-plane antenna](https://www.thethingsnetwork.org/labs/story/simple-homemade-outdoor-868mhz-antenna-groundplane)
- [5.5 dBi 915 MHz collinear antenna](https://github.com/IRNAS/ttn-irnas-gw/blob/master/CollinearLoRaantenna915MHzIRNAS.pdf)
- [ARRL Antenna Book](https://archive.org/details/TheArrlAntennaBook)

Directional antennas such as Yagis can be useful for experiments or targeted coverage, but a normal OGN ground receiver usually uses an omnidirectional antenna.

## Coaxial cable and placement

At 868/915 MHz, coaxial cable loss is significant. Thin cable such as RG174 is unsuitable for long runs. H155, RF-5, Aircell-5 or similar cable is acceptable for moderate lengths; lower-loss cable is better for long outdoor runs.

The loss before the first low-noise amplifier matters most. Good options are:

- put the SDR close to the antenna and run USB or Ethernet down,
- put a filtered LNA directly under the antenna and run coax after it,
- use very low-loss coax for long antenna runs.

When a Uputronics filtered LNA, or a similar good mast-head LNA, is powered by bias-T and mounted directly at the antenna, the coax after the LNA is much less critical. In this configuration, even 30-40 m of H155-class cable has worked without noticeable loss of OGN receiver performance. The important point is that the LNA must be at the antenna; placing it next to the RTL-SDR after a long lossy cable does not recover the weak signal already lost in the cable.

If the SDR is placed near the antenna, use a good screened USB cable and test the cable length before final installation. Some long USB extension cables work well and some do not. A stable power supply is important because voltage drop on USB cables can make the SDR unreliable.

## SDR receiver

The common receiver is an RTL-SDR compatible USB dongle based on the RTL2832U chipset and an R820T/R820T2 tuner.

Modern RTL-SDR dongles with a TCXO are preferred. They normally need little or no frequency correction, so the receiver configuration can often start with:

```
FreqCorr = 0;
```

Older or very cheap dongles can have large crystal frequency errors. Those receivers may need GSM calibration or manual frequency correction before they can receive aircraft packets reliably.

Useful links:

- [DVB-T / RTL-SDR dongles](/ground-stations/hardware/)
- [rtl-sdr project](https://osmocom.org/projects/rtl-sdr/wiki)
- [manual installation guide](/ground-stations/installation/manual/)

## LNA and filtering

An LNA can improve sensitivity, especially when installed close to the antenna. The best practical arrangement is often:

1. antenna,
2. cavity filter, when needed for strong out-of-band signals,
3. low-noise, high-dynamic-range LNA,
4. coaxial cable,
5. SDR receiver.

Many practical installations use a combined filtered LNA at the antenna and power it through bias-T. Some RTL-SDR dongles include software-controlled bias-T support.

Filtering becomes important when the site is close to strong transmitters such as mobile-phone base stations, radio/TV towers, TETRA, amateur radio or other high-power RF sources. A cheap unfiltered SDR can overload; the result is a raised noise floor and much shorter range.

As a rule of thumb, every 6 dB increase in effective noise floor roughly halves the radio range. A 20 dB overload/noise problem can reduce the range by about a factor of 10.

Near cellular base stations, radio towers or TV transmitters, a good cavity filter can be a crucial element. It reduces out-of-band signals before they reach the LNA or SDR and can prevent cross-modulation and frontend overload.

### Proven 868 MHz cavity filter

The sysmocom 868 MHz cavity filter has proven to work well for OGN receiver sites affected by strong nearby transmitters. It covers the 863-870 MHz ISM band, has low insertion loss and is reasonably priced with delivery from Germany.

- [sysmocom 868 MHz cavity filter, 863-870 MHz](https://shop.sysmocom.de/868-863..870-MHz-cavity-filter-ISM-LoRa-SigFox-Helium/cf866.5-kt30)

Useful details from the supplier:

| Parameter | Value |
| --- | --- |
| Pass band | 863-870 MHz |
| Insertion loss | <= 1.0 dB |
| Rejection | >= 40 dB @ 833 MHz; >= 44 dB @ 903 MHz |
| Connectors | SMA female |
| Environment | IP50, not for direct outdoor exposure |

Because it is not an outdoor-rated part, mount it inside a protected box if it is placed near the antenna.

Examples of other useful hardware families include filtered LNAs for 868/869 MHz, 915 MHz filtered LNAs for North America, SAW filters and cavity filters. Check current availability, band, connectors, bias voltage and weatherproofing before buying.

## Computer / CPU board

The receiver software runs on Linux. A Raspberry Pi 3 or Raspberry Pi 4 is a common choice and is powerful enough for a normal receiver configuration. A Raspberry Pi 1 or Zero can still work for simpler reception, but may not have enough CPU for all supported protocols or wider bandwidth.

Other Linux computers can work as long as they have:

- enough CPU power,
- reliable USB for the SDR,
- stable power,
- network connectivity,
- enough storage for logs and temporary files.

Small Intel/AMD mini-PCs, thin clients and other SBCs can be useful where more CPU margin is desired.

## Outdoor enclosure

If equipment is installed near the antenna, protect it from water, condensation, heat, UV and debris. Provide strain relief for cables and avoid putting connectors where water can run into them.

Outdoor boxes should be ventilated or designed to avoid condensation. Do not rely on an indoor USB dongle or Raspberry Pi case for mast installation.

Example reference:

- [Outdoor PipePi enclosure](https://github.com/csindle/ogn-hardware/blob/master/README.md)

## Receiver sensitivity

Measured RTL-SDR based OGN receiver sensitivity is discussed in the FAQ. In laboratory measurements, the receiver reached approximately:

| Packet type | Error correction | Approximate level at 10% packet error rate |
| --- | --- | --- |
| ADS-L | CRC24-based correction | about -113 dBm |
| OGNTP | LDPC FEC | about -114 to -115 dBm |

The practical result from those measurements is that error correction matters: about 4 dB gain for ADS-L at 10% packet error rate, and about 5.5 dB total coding gain for OGNTP because of its stronger LDPC FEC.

Installed station performance can be much better or much worse than the lab number depending on antenna, cable, LNA, filtering, local noise and overload.

Compared with the RTL-SDR-only laboratory baseline described in the note, a good Uputronics-type filtered LNA mounted at the antenna can typically improve effective receiver performance by about 3-5 dB, provided the receiver is not overloaded by strong out-of-band signals. At difficult RF sites, the cavity filter before the LNA may be needed to obtain this benefit.

See:

- [Frequently Asked Questions](/about/faq/)
- Bit error correction and receiver sensitivity measurements (PDF)

## Software

The OGN receiver software is normally installed on Linux. The receiver consists of two main processes:

| Process | Role |
| --- | --- |
| ogn-rf | acquires SDR samples and converts the RF band into spectral data |
| ogn-decode | detects, demodulates and decodes packets, then forwards position reports |

The receiver may acquire 1 MHz or 2 MHz of RF bandwidth depending on configuration and CPU capacity. Within that bandwidth it can decode several systems in parallel, depending on regional frequency plan and enabled protocol support.

### Installation options

The usual options are:

- ready-to-use Raspberry Pi image, where available,
- manual installation on Raspberry Pi or another Linux computer,
- advanced/manual deployment for custom hardware or multiple receivers.

Start here:

- [downloads](/ground-stations/downloads/)
- [manual installation guide](/ground-stations/installation/manual/)
- [receiver configuration file](/ground-stations/configuration/)
- [software troubleshooting guide](/ground-stations/troubleshooting/)

### Configuration topics

Important receiver configuration topics include:

- receiver name and position,
- regional frequency plan,
- SDR frequency correction, often zero for TCXO dongles,
- RF gain or automatic gain control,
- optional bias-T power,
- enabled protocols,
- APRS/network settings.

Starting from RTLSDR-OGN version 0.3.2, automatic gain control can adjust the tuner gain to keep the measured input noise within configured limits:

```
RF:
{
  OGN:
  {
    MinNoise = ...;
    MaxNoise = ...;
  };
};
```

The configuration file uses libconfig syntax. For syntax rules, see:

- [libconfig manual](https://hyperrealm.github.io/libconfig/libconfig_manual.html)

## Useful related pages

- [Frequently Asked Questions](/about/faq/)
- [manual installation guide](/ground-stations/installation/manual/)
- [receiver configuration file](/ground-stations/configuration/)
- [receiver naming convention](/ground-stations/naming/)
- [prevent SD card corruption](/ground-stations/reliability/)
- [firewall rules](/ground-stations/firewall/)
- [adding e-mail notifications](/ground-stations/reliability/)
- [Raspberry Pi installation guide](/ground-stations/installation/raspberry-pi/)
- [ODROID-U3 installation guide](/ground-stations/installation/other-boards/)
- [ODROID-C1/C1+ installation guide](/ground-stations/installation/other-boards/)
- [RK3188 installation guide](/ground-stations/installation/other-boards/)

### CPU Boards - performance comparison

Please find below some performance comparison we've done for a set of most popular mini cpu-boards evaluated for OGN receivers.  
In our tests we used **sysbench** in different configurations.

Please note the results are ordered from most-performant (left) to least performant (right).

## Benchmarks

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | ODROID-XU4 (Exynos5422 Cortex-A15 2Ghz and Cortex-A7 8-cores) | ODROID-U3 (Exynos4412 Prime Cortex-A9 4-cores) | Raspberry Pi3 (1.2GHz 64-bit 4-core ARM Cortex-A53 (~10x Pi1 perf)) | Rockchip RK3188 (e.g. MK809 IV 4-cores) | Odroid-C1 (ARM Cortex-A5 4-cores) | OrangePi One (Allwinner H3 Cortex A7 4-cores) | Raspberry Pi2 (900MHz 4-core ARM Cortex-A7 CPU (~6x Pi1 perf)) | Olimex A20-OLinuXino-LIME (ARM Cortex-A7 2-cores) | Banana Pi (ARM Cortex-A7 2-cores) | Cubieboard3 (ARM Cortex-A7 2-cores) | Cubieboard2 (ARM Cortex-A7, 2-cores) | BeagleBone Black (ARM Cortex-A7, 1-core) | Raspberry Pi Zero W(ARM1176JZF-S (ARMv6k) 1-core) | BeagleBone (ARM Cortex-A8, 1-core) | Raspberry Pi (ARM1176JZF-S (ARMv6k) 1-core) |
| Price | 74$ (<http://hardkernel.com> + 19$ for shipping!)  80€ (<http://pollin.de>) | 65$ (<http://hardkernel.com> + 25$ for shipping!)  70€ (<http://pollin.de>) | ~43$  39€ (<http://pollin.de>) | ~44-50$ (ebay)  45€ (<http://amazon.de>) | 44€ (<http://pollin.de>) | $9.99 + ~$4 shipping  ([aliexpress](http://www.aliexpress.com/store/product/Orange-Pi-One-ubuntu-linux-and-android-mini-PC-Beyond-and-Compatible-with-Raspberry-Pi-2/1553371_32603308880.html)) | ~40$  37€ (<http://pollin.de>) | 33€ (<https://www.olimex.com>)  40€ (<http://exp-tech.de>) | ~40€, 75€ (kit) (amazon)  35€ (<http://redcoon.de>) | 88€ (<http://pollin.de>) | ~68$  63€ (<http://pollin.de>) \_  58€(ebay, free shipment) | 48€ (<http://pollin.de>) | 11€ (<https://www.kiwi-electronics.nl>) | 78€ (<http://rs-components.com>) | ~48$  30€ (<http://pollin.de>) |
| CPU |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | odroid-xu4.png | odroid-u3.png | r-pi3modelB.jpg | rk3188.png | odroid-c1.png | Orange-Pi-One.jpg | r-pi2modelB.png | A20-OLinuXino-LIME-1.jpg | banana-pi.png | Cubieboard_3.png | cubie2.png | Beaglebone_Black.png | raspberry_zero_w.jpeg | Beaglebone_White.png | r-pi.png |
| 1 Thread | **8.7536s** | **13.9420s** | **19.6445s** | **15.1796s** | **23.8167s** | **24.8021s** | **31.0962s** | **28.6889s** | **29.5346s** | **29.0845s** | **32.6901s** | **29.4214s** | **37.3745s** | **40.9213s** | **54.0791s** |
| 2 Threads | **4.3783s** | **6.9756s** | **9.8471s** | **8.4593s** | **11.5903s** | **12.4252s** | **15.6131s** | **14.4584s** | **14.4951s** | **14.6567s** | **20.4404s** | **29.3900s** | **37.4377s** | **40.7818s** | **54.2914s** |
| 4 Threads | **2.1944s** | **3.4863s** | **4.9428s** | **5.0010s** | **5.8368s** | **6.2781s** | **7.8286s** | **14.4678s** | **14.5026s** | **14.7216s** | **20.3010s** | **29.3866s** | **37.4271s** | **40.8213s** | **54.2213s** |
| MEMORY |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 256M | **5109.55 MB/sec** | **3567.99 MB/sec** | **1531.52 MB/sec** | **1908.11 MB/sec** | **1448.41 MB/sec** | **1075.59 MB/sec** | **1045.95 MB/sec** | **1253.92 MB/sec** | **1147.46 MB/sec** | **1131.00 MB/sec** | **1027.03 MB/sec** | **560.11 MB/sec** | **405.59 MB/sec** | **564.73 MB/sec** | **352.03 MB/sec** |
| 512M | **5132.19 MB/sec** | **4192.24 MB/sec** | **1928.87 MB/sec** | **2022.42 MB/sec** | **1445.04 MB/sec** | **1363.81 MB/sec** | **2140.72 MB/sec** | **1255.08 MB/sec** | **1175.29 MB/sec** | **1084.75 MB/sec** | **1044.92 MB/sec** | **883.35 MB/sec** | **406.97 MB/sec** | **760.91 MB/sec** | **352.66 MB/sec** |

## Notes

Following commands were used to test the board:

```
1 Thread:  sysbench --num-threads=1 --test=cpu --cpu-max-prime=2000 run
2 Threads: sysbench --num-threads=2 --test=cpu --cpu-max-prime=2000 run
4 Threads: sysbench --num-threads=4 --test=cpu --cpu-max-prime=2000 run
256M: sysbench --test=memory --memory-block-size=1M --memory-total-size=256M run
512M: sysbench --test=memory --memory-block-size=1M --memory-total-size=512M run
```

## Conclusions

For new installations it is **strongly recommend** investing in multi-core (at least 2 cores) hardware, as single-core mini boards may have problems dealing with intensive traffic. If in addition to OGN receiver software you plan to run other software on the same hardware (e.g. you are active feeder of ADS-B data to FR24), then definitely do not consider any single-core solution.

If, however, you already have one or you can get one really cheap - for now we recommend to **go for Raspberry Pi!** because of these reasons:

1. OGN receiver software is able to use GPU on Raspberry Pi (and that significantly improves performance, although e.g. BeagleBone Black without the use of GPU proves to offer similar performance as Pi with GPU)
2. The Raspberry community is by far the biggest community. If you have a question or a special problem, then the probability is very high you get a solution if you use a Raspberry Pi


### DVB-T Dongles

## Comparison

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  | rtl-sdr.com "silver" dongle | Flight Aware Pro | Flight Aware Pro Plus | Newgen "green" dongle | Thumbnet N3 | Cheap dongle R820T / R820T2 | Bad dongle (short one) |
| Price | ~20€ (rtl-sdr.com) | ~30€ (amazon.de) | ~36€ (amazon.de) | ~18€ (ebay.de) | ~25-33$ | ~10€ | ~10€ |
| Rating for OGN receiver | +++ | ++ | - / ++ (… read the notes) | ??? | + | + | - |
|  | dvbt_stick_silver.jpg | dvbt_stick_flightaware.jpg | dvbt_stick_flightaware_plus.jpg | dvbt_stick_green.jpg | dvbt_stick_thumbnet.jpg | rtl-buy.png | rtl-dont-buy.png |
| Sensitivity | **good** | **good** | **good** | \*\* ??? | average | good | bad |
| Connector | SMA | SMA | SMA | SMA | F | MCX | MCX |
| Temperature compensated crystal (TCXO) | yes | yes | yes | yes | yes | no | no |
| Aluminium enclosure | yes | no | no | yes | yes | no | no |
| Integrated LNA | no | yes | yes | no | no | no | no |
| Integrated Bias-T | yes | no | no | no | no | no | no |
| Notes | The integrated Bias-T makes the stick excellent for usage with amplifier because you do not need additional power supply |  | Integrated filter for 1090MHz which make it useless for OGN.  Expert only\*\*: you can replace the filter with a filter for 868MHz which makes this stick excellent for OGN | ??? | External 5V DC input | Caution: some of these sticks are sold mentioning the tuner R820T or R820T2 but they have the tuner FC0012 inside. The FC0012 is bad for OGN. Regarding R820T vs R820T2: There is no obvious difference in reception. | they tend to get hot and crystals drift very much off. If you absolutely need to use them - give them good cooling (remove the casing, etc.): |


### Receiver: finding a good location

One of the most important points is the view. The best view is a free horizontally in all directions. In most cases you have buildings or mountains blocking the horizon. You can simulate the receiver coverage with several Tools.  
One good tool is [radio mobile](http://www.ve2dbe.com/rmonline.html). You can also use <http://www.heywhatsthat.com/> (and select "up in the air")  
![Coverage_Simulation_Wank.jpg](/images/wiki/receiver-finding-good-location/Coverage_Simulation_Wank.jpg)

Following parameters were used to make the simulation:

```
Antenna Height: 10m
Mobile Antenna Height: 500m Frequency: 902MHz
Maximum Range: 300km
Base Antenna Gain 9.0dB
Tx Power 0.01W
Rx Line Loss: 0.5dB
Rx Threshold: 0.1mV
```

Not mentioned parameters had the default parameter.

The comparison of the [OGN coverage tool](https://range.glidernet.org/) show that the simulation is quite good.  
![Coverage_Wank.jpg](/images/wiki/receiver-finding-good-location/Coverage_Wank.jpg)

You can quickly check how much coverage there is in an area using either of the coverage maps [OGN coverage map (beta)](https://range.onglide.com/) or [OGN coverage tool](https://range.glidernet.org/) . These tools allow you to choose different parameters to display but 'lowest altitude AGL' and 'expected gap' give a good indication of how good the existing local coverage is. Signal strengths are less predictive due to variable quality of aircraft installations and transmit power differences. Having many receivers in an area improves reliability and coverage closer to the ground.


### Radio Stuff

## Antenna

To receive radio signals you need an efficient antenna placed at a good location ideally with an unobstructed view of the horizon. So once again, [finding a good location for your antenna](/ground-stations/hardware/) is a key element.

## Noise

Our environment is full of E-M (electro-magnetic) noise. One very obvious source is the CPU and other digital electronics.  
As signals we seek to receive are very weak, to maximize our chances we must not let the noise enter the receiver input.

The obvious way the noise can enter the receiver is when you place the antenna close to the source of this noise.  
The less obvious way is when the antenna is not well balanced and all its cabling becomes part of the antenna.  
To give an example: if you place a 1/4 wave stick somewhere without a proper ground, the coax the suns to the sticks becomes part of the antenna.  
It will thus as well receive whatever signal or noise, for example the noise radiated by CPU or USB transmissions.  
Good ground for the 1/4 wave, ferrite cores on the coax can help to minimize this type of noise.  
[This article](http://www.hard-core-dx.com/nordicdx/antenna/ground/ground2.html) may give you an idea

## Receiver

To receive glider signals we use cheap SDR (Software Defined Radio) receivers - actually these are hacked DVB-T USB dongles.  
You tell them frequency (24-1700MHz) and bandwidth (1-3MHz) you wish to listen to and they send you back raw digitized RF data in a form of 8-bit I/Q samples.  
The processing that follows is all done in software which gives us great flexibility but puts lot of demand on the CPU.

The other aspect is the dynamic range: we only have 8-bit data, thus our receiver is prone to overload by strong signals.  
These can be GSM on 900MHz band and TV on the UHF band. The best way to avoid such problems is to filter them out right at the antenna.  
Here the coax collinear design has the great advantage of being narrow-band: about 5-10MHz.

## Frequency

The frequency stability of the SDR radio is determined by its crystal. As we use cheap USB dongles the crystals are standard ones thus we should expect precision within 50-100ppm. For the most frequently used big black dongles with the R820T receiver we have seen the crystals to be 40-90ppm off.  
This is quite an important factor: at 868MHz 50ppm is 43kHz and the nRF905 signals have +/-50kHz FSK deviation.

Crystal's lack of precision can be corrected, you only need to know how much it is off. Currently we measure the crystal by checking the receiver against the GSM signals which normally are precise to at least 0.1ppm level. The program which does it is **gsm\_scan** which scans the GSM 900MHz, picks up the broadcast channels (BCH) and their frequency bursts (FB) and measures the effective frequency error of the receiver.

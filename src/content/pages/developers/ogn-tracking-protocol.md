---
title: "OGN Tracking Protocol (OGNTP)"
description: "OGNTP radio protocol: physical layer, packet and header formats."
path: "/developers/ogn-tracking-protocol/"
section: "developers"
layout: "article"
breadcrumb:
  - label: "Home"
    href: "/"
  - label: "Developers"
    href: "/developers/"
  - label: "OGN Tracking Protocol (OGNTP)"
    href: "/developers/ogn-tracking-protocol/"
---

## OGN Tracking Protocol

This page describes the OGN Tracking Protocol used by OGN-compatible trackers. It is intended to become a technical specification, not only an implementation note.

The current text specifies the classic OGNTP v1 position packet, also called OGN1 in the firmware source. Other packet families, such as ADS-L, HDR/LDR, FANET interoperability and device-specific extensions, should be documented in separate sections or linked pages.

For bit-exact reference, see the current firmware sources:

- [github.com/pjalocha/ogn-tracker](https://github.com/pjalocha/ogn-tracker)
- [github.com/pjalocha/nrf52-ogn-tracker](https://github.com/pjalocha/nrf52-ogn-tracker)
- [github.com/pjalocha/cubecell-ogn-tracker](https://github.com/pjalocha/cubecell-ogn-tracker)

## Scope

OGNTP is a radio protocol for aircraft tracking and electronic conspicuity. A tracker transmits position, status and optional information packets. OGN ground receivers receive and decode those packets, then forward valid reports into the OGN network.

OGNTP is not FLARM. It uses a different packet format and radio framing. Interoperability is provided mainly through OGN SDR receivers and multi-protocol tracker firmware, which can receive or transmit several systems where supported by hardware, software and local radio rules.

## Physical layer

The classic OGNTP v1 radio signal uses:

| Parameter | Value | Notes |
| --- | --- | --- |
| Modulation | GFSK | Gaussian FSK |
| Gaussian filter | BT = 0.5 |  |
| Frequency deviation | +/-50 kHz |  |
| Chip rate | 100 kbps | after Manchester encoding |
| Information bit rate | 50 kbps | Manchester encoded |
| Payload after sync | 26 bytes | 20 bytes data + 6 bytes FEC |
| Sync length | 8 bytes | for OGN1 |
| Default polarization | vertical | antenna installation dependent |

Regional frequency plans are handled by receiver and tracker firmware. In Europe and Africa, OGNTP commonly uses 868.2 MHz and 868.4 MHz. Other regions use different ISM bands and channel plans. Implementations must comply with local radio regulations for frequency, duty cycle and output power.

## Preamble and sync

The RF chip normally sends a preamble before the sync word. The preamble is used by the receiver for bit and byte synchronization. Preamble details can differ between RF chips, so implementations must be tested for interoperability.

The OGN1 sync pattern used by current firmware is:

```
AA 66 55 A5 96 99 96 5A
```

This sync is followed by the 26-byte OGNTP packet.

The packet structures in the firmware are defined in little-endian CPU order. Common RF chips such as nRF905, CC1101, SPIRIT1 and RFM69 reverse the bit order within each byte before transmission, so the on-air bit order can differ from the C structure view. Implementers should compare against the reference byte stream produced by the firmware.

## OGN1 packet overview

An OGN1 transmitted packet contains 26 bytes after the sync word:

| Bytes | Field | Size | Description |
| --- | --- | --- | --- |
| 0 .. 3 | Header | 32 bits | address, type and packet flags |
| 4 .. 19 | Data | 128 bits | position data or non-position report |
| 20 .. 25 | FEC | 48 bits | LDPC parity bits calculated over bytes 0 .. 19 |

The 20-byte header+data portion is represented by the firmware as:

```
HeaderWord
Data[0]
Data[1]
Data[2]
Data[3]
```

Each 32-bit word is serialized least-significant byte first by the reference implementation.

## Header format

The OGN1 header is a 32-bit word.

| Bits | Width | Name | Meaning |
| --- | --- | --- | --- |
| 0 .. 23 | 24 | Address | aircraft or tracker address |
| 24 .. 25 | 2 | AddrType | 0=random, 1=ICAO, 2=FLARM, 3=OGN |
| 26 | 1 | NonPos | 0=position packet, 1=non-position report |
| 27 | 1 | Parity | even parity over bits 0 .. 27 |
| 28 .. 29 | 2 | Relay | 0=direct, 1=relayed once, 2=relayed twice, 3=relayed three times |
| 30 | 1 | Encrypted | data field is encrypted or custom format |
| 31 | 1 | Emergency | emergency flag, currently not widely used |

The address parity bit is calculated so that the number of 1 bits in header bits 0 .. 27 is even.

If Encrypted is set, the 16-byte data field is not a normal public OGN position/status payload. Receivers that do not know the private format or key should not attempt to decode it as a standard packet.

## Position packet data format

When NonPos = 0 and Encrypted = 0, the 128-bit data field is interpreted as a position packet.

Bit numbering below is per 32-bit data word, with bit 0 the least significant bit of that word in the firmware representation.

| Word | Bits | Width | Name | Unit / coding | Notes |
| --- | --- | --- | --- | --- | --- |
| Data[0] | 0 .. 23 | 24 | Latitude | signed, 0.0008/60 degree | encoded from latitude in 0.0001/60 degree units by shifting right 3 |
| Data[0] | 24 .. 29 | 6 | Time | seconds | UTC second within the minute, 0 .. 59; 63 can mark invalid/out of range |
| Data[0] | 30 .. 31 | 2 | FixQuality | enum | 0=no fix, 1=GPS, 2=D-GPS, 3=other |
| Data[1] | 0 .. 23 | 24 | Longitude | signed, 0.0016/60 degree | encoded from longitude in 0.0001/60 degree units by shifting right 4 |
| Data[1] | 24 .. 29 | 6 | DOP | variable resolution | encoded by EncodeDOP() / UnsVRencode<4>() |
| Data[1] | 30 | 1 | BaroMSB | baro altitude diff sign extension | used with BaroAltDiff |
| Data[1] | 31 | 1 | FixMode | enum | 0=2D, 1=3D |
| Data[2] | 0 .. 13 | 14 | Altitude | meters, variable resolution | GNSS altitude above geoid, encoded by UnsVRencode<12>() |
| Data[2] | 14 .. 23 | 10 | Speed | 0.1 m/s, variable resolution | ground speed, encoded by UnsVRencode<8>() |
| Data[2] | 24 .. 31 | 8 | TurnRate | 0.1 deg/s, signed variable resolution | 0x80 marks absent |
| Data[3] | 0 .. 9 | 10 | Heading | 360/1024 degree | ground track, decoded to 0.1 degree for display |
| Data[3] | 10 .. 18 | 9 | ClimbRate | 0.1 m/s, signed variable resolution | 0x100 marks absent |
| Data[3] | 19 | 1 | Stealth | flag | currently not widely used |
| Data[3] | 20 .. 23 | 4 | AcftType | enum | aircraft type, 0 .. 15 |
| Data[3] | 24 .. 31 | 8 | BaroAltDiff | meters | low 8 bits of standard-pressure-altitude minus GNSS altitude |

The barometric altitude difference is a signed 9-bit value split across BaroMSB and BaroAltDiff. If both parts are zero, barometric altitude is considered absent by current firmware.

### Variable-resolution fields

Several numeric fields use variable-resolution coding. This preserves fine resolution for small values while extending the range for larger values.

The current implementation uses helpers such as:

- UnsVRencode<4>() / UnsVRdecode<4>() for DOP,
- UnsVRencode<8>() / UnsVRdecode<8>() for speed,
- UnsVRencode<12>() / UnsVRdecode<12>() for altitude,
- EncodeSR2V5() / DecodeSR2V5() for turn rate,
- EncodeSR2V6() / DecodeSR2V6() for climb rate.

Approximate decoded ranges are:

| Field | Stored bits | Unit | Approximate decoded range |
| --- | --- | --- | --- |
| DOP | 6 | 0.1 | 0 .. 23.2 |
| Altitude | 14 | m | 0 .. 61432 |
| Speed | 10 | 0.1 m/s | 0 .. 383.2 m/s |
| TurnRate | 8 | 0.1 deg/s | -47.2 .. +47.2 deg/s |
| ClimbRate | 9 | 0.1 m/s | -95.2 .. +95.2 m/s |

## Non-position packets

When NonPos = 1, the data field carries another report type rather than the normal position structure.

Current firmware uses non-position packets for:

| Report type | Meaning | Notes |
| --- | --- | --- |
| 0 | Status report | device status, GPS status, radio noise, voltage, firmware/hardware version and related fields |
| 1 | Info report | packed text information such as registration, model, pilot or device information |
| 2 | Wind or thermal report | position-related wind/thermal information |

This section is not yet a complete bit-level specification. The status, info and wind packet layouts should be expanded from the current OGN1\_Packet source before this page is treated as complete.

## Whitening and encryption

For normal public packets, the 16-byte data field is whitened before FEC is calculated. The header is not whitened.

Current OGN1 firmware whitens the data field by applying the TEA-based key-zero whitening function to two 8-byte blocks:

```
Whiten()
calcFEC()
```

Receivers reverse this operation after receiving and correcting the packet. Whitening is not intended as privacy or authentication; it is used to improve radio-symbol distribution.

If Encrypted is set, the data field is custom/encrypted and normal public decoding does not apply.

## Forward error correction

OGN1 uses LDPC forward error correction. The 20-byte header+data field is 160 bits. The transmitter appends 48 parity bits, giving a 208-bit packet:

```
160 information bits + 48 parity bits = 208 bits = 26 bytes
```

The parity field is calculated by the firmware LDPC\_Encode() function over the 20-byte packet after whitening. Receivers use the corresponding LDPC check/correction logic and may use soft-bit information from the demodulator.

## Packet relay

OGNTP allows trackers to relay packets from other trackers. The purpose is to improve reception of low-flying or ground aircraft by allowing higher aircraft to retransmit their packets.

The Relay header field counts how many times a packet has been relayed:

- 0 means directly transmitted by the source tracker,
- 1 .. 3 mean relayed one to three times.

A relay implementation must avoid unlimited retransmission. When changing the relay count, the transmitter must regenerate FEC because the header is part of the protected packet.

## Reference encoding sequence

A transmitter should follow this sequence for a normal position packet:

1. Clear the packet header and data.  
2. Set Address and AddrType.  
3. Set packet flags such as NonPos, Relay, Encrypted and Emergency.  
4. Calculate the address parity bit.  
5. Encode the position or non-position payload.  
6. Whiten the 16-byte data field for normal public packets.  
7. Calculate the 48-bit LDPC FEC over the 20-byte header+data packet.  
8. Transmit sync followed by the 26 packet bytes using the selected radio configuration.

Example output from the reference encoder:

```
Header: Data [FEC] => 0B123456: E9B75B48 4D917BCF D63A3178 0700C5B9 [2F0E3A3B 39A1] (0)
Bytes: 56 34 12 0B 48 5B B7 E9 CF 7B 91 4D 78 31 3A D6 B9 C5 00 07 3B 3A 0E 2F A1 39
```

## Implementations

Current and historical OGN tracker implementations include:

| Platform | CPU / MCU | RF chip | Firmware |
| --- | --- | --- | --- |
| nRF52 trackers | nRF52840 | SX1262 | [nRF52 OGN tracker firmware](https://github.com/pjalocha/nrf52-ogn-tracker) |
| ESP32 trackers | ESP32 / ESP32-S3 | SX1276 or SX1262 | [ESP32 OGN tracker firmware](https://github.com/pjalocha/ogn-tracker) |
| HELTEC CubeCell | ASR6502 / CubeCell | integrated SX1262-class radio | [CubeCell OGN tracker firmware](https://github.com/pjalocha/cubecell-ogn-tracker) |
| DIY-Tracker, historical | STM32F1 | RFM69 | historical implementation |
| first prototype, historical | STM32F4 | SPIRIT1 | historical implementation |

See also: [OGN Tracker](/pilots/trackers/) and [flashable tracker modules](/pilots/trackers/modules/).

## Open items

This page still needs:

- complete non-position packet bit layouts,
- exact regional frequency-plan tables,
- slot timing and channel-hopping rules,
- signature/authentication details if documented publicly,
- ADS-L/HDR/LDR interoperability references,
- receiver-side acceptance and relay rules.

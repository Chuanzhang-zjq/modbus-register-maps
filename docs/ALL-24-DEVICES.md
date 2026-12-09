# ModbusBench — Full Industrial Modbus RTU Register Reference (24 Devices)

Source: https://modbusbench.odbus-ench.workers.dev/maps/ | JSON API: https://modbusbench.odbus-ench.workers.dev/maps/index.json | Updated: 2026-12-09
All Modbus RTU frames below are computed for Slave ID 1 using standard CRC-16/MODBUS (polynomial 0xA001, initial value 0xFFFF, Lo-Hi byte order).
Verification Note: Reference commissioning profiles compiled from standard vendor protocols. Always confirm exact firmware revision, 0-based vs 1-based offset, and float byte order before writing to live industrial equipment.

## Generic Electromagnetic Flowmeter (DN15–DN1000)
- URL: https://modbusbench.odbus-ench.workers.dev/maps/generic-electromagnetic-flowmeter/
- Vendor: Standard Magmeter Profile | Category: Flowmeter
- Typical Serial Defaults: 9600 bps, 8-N-1, RS-485 RTU (Default Slave ID: 1)
- Default Byte Order: ABCD | Default Function Code: FC03
- Summary: Common Modbus RTU register layout used across standard industrial magnetic flow converters (DN15–DN1000) for instantaneous flow, pipe velocity, forward/reverse totalizers, and empty-pipe excitation alarms.

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Instantaneous Flow Rate | FC03 | 42001 | 2000 (0x07D0) | Float32 (2) | m³/h | `01 03 07 D0 00 02 C4 86` | Real-time volumetric flow |
| Flow Velocity | FC03 | 42003 | 2002 (0x07D2) | Float32 (2) | m/s | `01 03 07 D2 00 02 65 46` | Optimal magmeter range: 1.0–3.0 m/s |
| Flow Percentage | FC03 | 42005 | 2004 (0x07D4) | Float32 (2) | % | `01 03 07 D4 00 02 85 47` | Percent of full-scale upper range value |
| Forward Totalizer (Integer) | FC03 | 42007 | 2006 (0x07D6) | UInt32 (2) | m³ | `01 03 07 D6 00 02 24 87` | Cumulative positive flow integer part |
| Forward Totalizer (Decimal) | FC03 | 42009 | 2008 (0x07D8) | Float32 (2) | m³ | `01 03 07 D8 00 02 45 44` | Fractional part (0.000–0.999) |
| Reverse Totalizer (Integer) | FC03 | 42011 | 2010 (0x07DA) | UInt32 (2) | m³ | `01 03 07 DA 00 02 E4 84` | Cumulative reverse flow integer part |
| Alarm Status Bitmap | FC03 | 42013 | 2012 (0x07DC) | UInt16 (1) | bitmask | `01 03 07 DC 00 01 44 84` | Bit0: Empty Pipe, Bit1: Coil Fault, Bit2: Upper Limit |
| Flow Direction & Unit Code | FC03 | 42014 | 2013 (0x07DD) | UInt16 (1) | enum | `01 03 07 DD 00 01 15 44` | 0=m³/h, 1=L/s, 2=GPM |

Key Commissioning Gotchas:
- Many Chinese and OEM electromagnetic flow converters store IEEE-754 Float32 in ABCD (big-endian) or CDAB (word-swapped) order. If a 50 m³/h pipe reads 1e-38 or 4.2e+20, switch ABCD ↔ CDAB first.
- Totalizers are often split into a 32-bit integer part (m³) and a separate Float32 decimal fraction to avoid IEEE-754 precision loss after 16,777,216 counts.
- Ensure the flowmeter electrode grounding ring is bonded to the fluid and RS-485 shield is grounded at one end only to prevent coil-excitation noise on the serial bus.

FAQ:
- Q: Why does my electromagnetic flowmeter return Illegal Data Address (0x02)?
  A: Most magmeters require reading Float32 pairs starting on an even register boundary with Quantity = 2 (or a multiple of 2). Reading 1 register of a 32-bit float triggers Exception 0x02.
- Q: What baud rate do industrial magmeters ship with?
  A: 9600 bps, 8 data bits, No parity, 1 stop bit (9600-8-N-1) at Slave ID 1 is the most common factory default, though some European converters default to 19200-8-E-1.
- Q: Why does the totalizer stop incrementing above 16 million on a single Float32?
  A: Standard 32-bit IEEE-754 floats only have 24 bits of mantissa (~7 decimal digits). Well-designed magmeters split totalizers into a 32-bit integer register plus a decimal float register.

## Krohne OPTIFLUX / IFC 300 Magmeter
- URL: https://modbusbench.odbus-ench.workers.dev/maps/krohne-ifc-300/
- Vendor: Krohne | Category: Flowmeter
- Typical Serial Defaults: 19200 bps, 8-E-1 (or 9600-8-N-1), RS-485 RTU
- Default Byte Order: ABCD | Default Function Code: FC04
- Summary: Reference Modbus RTU input and holding register map for Krohne IFC 300 electromagnetic signal converters (OPTIFLUX 2300 / 4300 / 5300) covering volume flow, velocity, conductivity, and totalizer counters.

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Volume Flow Rate | FC04 | 30001 | 0 (0x0000) | Float32 (2) | m³/s (scaled) | `01 04 00 00 00 02 71 CB` | Primary volumetric flow measurement |
| Mass Flow Rate | FC04 | 30003 | 2 (0x0002) | Float32 (2) | kg/s | `01 04 00 02 00 02 D0 0B` | Calculated mass flow using configured density |
| Flow Velocity | FC04 | 30005 | 4 (0x0004) | Float32 (2) | m/s | `01 04 00 04 00 02 30 0A` | Mean fluid velocity across measuring tube |
| Fluid Conductivity | FC04 | 30007 | 6 (0x0006) | Float32 (2) | µS/cm | `01 04 00 06 00 02 91 CA` | Diagnostic electrode conductivity readout |
| Coil Temperature / Diagnostics | FC04 | 30009 | 8 (0x0008) | Float32 (2) | °C | `01 04 00 08 00 02 F0 09` | Internal electronics / coil check value |
| Totalizer 1 (Forward) | FC04 | 30011 | 10 (0x000A) | Float32 (2) | m³ | `01 04 00 0A 00 02 51 C9` | Primary positive volume counter |
| Totalizer 2 (Reverse) | FC04 | 30013 | 12 (0x000C) | Float32 (2) | m³ | `01 04 00 0C 00 02 B1 C8` | Reverse flow counter |
| NAMUR NE107 Diagnostic Status | FC04 | 30021 | 20 (0x0014) | UInt32 (2) | bitmask | `01 04 00 14 00 02 31 CF` | Failure / Function Check / Out of Spec / Maintenance |

Key Commissioning Gotchas:
- Krohne IFC 300 commonly uses Function Code 04 (Read Input Registers, 3xxxx) for live process measurements and Function Code 03 for configuration parameters.
- Factory Modbus parity on European Krohne units is frequently Even (8-E-1) at 19200 bps — check menu C6.1 / Communication on the local display before assuming 9600-8-N-1.
- Verify register numbering offset: Krohne manuals often list 30001-based addresses; subtract 30001 to get the 0-based wire address sent in RTU frames.

FAQ:
- Q: Does Krohne IFC 300 use FC03 or FC04 for live flow values?
  A: Live dynamic measurements are typically exposed via FC04 (Read Input Registers), while meter configuration and totalizer reset commands use FC03/FC06/FC16.
- Q: Why am I getting framing errors on Krohne IFC 300 RS-485?
  A: Check parity first: Modbus RTU specification mandates 11-bit frames (8-E-1 or 8-N-2). Krohne converters often default to Even parity (8-E-1).
- Q: How do I verify byte order on IFC 300 floats?
  A: Read a known non-zero value like conductivity or flow velocity, then paste the 4 raw HEX bytes into ModbusBench's IEEE-754 Float32 tool to compare ABCD vs CDAB.

## Endress+Hauser Promag W / P / H 400
- URL: https://modbusbench.odbus-ench.workers.dev/maps/endress-hauser-promag-400/
- Vendor: Endress+Hauser | Category: Flowmeter
- Typical Serial Defaults: 19200 bps, 8-E-1, RS-485 RTU (Default Address: 247 or 1)
- Default Byte Order: ABCD | Default Function Code: FC03
- Summary: Reference Modbus RTU register map for Endress+Hauser Proline Promag 400 / 300 / 500 electromagnetic flowmeters, including volume flow, velocity, conductivity, totalizers, and Heartbeat diagnostics.

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Volume Flow | FC03 | 42007 | 2006 (0x07D6) | Float32 (2) | m³/h | `01 03 07 D6 00 02 24 87` | Primary volumetric flow (manual reg 2007) |
| Mass Flow | FC03 | 42009 | 2008 (0x07D8) | Float32 (2) | kg/h | `01 03 07 D8 00 02 45 44` | Derived mass flow (manual reg 2009) |
| Corrected Volume Flow | FC03 | 42011 | 2010 (0x07DA) | Float32 (2) | Nm³/h | `01 03 07 DA 00 02 E4 84` | Temperature/density compensated flow |
| Flow Velocity | FC03 | 42013 | 2012 (0x07DC) | Float32 (2) | m/s | `01 03 07 DC 00 02 04 85` | Liquid velocity inside sensor tube |
| Conductivity | FC03 | 42015 | 2014 (0x07DE) | Float32 (2) | µS/cm | `01 03 07 DE 00 02 A5 45` | Process fluid electrical conductivity |
| Totalizer 1 Value | FC03 | 42610 | 2609 (0x0A31) | Float32 (2) | m³ | `01 03 0A 31 00 02 96 1C` | Forward totalizer (manual reg 2610) |
| Totalizer 2 Value | FC03 | 42810 | 2809 (0x0AF9) | Float32 (2) | m³ | `01 03 0A F9 00 02 17 E2` | Reverse / net totalizer (manual reg 2810) |
| Current Diagnostic Code | FC03 | 46821 | 6820 (0x1AA4) | UInt16 (1) | code | `01 03 1A A4 00 01 C2 F1` | Active NAMUR / E+H diagnostic event number |

Key Commissioning Gotchas:
- Endress+Hauser Proline meters often ship with default Modbus Slave ID 247 (0xF7) instead of 1 — scan or check the local display / FieldCare before polling ID 1.
- E+H documentation lists 1-based register numbers (e.g., 2007 = wire address 2006). If readings look shifted by one register, subtract 1 from the manual address.
- Byte order is configurable inside the meter's Communication → Modbus → Byte Order menu (1-0-3-2 / 3-2-1-0 / 0-1-2-3).

FAQ:
- Q: Why is my Endress+Hauser Promag not responding on Slave ID 1?
  A: Factory default Modbus address on many Proline 300/400/500 transmitters is 247 (0xF7) at 19200 bps, Even parity (8-E-1).
- Q: What does Byte Order '1-0-3-2' mean on Endress+Hauser?
  A: In E+H notation, 3-2-1-0 corresponds to standard big-endian ABCD, while 1-0-3-2 corresponds to word-swapped CDAB.
- Q: Should I read E+H Promag registers with 0-based or 1-based addressing?
  A: Modbus RTU frames on the wire are always 0-based. E+H Modbus tables publish 1-based register numbers, so subtract 1 when entering the raw start address.

## Emerson Rosemount 8732EM Magnetic Flowmeter
- URL: https://modbusbench.odbus-ench.workers.dev/maps/rosemount-8732/
- Vendor: Emerson Rosemount | Category: Flowmeter
- Typical Serial Defaults: 9600 bps, 8-N-1, RS-485 RTU (Default Slave ID: 1)
- Default Byte Order: ABCD | Default Function Code: FC03
- Summary: Reference Modbus RTU register map for Emerson Rosemount 8732EM / 8712EM magnetic flowmeter transmitters with volumetric flow rate, totalizers, coil drive status, and empty-pipe diagnostics.

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Volumetric Flow Rate | FC03 | 40247 | 246 (0x00F6) | Float32 (2) | unit | `01 03 00 F6 00 02 24 39` | Primary PV in configured display units |
| Percent of Range | FC03 | 40249 | 248 (0x00F8) | Float32 (2) | % | `01 03 00 F8 00 02 45 FA` | Flow relative to 4–20 mA URV/LRV span |
| Analog Output Current | FC03 | 40251 | 250 (0x00FA) | Float32 (2) | mA | `01 03 00 FA 00 02 E4 3A` | Loop current readout (4.0–20.0 mA) |
| Forward Totalizer | FC03 | 40253 | 252 (0x00FC) | Float32 (2) | unit | `01 03 00 FC 00 02 04 3B` | Cumulative forward volume |
| Reverse Totalizer | FC03 | 40255 | 254 (0x00FE) | Float32 (2) | unit | `01 03 00 FE 00 02 A5 FB` | Cumulative reverse volume |
| Net Totalizer | FC03 | 40257 | 256 (0x0100) | Float32 (2) | unit | `01 03 01 00 00 02 C5 F7` | Forward minus reverse total |
| Flow Velocity | FC03 | 40259 | 258 (0x0102) | Float32 (2) | ft/s or m/s | `01 03 01 02 00 02 64 37` | Velocity in selected length unit |
| Transmitter Status Flags | FC03 | 40261 | 260 (0x0104) | UInt16 (1) | bitmask | `01 03 01 04 00 01 C4 37` | Empty Pipe / Process Noise / Electronics Fault |

Key Commissioning Gotchas:
- Rosemount 8732EM supports selectable floating-point byte order (Modicon vs Rosemount native); check Float32 byte order if values decode as NaN.
- Process variables may be mapped to both Holding Registers (FC03) and Input Registers (FC04) depending on firmware option code M4.
- Always verify engineering units configured in the transmitter (GPM vs L/min vs m³/h), as raw Float32 registers transmit in the transmitter's active display unit.

FAQ:
- Q: How do I tell if a Rosemount 8732EM has Modbus enabled?
  A: Check the model string for the Modbus RS-485 output option and inspect the terminal block for dedicated RS-485 A/B terminals separate from the 4–20 mA HART loop.
- Q: What units do Rosemount 8732 Modbus floats use?
  A: The float registers report values in whatever display engineering units are programmed in the transmitter (for example US GPM or m³/h).

## Yokogawa ADMAG AXF / AXG Magnetic Flowmeter
- URL: https://modbusbench.odbus-ench.workers.dev/maps/yokogawa-admag-axf/
- Vendor: Yokogawa | Category: Flowmeter
- Typical Serial Defaults: 19200 bps, 8-E-1, RS-485 RTU
- Default Byte Order: ABCD | Default Function Code: FC04
- Summary: Reference Modbus RTU register map for Yokogawa ADMAG AXF and AXG Total Insight electromagnetic flowmeters with dual-frequency excitation diagnostics, flow velocity, and adhesion check.

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Volumetric Flow Rate | FC04 | 30001 | 0 (0x0000) | Float32 (2) | m³/h | `01 04 00 00 00 02 71 CB` | Instantaneous flow in active flow unit |
| Flow Rate (%) | FC04 | 30003 | 2 (0x0002) | Float32 (2) | % | `01 04 00 02 00 02 D0 0B` | Percentage of span |
| Flow Velocity | FC04 | 30005 | 4 (0x0004) | Float32 (2) | m/s | `01 04 00 04 00 02 30 0A` | Fluid velocity across bore |
| Mass Flow Rate | FC04 | 30007 | 6 (0x0006) | Float32 (2) | kg/h | `01 04 00 06 00 02 91 CA` | Calculated from fixed fluid density |
| Forward Totalizer | FC04 | 30009 | 8 (0x0008) | Float32 (2) | m³ | `01 04 00 08 00 02 F0 09` | Positive cumulative volume |
| Reverse Totalizer | FC04 | 30011 | 10 (0x000A) | Float32 (2) | m³ | `01 04 00 0A 00 02 51 C9` | Negative cumulative volume |
| Adhesion Diagnostic Level | FC04 | 30015 | 14 (0x000E) | UInt16 (1) | 0–4 | `01 04 00 0E 00 01 50 09` | Electrode insulating coating severity |
| Alarm Status Word | FC04 | 30016 | 15 (0x000F) | UInt16 (1) | bitmask | `01 04 00 0F 00 01 01 C9` | Empty Pipe / Coil Open / Saturation |

Key Commissioning Gotchas:
- Yokogawa AXG Modbus RS-485 uses Input Registers (FC04, 3xxxx) for real-time measurements and Holding Registers (FC03, 4xxxx) for parameter setup and totalizer control.
- Check the Float32 word order register setting in Yokogawa Modbus Setup (Big Endian ABCD vs Little Endian Word Swap CDAB).
- Adhesion diagnostic levels (0–4) are extremely useful for slurry and wastewater pipelines to predict electrode coating before readings drift.

FAQ:
- Q: Does Yokogawa ADMAG AXG support Modbus RTU natively?
  A: Yes, ADMAG AXG models ordered with the Modbus communication option provide an isolated RS-485 Modbus RTU port alongside standard pulse/analog I/O.
- Q: Why does my AXG return exception 0x03 on register writes?
  A: Write-protected parameter registers require disabling software write-protect first and writing valid enum/float ranges using FC16 (Write Multiple Registers).

## Siemens SITRANS F M MAG 6000 / MAG 5000
- URL: https://modbusbench.odbus-ench.workers.dev/maps/siemens-sitrans-mag-6000/
- Vendor: Siemens | Category: Flowmeter
- Typical Serial Defaults: 19200 bps, 8-E-1, RS-485 RTU (USM II Add-on Module)
- Default Byte Order: ABCD | Default Function Code: FC03
- Summary: Reference Modbus RTU register map for Siemens SITRANS F M MAG 6000 with the USM II Modbus RTU RS-485 add-on module, covering volume flow, totalizers, SENSORPROM diagnostics, and error status.

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Absolute Volume Flow | FC03 | 43003 | 3002 (0x0BBA) | Float32 (2) | m³/s | `01 03 0B BA 00 02 E7 CA` | Primary volumetric flow (43003) |
| Relative Flow (%) | FC03 | 43005 | 3004 (0x0BBC) | Float32 (2) | % | `01 03 0B BC 00 02 07 CB` | Flow percentage of Qmax (43005) |
| Mass Flow | FC03 | 43007 | 3006 (0x0BBE) | Float32 (2) | kg/s | `01 03 0B BE 00 02 A6 0B` | Calculated mass flow (43007) |
| Totalizer 1 (Float32) | FC03 | 43015 | 3014 (0x0BC6) | Float32 (2) | m³ | `01 03 0B C6 00 02 26 12` | Forward totalizer (43015) |
| Totalizer 2 (Float32) | FC03 | 43017 | 3016 (0x0BC8) | Float32 (2) | m³ | `01 03 0B C8 00 02 47 D1` | Reverse/net totalizer (43017) |
| Error Status Word | FC03 | 43021 | 3020 (0x0BCC) | UInt16 (1) | bitmask | `01 03 0B CC 00 01 46 11` | Empty Pipe / Excitation / SENSORPROM fault |
| Batch Counter | FC03 | 43023 | 3022 (0x0BCE) | Float32 (2) | m³ | `01 03 0B CE 00 02 A7 D0` | Active batch progress |

Key Commissioning Gotchas:
- Siemens MAG 6000 requires the plug-in USM II Modbus RTU communication module; MAG 5000 shares the mechanical housing but does not accept fieldbus add-on modules.
- Siemens publishes register addresses in 4xxxx format (e.g., 43003 = 0-based address 3002). Always subtract 40001 for raw RTU frame offsets.
- Totalizer 1 and Totalizer 2 are Double (Float64) or Float32 depending on register block — check whether you are reading the 2-register Float32 block or 4-register Float64 block.

FAQ:
- Q: Why are Siemens MAG 6000 flow readings in m³/s instead of m³/h?
  A: SI base units (m³/s and m³) are default in Siemens USM II Modbus registers; multiply m³/s by 3600 in your PLC or HMI to display m³/h.
- Q: Can MAG 5000 use the Modbus RTU module?
  A: No — only the MAG 6000 transmitter supports the plug-in USM II Modbus RTU / PROFIBUS / HART add-on modules.

## ABB ProcessMaster FEP630 / HygienicMaster FEH630
- URL: https://modbusbench.odbus-ench.workers.dev/maps/abb-processmaster-fep630/
- Vendor: ABB | Category: Flowmeter
- Typical Serial Defaults: 9600 or 19200 bps, 8-E-1, RS-485 RTU
- Default Byte Order: ABCD | Default Function Code: FC03
- Summary: Reference Modbus RTU register map for ABB ProcessMaster FEP630 and WaterMaster electromagnetic flowmeters covering volume flow, velocity, conductivity, totalizers, and verification diagnostics.

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Volume Flow Rate | FC03 | 45001 | 5000 (0x1388) | Float32 (2) | m³/h | `01 03 13 88 00 02 40 A5` | Primary volumetric flow |
| Mass Flow Rate | FC03 | 45003 | 5002 (0x138A) | Float32 (2) | kg/h | `01 03 13 8A 00 02 E1 65` | Derived mass flow |
| Flow Velocity | FC03 | 45005 | 5004 (0x138C) | Float32 (2) | m/s | `01 03 13 8C 00 02 01 64` | Fluid velocity |
| Fluid Conductivity | FC03 | 45007 | 5006 (0x138E) | Float32 (2) | µS/cm | `01 03 13 8E 00 02 A0 A4` | Electrode conductivity measurement |
| Forward Totalizer | FC03 | 45011 | 5010 (0x1392) | Float32 (2) | m³ | `01 03 13 92 00 02 61 62` | Positive cumulative volume |
| Reverse Totalizer | FC03 | 45013 | 5012 (0x1394) | Float32 (2) | m³ | `01 03 13 94 00 02 81 63` | Reverse cumulative volume |
| NAMUR Diagnostic Group | FC03 | 45021 | 5020 (0x139C) | UInt16 (1) | bitmask | `01 03 13 9C 00 01 40 A0` | Device health status |

Key Commissioning Gotchas:
- ABB FEP630 Modbus tables separate Floating-Point process variables (FC03/FC04) from Coil control commands (FC05) such as Totalizer Reset.
- If polling multiple non-contiguous registers in one request, ABB transmitters will return Exception 0x02; poll contiguous blocks only.
- Check RS-485 termination dip switches on the communication option card when installing at the end of a daisy chain.

FAQ:
- Q: How do I reset totalizers over Modbus on ABB ProcessMaster?
  A: Totalizer resets are usually triggered via dedicated Modbus Coils (FC05) or a command holding register rather than writing 0 directly to the read-only totalizer float.
- Q: What causes intermittent CRC errors on ABB RS-485 loops?
  A: Missing common signal ground (GND/COM) between the USB-RS485 adapter and the transmitter or missing 120Ω termination on runs longer than 100 m.

## Emerson Micro Motion 5700 / 2700 Coriolis Meter
- URL: https://modbusbench.odbus-ench.workers.dev/maps/emerson-micro-motion-5700/
- Vendor: Emerson Micro Motion | Category: Flowmeter
- Typical Serial Defaults: 9600 bps, 8-O-1 or 8-N-1, RS-485 RTU
- Default Byte Order: ABCD | Default Function Code: FC03
- Summary: Reference Modbus RTU register map for Emerson Micro Motion 5700 and 2700 Coriolis mass flow transmitters covering mass flow, density, temperature, volume flow, drive gain, and mass totalizers.

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Mass Flow Rate | FC03 | 40247 | 246 (0x00F6) | Float32 (2) | kg/h | `01 03 00 F6 00 02 24 39` | Primary Coriolis mass flow (40247) |
| Density | FC03 | 40249 | 248 (0x00F8) | Float32 (2) | g/cm³ | `01 03 00 F8 00 02 45 FA` | Live process fluid density (40249) |
| Process Temperature | FC03 | 40251 | 250 (0x00FA) | Float32 (2) | °C | `01 03 00 FA 00 02 E4 3A` | RTD tube temperature (40251) |
| Volume Flow Rate | FC03 | 40253 | 252 (0x00FC) | Float32 (2) | m³/h | `01 03 00 FC 00 02 04 3B` | Mass flow divided by live density (40253) |
| Mass Totalizer | FC03 | 40259 | 258 (0x0102) | Float32 (2) | kg | `01 03 01 02 00 02 64 37` | Cumulative mass total (40259) |
| Volume Totalizer | FC03 | 40261 | 260 (0x0104) | Float32 (2) | m³ | `01 03 01 04 00 02 84 36` | Cumulative volume total (40261) |
| Drive Gain | FC03 | 40269 | 268 (0x010C) | Float32 (2) | % | `01 03 01 0C 00 02 05 F4` | Tube excitation power — detects gas bubbles |

Key Commissioning Gotchas:
- Micro Motion transmitters famously support both 40247-range (ABCD big-endian) and alternate word-swapped register mirrors — verify which register map block your PLC uses.
- Drive Gain (%) is the #1 diagnostic register on a Coriolis meter: sudden spikes above 50–80% indicate two-phase gas entrainment or slugging.
- Micro Motion factory RS-485 default on legacy 2700 units is often 9600-8-O-1 (Odd parity) or 9600-8-N-1; always check Service Port / ProLink settings.

FAQ:
- Q: Why is Micro Motion register 247 accessed as 246 in Modbus RTU frames?
  A: Micro Motion manuals use 1-based Modicon numbering (40247). Subtract 40001 to obtain the 0-based protocol wire offset 246 (0x00F6).
- Q: What does high Drive Gain on a Coriolis meter indicate?
  A: Drive gain rises sharply when entrained gas, cavitation, or tube fouling dampens tube oscillation. Monitoring register 268 catches air-in-line issues early.

## ABB ACS580 / ACS880 General Purpose VFD
- URL: https://modbusbench.odbus-ench.workers.dev/maps/abb-acs580/
- Vendor: ABB | Category: VFD / Drive
- Typical Serial Defaults: 9600 bps, 8-N-1, Embedded RS-485 EFB (Modbus RTU)
- Default Byte Order: AB | Default Function Code: FC03
- Summary: Reference Embedded Fieldbus (EFB) Modbus RTU register map for ABB ACS580 drives using ABB Drives Profile (Control Word, Reference 1, Status Word, Output Frequency, Motor Current, Torque, DC Bus Voltage).

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Control Word (CW) | FC03 | 40001 | 0 (0x0000) | UInt16 (1) | bitmask | `01 03 00 00 00 01 84 0A` | 0x047E=Ready, 0x047F=Start, 0x0476=Coast Stop (40001) |
| Reference 1 (Speed/Freq) | FC03 | 40002 | 1 (0x0001) | Int16 (1) | 0..20000 | `01 03 00 01 00 01 D5 CA` | 20000 = 100% max speed/freq (40002) |
| Status Word (SW) | FC03 | 40004 | 3 (0x0003) | UInt16 (1) | bitmask | `01 03 00 03 00 01 74 0A` | Bit0: Ready, Bit2: Running, Bit3: Fault (40004) |
| Actual Value 1 (Speed/Freq) | FC03 | 40005 | 4 (0x0004) | Int16 (1) | 0..20000 | `01 03 00 04 00 01 C5 CB` | Actual scaled motor speed/freq (40005) |
| Output Frequency (01.06) | FC03 | 40106 | 105 (0x0069) | Int16 (1) | 0.01 Hz | `01 03 00 69 00 01 54 16` | Raw value ÷ 100 = Hz (40106) |
| Motor Current (01.07) | FC03 | 40107 | 106 (0x006A) | UInt16 (1) | 0.01 A | `01 03 00 6A 00 01 A4 16` | Raw value ÷ 100 = Amps (40107) |
| Motor Torque (01.10) | FC03 | 40110 | 109 (0x006D) | Int16 (1) | 0.1 % | `01 03 00 6D 00 01 15 D7` | Raw value ÷ 10 = % nominal torque (40110) |
| DC Bus Voltage (01.11) | FC03 | 40111 | 110 (0x006E) | UInt16 (1) | 0.01 V | `01 03 00 6E 00 01 E5 D7` | DC link voltage (40111) |

Key Commissioning Gotchas:
- To control the ACS580 over Modbus RTU, set parameter 58.01 = Modbus RTU and switch Start/Stop & Reference selection (20.01 / 28.11) to EFB.
- ABB Drives Profile requires a state-machine transition on Control Word 40001 (0x047E Ready → 0x047F Run); writing 0x047F cold without 0x047E first is ignored.
- Speed Reference 1 (40002) is scaled 0–20000 = 0%–100% of maximum frequency (parameter 30.14).

FAQ:
- Q: Why won't my ABB ACS580 start when I write 0x047F to 40001?
  A: ABB Drives Profile enforces a startup handshake: first write 0x047E (Ready to Switch On), wait for Status Word Bit 0/1, then write 0x047F (Run). Also ensure the drive is in Remote mode, not Local.
- Q: What does scaling 0–20000 mean on ACS580?
  A: For ABB Drives Profile, 20000 represents 100.0% of the configured max frequency (or speed), and -20000 represents -100.0% reverse.

## Siemens SINAMICS G120 (CU240E-2 / CU250S-2)
- URL: https://modbusbench.odbus-ench.workers.dev/maps/siemens-sinamics-g120/
- Vendor: Siemens | Category: VFD / Drive
- Typical Serial Defaults: 19200 bps, 8-E-1, RS-485 RTU (USS / Modbus Port)
- Default Byte Order: AB | Default Function Code: FC03
- Summary: Reference Modbus RTU register map for Siemens SINAMICS G120 / G120C inverters covering STW1 Control Word, HSW Frequency Setpoint, ZSW1 Status Word, Actual Frequency, Current, and Fault Code.

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| STW1 Control Word | FC03 | 40100 | 99 (0x0063) | UInt16 (1) | bitmask | `01 03 00 63 00 01 74 14` | 0x047E=Ready, 0x047F=Run, 0x04FE=Fault Ack (40100) |
| HSW Frequency Setpoint | FC03 | 40101 | 100 (0x0064) | Int16 (1) | 0..16384 | `01 03 00 64 00 01 C5 D5` | 16384 (0x4000) = 100% p2000 ref freq (40101) |
| ZSW1 Status Word | FC03 | 40110 | 109 (0x006D) | UInt16 (1) | bitmask | `01 03 00 6D 00 01 15 D7` | Bit2: Running, Bit3: Fault Active (40110) |
| HIW Actual Frequency | FC03 | 40111 | 110 (0x006E) | Int16 (1) | 0..16384 | `01 03 00 6E 00 01 E5 D7` | Actual speed scaled to p2000 (40111) |
| Output Frequency | FC03 | 40341 | 340 (0x0154) | UInt16 (1) | 0.01 Hz | `01 03 01 54 00 01 C4 26` | Actual Hz × 100 (40341) |
| Motor Current | FC03 | 40342 | 341 (0x0155) | UInt16 (1) | 0.01 A | `01 03 01 55 00 01 95 E6` | Actual Amps × 100 (40342) |
| DC Link Voltage | FC03 | 40345 | 344 (0x0158) | UInt16 (1) | 1 V | `01 03 01 58 00 01 04 25` | DC bus voltage (40345) |
| Active Fault Number | FC03 | 40400 | 399 (0x018F) | UInt16 (1) | code | `01 03 01 8F 00 01 B4 1D` | Current SINAMICS F-code (40400) |

Key Commissioning Gotchas:
- Enable Modbus RTU on SINAMICS G120 by setting p2030 = 2 (Modbus RTU) and selecting Macro 21 (Modbus control).
- Frequency Setpoint 40101 uses 0x4000 (16384 decimal) = 100% of reference frequency p2000 (usually 50 Hz or 60 Hz).
- Like ABB, SINAMICS STW1 requires a rising edge on Bit 0 (0x047E → 0x047F) to start the motor safely.

FAQ:
- Q: How do I convert Hz to the SINAMICS G120 Modbus setpoint?
  A: If p2000 = 50.0 Hz, Setpoint = round((TargetHz / 50.0) × 16384). For example, 25 Hz = 8192 (0x2000).
- Q: Why does G120 trip on F01910 (Fieldbus Setpoint Timeout)?
  A: If the Modbus master stops polling for longer than p2040 (default ~100–2000 ms), G120 trips safely. Keep a steady poll interval or adjust p2040.

## Yaskawa GA500 / V1000 / A1000 AC Drive
- URL: https://modbusbench.odbus-ench.workers.dev/maps/yaskawa-ga500/
- Vendor: Yaskawa | Category: VFD / Drive
- Typical Serial Defaults: 9600 bps, 8-N-1, RS-485 MEMOBUS/Modbus RTU
- Default Byte Order: AB | Default Function Code: FC03
- Summary: Reference MEMOBUS / Modbus RTU register map for Yaskawa GA500, V1000, and A1000 VFDs including Run Command (0x0001), Frequency Reference (0x0002), Drive Status (0x0020), Output Freq, Current, and DC Bus.

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Operation Command | FC03 | 40002 | 1 (0x0001) | UInt16 (1) | bitmask | `01 03 00 01 00 01 D5 CA` | Bit0: Fwd Run, Bit1: Rev Run, Bit3: Fault Reset |
| Frequency Reference | FC03 | 40003 | 2 (0x0002) | UInt16 (1) | 0.01 Hz | `01 03 00 02 00 01 25 CA` | 5000 = 50.00 Hz (depends on o1-03) |
| Drive Status 1 | FC03 | 40033 | 32 (0x0020) | UInt16 (1) | bitmask | `01 03 00 20 00 01 85 C0` | Bit0: Running, Bit1: Zero Speed, Bit2: Rev, Bit3: Fault Reset |
| Frequency Reference Monitor | FC03 | 40036 | 35 (0x0023) | UInt16 (1) | 0.01 Hz | `01 03 00 23 00 01 75 C0` | Active frequency reference |
| Output Frequency | FC03 | 40037 | 36 (0x0024) | UInt16 (1) | 0.01 Hz | `01 03 00 24 00 01 C4 01` | Actual motor frequency × 100 |
| Output Current | FC03 | 40039 | 38 (0x0026) | UInt16 (1) | 0.01 A | `01 03 00 26 00 01 65 C1` | Actual motor current (scaling varies by frame size) |
| Output Voltage | FC03 | 40040 | 39 (0x0027) | UInt16 (1) | 0.1 V | `01 03 00 27 00 01 34 01` | Motor output voltage |
| DC Bus Voltage | FC03 | 40050 | 49 (0x0031) | UInt16 (1) | 1 V | `01 03 00 31 00 01 D5 C5` | Main circuit DC bus voltage |

Key Commissioning Gotchas:
- Yaskawa calls Modbus RTU 'MEMOBUS' and publishes addresses in hexadecimal (e.g. 0x0001 = Run Command, 0x0024 = Output Frequency). Enter the exact 0-based hex/dec offset directly.
- Set b1-01 = 2 (Freq Ref via MEMOBUS) and b1-02 = 2 (Run Cmd via MEMOBUS), then cycle power or trigger Enter command after H5 communication changes.
- When writing parameter registers (non-volatile EEPROM), avoid continuous cyclical writes — write only to RAM command registers 0x0001 and 0x0002 during normal operation.

FAQ:
- Q: Why didn't my Yaskawa GA500/V1000 respond after changing H5-01/H5-02?
  A: Communication parameter changes (slave address H5-01, baud rate H5-02, parity H5-03) require a full power cycle of the drive to take effect.
- Q: What value starts a Yaskawa drive forward at 30.00 Hz?
  A: Write 3000 (0x0BB8) to register 0x0002, then write 0x0001 to register 0x0001 (or write both in one FC16 frame).

## Danfoss VLT AutomationDrive FC 302 / FC 102
- URL: https://modbusbench.odbus-ench.workers.dev/maps/danfoss-vlt-fc302/
- Vendor: Danfoss | Category: VFD / Drive
- Typical Serial Defaults: 9600 bps, 8-E-1, Built-in RS-485 FC Port
- Default Byte Order: AB | Default Function Code: FC03
- Summary: Reference Modbus RTU register map for Danfoss VLT FC 302 and HVAC FC 102 drives covering FC Profile Control Word (2810), Bus Reference (2811), Status Word (2910), Motor Frequency, Current, and Power.

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Control Word (FC Profile) | FC03 | 42810 | 2809 (0x0AF9) | UInt16 (1) | bitmask | `01 03 0A F9 00 01 57 E3` | 0x047C=Start, 0x043C=Stop (Modicon 42810) |
| Bus Reference | FC03 | 42811 | 2810 (0x0AFA) | Int16 (1) | 0..16384 | `01 03 0A FA 00 01 A7 E3` | 16384 (0x4000) = 100% ref (Modicon 42811) |
| Status Word | FC03 | 42910 | 2909 (0x0B5D) | UInt16 (1) | bitmask | `01 03 0B 5D 00 01 17 FC` | Bit3: Trip, Bit11: Running (Modicon 42910) |
| Main Actual Value (MAV) | FC03 | 42911 | 2910 (0x0B5E) | Int16 (1) | 0..16384 | `01 03 0B 5E 00 01 E7 FC` | Actual speed scaled to 16384 (Modicon 42911) |
| Motor Frequency (16-13) | FC03 | 56130 | 16129 (0x3F01) | UInt16 (1) | 0.1 Hz | `01 03 3F 01 00 01 D9 DE` | Raw ÷ 10 = Hz |
| Motor Current (16-14) | FC03 | 56140 | 16139 (0x3F0B) | UInt32 (2) | 0.01 A | `01 03 3F 0B 00 02 B9 DD` | 32-bit Amps × 100 |
| Power [kW] (16-10) | FC03 | 56100 | 16099 (0x3EE3) | Int32 (2) | 0.01 kW | `01 03 3E E3 00 02 38 15` | 32-bit motor shaft power |
| DC Link Voltage (16-30) | FC03 | 56300 | 16299 (0x3FAB) | UInt16 (1) | 1 V | `01 03 3F AB 00 01 F9 FE` | DC bus voltage |

Key Commissioning Gotchas:
- Danfoss parameter-to-Modbus formula: Parameter group X-YY maps to register `(X * 100 + YY) * 10 - 1` (0-based), e.g., Parameter 16-13 (Frequency) = 16129 (0-based) / 416130 (1-based).
- Control Word is at 0-based address 2809 (Modicon 42810 / Coil 0–15) and Bus Reference at 2810 (Modicon 42811, where 0x4000 = 100%).
- Make sure Terminal 27 (Coast Inverse) is jumpered to +24V (Terminal 12) or set Parameter 5-12 = No Operation, otherwise the drive ignores Modbus Start.

FAQ:
- Q: Why does Danfoss FC 302 ignore 0x047C start commands?
  A: Check Digital Input Terminal 27 (Coast Inverse) and Parameter 8-50 (Coasting Select). If Terminal 27 is open and 8-50 includes Digital Input, the drive stays coasted.
- Q: How do I calculate any Danfoss VLT parameter's Modbus register?
  A: Multiply the parameter number (without the dash) by 10 to get the 1-based address, then subtract 1 for the 0-based RTU wire address.

## Delta VFD-M / VFD-EL / MS300 AC Drive
- URL: https://modbusbench.odbus-ench.workers.dev/maps/delta-vfd-m/
- Vendor: Delta Electronics | Category: VFD / Drive
- Typical Serial Defaults: 9600 bps, 8-N-2 (or 7-N-2 ASCII), RS-485 RJ11/RJ45
- Default Byte Order: AB | Default Function Code: FC03
- Summary: Reference Modbus RTU register map for Delta VFD-M, VFD-EL, and MS300 inverters covering 0x2000 Command Word, 0x2001 Frequency Setpoint, 0x2101 Status, Output Frequency, Current, and DC Bus Voltage.

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Command Word | FC03 | 48193 | 8192 (0x2000) | UInt16 (1) | bitmask | `01 03 20 00 00 01 8F CA` | 0x0001=Stop, 0x0012=Fwd Run, 0x0022=Rev Run |
| Frequency Command | FC03 | 48194 | 8193 (0x2001) | UInt16 (1) | 0.01 Hz | `01 03 20 01 00 01 DE 0A` | 5000 = 50.00 Hz |
| Error Code | FC03 | 48449 | 8448 (0x2100) | UInt16 (1) | code | `01 03 21 00 00 01 8E 36` | Active fault code (0 = No Fault) |
| Drive Status | FC03 | 48450 | 8449 (0x2101) | UInt16 (1) | bitmask | `01 03 21 01 00 01 DF F6` | Bits 0–1: Run status, Bits 3–4: Direction |
| Frequency Command Monitor (F) | FC03 | 48451 | 8450 (0x2102) | UInt16 (1) | 0.01 Hz | `01 03 21 02 00 01 2F F6` | Target frequency × 100 |
| Output Frequency (H) | FC03 | 48452 | 8451 (0x2103) | UInt16 (1) | 0.01 Hz | `01 03 21 03 00 01 7E 36` | Actual frequency × 100 |
| Output Current (A) | FC03 | 48453 | 8452 (0x2104) | UInt16 (1) | 0.1 A | `01 03 21 04 00 01 CF F7` | Actual motor current × 10 |
| DC Bus Voltage (u) | FC03 | 48454 | 8453 (0x2105) | UInt16 (1) | 0.1 V | `01 03 21 05 00 01 9E 37` | DC link voltage × 10 |

Key Commissioning Gotchas:
- Delta VFD-M ships with Modbus ASCII by default on older firmware! Set Pr.92 (or 09-04 on MS300) to RTU mode (e.g., 8-N-2 or 8-E-1) before polling with an RTU master.
- Command registers live at hex 0x2000 (dec 8192) and monitor status registers start at hex 0x2100 (dec 8448).
- Write 0x0012 (Fwd Run) or 0x0022 (Rev Run) and 0x0001 (Stop) to 0x2000 — different from simple 1/0 bits.

FAQ:
- Q: Why do I get no response from a brand-new Delta VFD-M?
  A: Delta VFD-M defaults to Modbus ASCII (7-N-2) in Pr.92. Change Pr.92 to 3 (8-N-2 RTU) or 4 (8-E-1 RTU) to communicate via Modbus RTU.
- Q: What registers monitor live frequency and current on Delta VFD?
  A: Poll 4 contiguous registers starting at 0x2102 (decimal 8450) with FC03 to read F, H, A, and DC Bus in a single frame.

## Mitsubishi Electric FR-D700 / FR-E700 Inverter
- URL: https://modbusbench.odbus-ench.workers.dev/maps/mitsubishi-fr-d700/
- Vendor: Mitsubishi Electric | Category: VFD / Drive
- Typical Serial Defaults: 19200 bps, 8-E-1, PU RJ45 RS-485 Port
- Default Byte Order: AB | Default Function Code: FC03
- Summary: Reference Modbus RTU register map for Mitsubishi FR-D700 / FR-E700 / FR-A800 VFDs including Inverter Control (40009), Running Frequency Setpoint (40014), Status (40009), Output Frequency (40201), and Current (40202).

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Inverter Status / Control (40009) | FC03 | 40009 | 8 (0x0008) | UInt16 (1) | bitmask | `01 03 00 08 00 01 05 C8` | Write: Bit1=Fwd, Bit2=Rev; Read: Bit0=Run, Bit7=Alarm |
| Running Frequency Setpoint (RAM) (40014) | FC03 | 40014 | 13 (0x000D) | UInt16 (1) | 0.01 Hz | `01 03 00 0D 00 01 15 C9` | 5000 = 50.00 Hz (RAM, safe for frequent writes) |
| Running Frequency Setpoint (EEPROM) (40015) | FC03 | 40015 | 14 (0x000E) | UInt16 (1) | 0.01 Hz | `01 03 00 0E 00 01 E5 C9` | Avoid cyclic writes to EEPROM |
| Output Frequency (40201) | FC03 | 40201 | 200 (0x00C8) | UInt16 (1) | 0.01 Hz | `01 03 00 C8 00 01 05 F4` | Actual output frequency × 100 |
| Output Current (40202) | FC03 | 40202 | 201 (0x00C9) | UInt16 (1) | 0.01 A | `01 03 00 C9 00 01 54 34` | Actual output current × 100 |
| Output Voltage (40203) | FC03 | 40203 | 202 (0x00CA) | UInt16 (1) | 0.1 V | `01 03 00 CA 00 01 A4 34` | Actual output voltage × 10 |
| Latest Fault Code (40501) | FC03 | 40501 | 500 (0x01F4) | UInt16 (1) | code | `01 03 01 F4 00 01 C4 04` | Most recent alarm code |

Key Commissioning Gotchas:
- Mitsubishi FR-D700 defaults to its proprietary Mitsubishi Protocol on the PU port. You MUST set Pr.549 = 1 (Modbus RTU) and cycle power to enable Modbus.
- Set Pr.79 = 2 (External/Network) and Pr.340 = 1 or 10 for Network Operation Mode so Modbus Run commands are accepted.
- FR-D700 RJ45 pinout is 4-wire RS-485 (SDA/SDB/RDA/RDB); jumper SDA-RDA and SDB-RDB together for standard 2-wire USB-RS485 adapters.

FAQ:
- Q: How do I wire a 2-wire USB-RS485 adapter to Mitsubishi FR-D700 RJ45?
  A: On the FR-D700 PU connector, tie RDA+SDA together as RS-485 D+ and RDB+SDB together as RS-485 D-, plus SG to GND.
- Q: Should I write frequency to 40014 or 40015?
  A: Always use 40014 (0-based address 13, RAM) for dynamic speed control so you don't wear out the drive's EEPROM.

## Schneider Electric Altivar ATV320 / ATV340
- URL: https://modbusbench.odbus-ench.workers.dev/maps/schneider-altivar-atv320/
- Vendor: Schneider Electric | Category: VFD / Drive
- Typical Serial Defaults: 19200 bps, 8-E-1, RJ45 Modbus Port
- Default Byte Order: AB | Default Function Code: FC03
- Summary: Reference Modbus RTU register map for Schneider Altivar Machine ATV320 / ATV340 drives using CiA 402 state machine (CMD 8501, LFR 8502, ETA 3201, RFR 3202, LCR 3204, ULN 3207).

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| CMD Control Word | FC03 | 48502 | 8501 (0x2135) | UInt16 (1) | bitmask | `01 03 21 35 00 01 9E 38` | CiA 402: 0x0006 → 0x0007 → 0x000F Run |
| LFR Frequency Reference | FC03 | 48503 | 8502 (0x2136) | Int16 (1) | 0.1 Hz | `01 03 21 36 00 01 6E 38` | 500 = 50.0 Hz (signed for direction) |
| ETA Status Word | FC03 | 43202 | 3201 (0x0C81) | UInt16 (1) | bitmask | `01 03 0C 81 00 01 D7 72` | CiA 402 drive state bits |
| RFR Output Frequency | FC03 | 43203 | 3202 (0x0C82) | Int16 (1) | 0.1 Hz | `01 03 0C 82 00 01 27 72` | Actual motor frequency × 10 |
| LCR Motor Current | FC03 | 43205 | 3204 (0x0C84) | UInt16 (1) | 0.1 A | `01 03 0C 84 00 01 C7 73` | Actual motor current × 10 |
| ULN Mains Voltage | FC03 | 43208 | 3207 (0x0C87) | UInt16 (1) | 1 V | `01 03 0C 87 00 01 37 73` | Estimated mains/bus voltage |
| LFT Last Fault Code | FC03 | 47122 | 7121 (0x1BD1) | UInt16 (1) | code | `01 03 1B D1 00 01 D2 D7` | Active/last detected fault |

Key Commissioning Gotchas:
- Schneider Altivar drives strictly follow the CiA 402 state machine on CMD (8501): write 0x0006 (Shutdown) → 0x0007 (Switch On) → 0x000F (Enable Operation / Run).
- Frequency reference LFR (8502) is in 0.1 Hz units (500 = 50.0 Hz), NOT 0.01 Hz.
- Schneider RJ45 Modbus pinout puts D1 (B/+) on Pin 4 and D0 (A/-) on Pin 5, with Common on Pin 8.

FAQ:
- Q: Why is my Altivar ATV320 stuck in 'nst' or 'rdy' when writing 0x000F to 8501?
  A: CiA 402 requires transitioning through 0x0006 (Shutdown) first to clear 'Switch On Disabled', then 0x0007, then 0x000F.
- Q: Which pins on the ATV320 RJ45 jack are RS-485 D+ and D-?
  A: Pin 4 is D1 (D+), Pin 5 is D0 (D-), and Pin 8 is 0V Common. Avoid connecting Pin 7 (+10V/VP supply) to your USB adapter.

## Schneider Electric PowerLogic PM5100 / PM5300
- URL: https://modbusbench.odbus-ench.workers.dev/maps/schneider-pm5100/
- Vendor: Schneider Electric | Category: Power Meter
- Typical Serial Defaults: 19200 bps, 8-E-1, RS-485 RTU (Default Slave ID: 1)
- Default Byte Order: ABCD | Default Function Code: FC03
- Summary: Reference Modbus RTU register map for Schneider PowerLogic PM5100, PM5110, PM5300, and PM5500 three-phase power meters covering phase currents, L-L/L-N voltages, active/reactive power, power factor, frequency, and kWh.

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Current Phase A (I1) | FC03 | 43000 | 2999 (0x0BB7) | Float32 (2) | A | `01 03 0B B7 00 02 76 09` | Manual reg 3000 |
| Current Phase B (I2) | FC03 | 43002 | 3001 (0x0BB9) | Float32 (2) | A | `01 03 0B B9 00 02 17 CA` | Manual reg 3002 |
| Current Phase C (I3) | FC03 | 43004 | 3003 (0x0BBB) | Float32 (2) | A | `01 03 0B BB 00 02 B6 0A` | Manual reg 3004 |
| Voltage L1-L2 | FC03 | 43020 | 3019 (0x0BCB) | Float32 (2) | V | `01 03 0B CB 00 02 B7 D1` | Line-to-line voltage (manual reg 3020) |
| Voltage L1-N | FC03 | 43028 | 3027 (0x0BD3) | Float32 (2) | V | `01 03 0B D3 00 02 37 D6` | Line-to-neutral voltage (manual reg 3028) |
| Total Active Power | FC03 | 43060 | 3059 (0x0BF3) | Float32 (2) | kW | `01 03 0B F3 00 02 36 1C` | 3-phase total kW (manual reg 3060) |
| Total Power Factor | FC03 | 43084 | 3083 (0x0C0B) | Float32 (2) | PF | `01 03 0C 0B 00 02 B6 99` | 4-quadrant encoded PF (manual reg 3084) |
| Frequency | FC03 | 43110 | 3109 (0x0C25) | Float32 (2) | Hz | `01 03 0C 25 00 02 D6 90` | System frequency 50/60 Hz (manual reg 3110) |

Key Commissioning Gotchas:
- Schneider PM5000 series uses 1-based register numbers in its official Excel map (e.g., Current A = 3000 → send 0-based wire address 2999 in RTU frames!).
- All live metering registers in the 3000–3110 block are IEEE-754 Float32 Big-Endian (ABCD) and must be read in even register counts (Qty = 2, 4, 6...).
- Reading unused gaps between registers on PM5100 returns NaN (`0xFFC00000`) rather than an exception — do not assume NaN means a communication error.

FAQ:
- Q: Why do my Schneider PM5100 floats decode as garbage on address 3000?
  A: Off-by-one addressing! Schneider's manual lists 1-based register 3000, so the 0-based start address in the Modbus RTU packet is 2999 (0x0BB7).
- Q: Why does Schneider PM5100 Power Factor show values like -1.85?
  A: PM5000 encodes 4-quadrant capacitive/inductive power factor into a -2..+2 range. Values >1 or <-1 require folding back around ±1 to get traditional 0..1 PF.

## Eastron SDM630-Modbus V2 3-Phase Energy Meter
- URL: https://modbusbench.odbus-ench.workers.dev/maps/eastron-sdm630/
- Vendor: Eastron | Category: Power Meter
- Typical Serial Defaults: 9600 bps, 8-N-1, RS-485 RTU (Default Slave ID: 1)
- Default Byte Order: ABCD | Default Function Code: FC04
- Summary: Reference Modbus RTU input register map for Eastron SDM630-Modbus V2 / V3 three-phase DIN-rail energy meters covering per-phase voltage, current, total active power, frequency, and import/export kWh.

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Phase 1 Line-to-Neutral Voltage | FC04 | 30001 | 0 (0x0000) | Float32 (2) | V | `01 04 00 00 00 02 71 CB` | L1-N RMS voltage (30001) |
| Phase 2 Line-to-Neutral Voltage | FC04 | 30003 | 2 (0x0002) | Float32 (2) | V | `01 04 00 02 00 02 D0 0B` | L2-N RMS voltage (30003) |
| Phase 3 Line-to-Neutral Voltage | FC04 | 30005 | 4 (0x0004) | Float32 (2) | V | `01 04 00 04 00 02 30 0A` | L3-N RMS voltage (30005) |
| Phase 1 Current | FC04 | 30007 | 6 (0x0006) | Float32 (2) | A | `01 04 00 06 00 02 91 CA` | L1 RMS current (30007) |
| Total System Active Power | FC04 | 30053 | 52 (0x0034) | Float32 (2) | W | `01 04 00 34 00 02 30 05` | 3-phase sum active power (30053) |
| Total System Power Factor | FC04 | 30063 | 62 (0x003E) | Float32 (2) | PF | `01 04 00 3E 00 02 10 07` | 3-phase PF (30063) |
| Line Frequency | FC04 | 30071 | 70 (0x0046) | Float32 (2) | Hz | `01 04 00 46 00 02 90 1E` | Grid frequency (30071) |
| Total Active Energy | FC04 | 30343 | 342 (0x0156) | Float32 (2) | kWh | `01 04 01 56 00 02 90 27` | Cumulative total kWh (30343) |

Key Commissioning Gotchas:
- Eastron SDM630 exposes all live measurements ONLY on Function Code 04 (Read Input Registers, 3xxxx) — polling with FC03 returns Exception 0x02 or config registers!
- Every SDM630 measurement is a 32-bit IEEE-754 Float in ABCD (Big-Endian) byte order, spaced 2 registers apart starting at 0x0000.
- Maximum registers per single read request on SDM630 is typically 80 registers (40 floats); split large polls into 2–3 frames.

FAQ:
- Q: Why does my Eastron SDM630 fail when reading with Function Code 03?
  A: SDM630 uses FC04 (Read Input Registers) for all real-time electrical readings and FC03/FC16 only for meter setup parameters (baud rate, slave ID, system type).
- Q: What is the byte order of Eastron SDM630 Float32 registers?
  A: Standard IEEE-754 Big-Endian (ABCD): high word first, high byte first.

## Eastron SDM120-Modbus 1-Phase Energy Meter
- URL: https://modbusbench.odbus-ench.workers.dev/maps/eastron-sdm120/
- Vendor: Eastron | Category: Power Meter
- Typical Serial Defaults: 2400 bps (default!) or 9600 bps, 8-N-1, RS-485 RTU
- Default Byte Order: ABCD | Default Function Code: FC04
- Summary: Reference Modbus RTU input register map for Eastron SDM120-Modbus single-phase DIN-rail smart meters widely used in EV chargers, solar inverters, and Home Assistant energy monitoring.

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Line Voltage | FC04 | 30001 | 0 (0x0000) | Float32 (2) | V | `01 04 00 00 00 02 71 CB` | RMS AC voltage (30001) |
| Current | FC04 | 30007 | 6 (0x0006) | Float32 (2) | A | `01 04 00 06 00 02 91 CA` | RMS AC current (30007) |
| Active Power | FC04 | 30013 | 12 (0x000C) | Float32 (2) | W | `01 04 00 0C 00 02 B1 C8` | Real power (30013) |
| Apparent Power | FC04 | 30019 | 18 (0x0012) | Float32 (2) | VA | `01 04 00 12 00 02 D1 CE` | Apparent power (30019) |
| Reactive Power | FC04 | 30025 | 24 (0x0018) | Float32 (2) | VAr | `01 04 00 18 00 02 F1 CC` | Reactive power (30025) |
| Power Factor | FC04 | 30031 | 30 (0x001E) | Float32 (2) | PF | `01 04 00 1E 00 02 11 CD` | Power factor (30031) |
| Frequency | FC04 | 30071 | 70 (0x0046) | Float32 (2) | Hz | `01 04 00 46 00 02 90 1E` | Grid frequency (30071) |
| Total Active Energy | FC04 | 30343 | 342 (0x0156) | Float32 (2) | kWh | `01 04 01 56 00 02 90 27` | Total cumulative kWh (30343) |

Key Commissioning Gotchas:
- Watch out for the factory baud rate: many Eastron SDM120 units ship at 2400 bps (8-N-1), NOT 9600 bps! If 9600 times out, immediately test 2400 bps.
- Like SDM630, live measurements use FC04 (Read Input Registers) with IEEE-754 Float32 ABCD encoding.
- To enter setup mode on the physical meter (to change baud rate or slave ID), hold the front button for 3 seconds until '-SET-' appears.

FAQ:
- Q: Why is my new Eastron SDM120 not answering at 9600 baud?
  A: Factory default on Eastron SDM120M/SDM120CT is 2400 bps, 8-N-1, Slave ID 1. Try 2400 baud first before checking RS-485 A/B polarity.
- Q: Can I read all SDM120 registers in one FC04 request?
  A: Voltage through Frequency spans 0x0000–0x0047 (72 registers), but polling smaller blocks (e.g., 0x0000 qty 32, then 0x0046 qty 2) avoids timeout on 2400 bps links.

## Schneider Electric Acti9 iEM3155 / iEM3255 Meter
- URL: https://modbusbench.odbus-ench.workers.dev/maps/schneider-iem3155/
- Vendor: Schneider Electric | Category: Power Meter
- Typical Serial Defaults: 19200 bps, 8-E-1, RS-485 RTU (Default Slave ID: 1)
- Default Byte Order: ABCD | Default Function Code: FC03
- Summary: Reference Modbus RTU register map for Schneider Acti9 iEM3155 and iEM3255 DIN-rail 3-phase energy meters sharing the PM5000 Float32 register convention (currents, voltages, total kW, and 64-bit Wh energy).

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Current Phase 1 (I1) | FC03 | 43000 | 2999 (0x0BB7) | Float32 (2) | A | `01 03 0B B7 00 02 76 09` | Manual reg 3000 |
| Current Phase 2 (I2) | FC03 | 43002 | 3001 (0x0BB9) | Float32 (2) | A | `01 03 0B B9 00 02 17 CA` | Manual reg 3002 |
| Current Phase 3 (I3) | FC03 | 43004 | 3003 (0x0BBB) | Float32 (2) | A | `01 03 0B BB 00 02 B6 0A` | Manual reg 3004 |
| Voltage L1-N | FC03 | 43028 | 3027 (0x0BD3) | Float32 (2) | V | `01 03 0B D3 00 02 37 D6` | Manual reg 3028 |
| Total Active Power | FC03 | 43060 | 3059 (0x0BF3) | Float32 (2) | kW | `01 03 0B F3 00 02 36 1C` | Manual reg 3060 |
| Frequency | FC03 | 43110 | 3109 (0x0C25) | Float32 (2) | Hz | `01 03 0C 25 00 02 D6 90` | Manual reg 3110 |
| Total Active Energy Import | FC03 | 43204 | 3203 (0x0C83) | Int64 (4) | Wh | `01 03 0C 83 00 04 B6 B1` | 4-register 64-bit integer (manual reg 3204) |

Key Commissioning Gotchas:
- Just like PM5100, Schneider iEM3000 manuals list 1-based registers — subtract 1 for the 0-based RTU address (e.g., manual 3000 → wire address 2999).
- Total Active Energy Import (manual reg 3204 / wire 3203) is an Int64 (4 registers, in Wh), NOT a 2-register Float32.
- Default parity is Even (19200-8-E-1); check the meter LCD menu under Comm to confirm parity and address.

FAQ:
- Q: Why does iEM3155 energy register 3204 look wrong as a Float32?
  A: Register 3204 (0-based 3203) is a 64-bit signed integer (4 consecutive registers) in Watt-hours (Wh), not an IEEE-754 float.
- Q: Does iEM3155 use the same register map as PM5100?
  A: Yes, core electrical measurements (2999–3109 0-based) align closely with Schneider's PowerLogic PM5000 architecture.

## Acrel ADL400 / ADL200 3-Phase DIN-Rail Meter
- URL: https://modbusbench.odbus-ench.workers.dev/maps/acrel-adl400/
- Vendor: Acrel | Category: Power Meter
- Typical Serial Defaults: 9600 bps, 8-N-1, RS-485 RTU (Default Slave ID: 1)
- Default Byte Order: ABCD | Default Function Code: FC03
- Summary: Reference Modbus RTU register map for Acrel ADL400 (3-phase) and ADL200 (1-phase) smart energy meters commonly paired with solar hybrid inverters, covering integer-scaled voltages, currents, power, and kWh.

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Total Active Energy | FC03 | 40001 | 0 (0x0000) | UInt32 (2) | 0.01 kWh | `01 03 00 00 00 02 C4 0B` | Divide by 100 for kWh |
| Forward Active Energy | FC03 | 40011 | 10 (0x000A) | UInt32 (2) | 0.01 kWh | `01 03 00 0A 00 02 E4 09` | Import energy ÷ 100 |
| Phase A Voltage (Ua) | FC03 | 40098 | 97 (0x0061) | UInt16 (1) | 0.1 V | `01 03 00 61 00 01 D5 D4` | Divide by 10 for Volts |
| Phase B Voltage (Ub) | FC03 | 40099 | 98 (0x0062) | UInt16 (1) | 0.1 V | `01 03 00 62 00 01 25 D4` | Divide by 10 for Volts |
| Phase C Voltage (Uc) | FC03 | 40100 | 99 (0x0063) | UInt16 (1) | 0.1 V | `01 03 00 63 00 01 74 14` | Divide by 10 for Volts |
| Phase A Current (Ia) | FC03 | 40101 | 100 (0x0064) | UInt16 (1) | 0.01 A | `01 03 00 64 00 01 C5 D5` | Divide by 100 for Amps |
| Total Active Power (P) | FC03 | 40107 | 106 (0x006A) | Int16 (1) | 0.001 kW | `01 03 00 6A 00 01 A4 16` | Signed integer × 1 W |
| Grid Frequency | FC03 | 40120 | 119 (0x0077) | UInt16 (1) | 0.01 Hz | `01 03 00 77 00 01 34 10` | 5000 = 50.00 Hz |

Key Commissioning Gotchas:
- Unlike Eastron or Schneider, Acrel ADL400 stores voltages, currents, and power as scaled 16-bit/32-bit integers (0.1 V, 0.01 A, 0.001 kW), NOT Float32!
- Total Active Energy at 0x0000 is a 32-bit unsigned integer (UInt32, 0.01 kWh per count).
- Acrel ADL400 uses Function Code 03 (Read Holding Registers) for all electrical measurements.

FAQ:
- Q: Why are my Acrel ADL400 values huge when decoded as Float32?
  A: Acrel ADL400 uses scaled integers (UInt16 / Int16 / UInt32), not IEEE-754 floats. For example, 2305 in 0x0061 means 230.5 V.
- Q: Can I use FC04 on Acrel ADL400?
  A: Use FC03 (Read Holding Registers); most Acrel ADL400 firmware versions map all live registers under FC03.

## Omron E5CC / E5EC PID Temperature Controller
- URL: https://modbusbench.odbus-ench.workers.dev/maps/omron-e5cc/
- Vendor: Omron | Category: Controller / IO
- Typical Serial Defaults: 9600 bps, 8-E-2 (default!) or 8-N-1, RS-485 RTU
- Default Byte Order: AB | Default Function Code: FC03
- Summary: Reference Modbus RTU register map for Omron E5CC, E5EC, and E5DC PID temperature controllers covering Process Value (PV), Set Point (SP), Manipulated Variable (MV), Status, and Run/Stop control.

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Process Value (PV) — 16-bit | FC03 | 48193 | 8192 (0x2000) | Int16 (1) | 0.1 °C | `01 03 20 00 00 01 8F CA` | Live measured temperature |
| Status (Low Word) | FC03 | 48194 | 8193 (0x2001) | UInt16 (1) | bitmask | `01 03 20 01 00 01 DE 0A` | Run/Stop, Alarms, Sensor Error |
| Internal Set Point (SP) | FC03 | 48195 | 8194 (0x2002) | Int16 (1) | 0.1 °C | `01 03 20 02 00 01 2E 0A` | Active target temperature |
| MV Monitor (Heating) | FC03 | 48197 | 8196 (0x2004) | Int16 (1) | 0.1 % | `01 03 20 04 00 01 CE 0B` | PID output 0.0–100.0% |
| Set Point Write (SP) | FC03 | 48452 | 8451 (0x2103) | Int16 (1) | 0.1 °C | `01 03 21 03 00 01 7E 36` | Write target SP via FC06 |
| Process Value (PV) — 32-bit | FC03 | 40001 | 0 (0x0000) | Int32 (2) | 0.1 °C | `01 03 00 00 00 02 C4 0B` | Alternate 32-bit map |

Key Commissioning Gotchas:
- Omron E5CC defaults to CompoWay/F protocol! Change the Communications Setting Level parameter `PSEL` from `CWF` to `Mod` (Modbus) and power-cycle the controller.
- Omron provides TWO parallel Modbus maps: 4-byte 32-bit mode (0x0000 block) and 2-byte 16-bit mode (0x2000 block). Most PLCs prefer the 16-bit 0x2000 block!
- Decimal point scaling depends on sensor type (e.g., 0.1 °C for Pt100 means raw value 254 = 25.4 °C).

FAQ:
- Q: Why doesn't my Omron E5CC respond to Modbus RTU out of the box?
  A: Factory default protocol on E5CC is Omron CompoWay/F (`PSEL = CWF`). Enter the Communications level, set `PSEL = Mod`, set `BPS`, `PRTY`, `SBIT`, and cycle power.
- Q: Should I poll 0x0000 or 0x2000 on Omron E5CC?
  A: Use the 0x2000 block for clean 16-bit Int16 registers (1 register per parameter) unless you specifically need 32-bit integer resolution.

## Autonics TK4S / TK4N PID Temperature Controller
- URL: https://modbusbench.odbus-ench.workers.dev/maps/autonics-tk4s/
- Vendor: Autonics | Category: Controller / IO
- Typical Serial Defaults: 9600 bps, 8-N-2 (default) or 8-N-1, RS-485 RTU
- Default Byte Order: AB | Default Function Code: FC04
- Summary: Reference Modbus RTU register map for Autonics TK4S / TK4M / TK4N temperature controllers including Present Value (PV), Decimal Point Position, Set Value (SV), Heating MV, and Run/Stop.

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Present Value (PV) | FC04 | 31001 | 1000 (0x03E8) | Int16 (1) | scaled | `01 04 03 E8 00 01 B1 BA` | Live sensor reading (31001) |
| Decimal Point Position | FC04 | 31002 | 1001 (0x03E9) | UInt16 (1) | 0–3 | `01 04 03 E9 00 01 E0 7A` | 0=1, 1=0.1, 2=0.01, 3=0.001 (31002) |
| Set Value Monitor (SV) | FC04 | 31004 | 1003 (0x03EB) | Int16 (1) | scaled | `01 04 03 EB 00 01 41 BA` | Active SV (31004) |
| Heating MV Output | FC04 | 31005 | 1004 (0x03EC) | UInt16 (1) | 0.1 % | `01 04 03 EC 00 01 F0 7B` | 0..1000 = 0.0–100.0% (31005) |
| Set Value Write (SV) | FC03 | 40001 | 0 (0x0000) | Int16 (1) | scaled | `01 03 00 00 00 01 84 0A` | Write target SV via FC06 (40001) |
| Run / Stop Control | FC03 | 40051 | 50 (0x0032) | UInt16 (1) | enum | `01 03 00 32 00 01 25 C5` | 0=RUN, 1=STOP (40051) |

Key Commissioning Gotchas:
- Autonics TK4S reads live Present Value (PV) via FC04 (Input Register 0x03E8 / 31001) and writes Set Value (SV) via FC06 (Holding Register 0x0000 / 40001).
- Read Input Register 0x03E9 (Decimal Point Position: 0, 1, 2, 3) to scale PV accurately without hardcoding.
- Default stop bits on Autonics TK series is often 2 stop bits (9600-8-N-2); verify `StP` in Parameter Group 5.

FAQ:
- Q: Why do I read 0 when polling Holding Register 0x03E8 on Autonics TK4S?
  A: PV is an Input Register (FC04, 31001), not a Holding Register (FC03). Switch Function Code to 04.
- Q: What does PV = 31000 mean on Autonics TK4S?
  A: Values near 31000 or -31000 indicate open thermocouple / sensor break (OPEN) or over-range fault.

## XY-MD02 / SHT20 RS-485 Temp & Humidity Sensor
- URL: https://modbusbench.odbus-ench.workers.dev/maps/sht20-rs485-sensor/
- Vendor: Generic Industrial Sensor | Category: Controller / IO
- Typical Serial Defaults: 9600 bps, 8-N-1, RS-485 RTU (Default Slave ID: 1)
- Default Byte Order: AB | Default Function Code: FC04
- Summary: Reference Modbus RTU register map for ubiquitous XY-MD02 / SHT20 / SHT30 RS-485 industrial temperature and humidity transmitters used in cabinets, greenhouses, and PLC test benches.

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Temperature | FC04 | 30002 | 1 (0x0001) | Int16 (1) | 0.1 °C | `01 04 00 01 00 01 60 0A` | Signed Int16 ÷ 10 (e.g. 245 = 24.5 °C) |
| Relative Humidity | FC04 | 30003 | 2 (0x0002) | UInt16 (1) | 0.1 %RH | `01 04 00 02 00 01 90 0A` | Unsigned UInt16 ÷ 10 (e.g. 582 = 58.2%) |
| Device Slave Address | FC03 | 40258 | 257 (0x0101) | UInt16 (1) | 1–247 | `01 03 01 01 00 01 D4 36` | RW config (default 1) |
| Baud Rate Code | FC03 | 40259 | 258 (0x0102) | UInt16 (1) | enum | `01 03 01 02 00 01 24 36` | 9600 / 14400 / 19200 |
| Temperature Calibration Offset | FC03 | 40260 | 259 (0x0103) | Int16 (1) | 0.1 °C | `01 03 01 03 00 01 75 F6` | -100..+100 (-10.0 to +10.0 °C) |
| Humidity Calibration Offset | FC03 | 40261 | 260 (0x0104) | Int16 (1) | 0.1 %RH | `01 03 01 04 00 01 C4 37` | -100..+100 |

Key Commissioning Gotchas:
- XY-MD02 SHT20 transmitters expose Temperature and Humidity at Input Registers 0x0001 and 0x0002 (NOT 0x0000!) using Function Code 04.
- Temperature is a signed 16-bit integer (Int16, two's complement for negative °C) scaled by 0.1 °C (e.g., 245 = 24.5 °C).
- Changing Slave ID (0x0101) or Baud Rate (0x0102) uses FC06 (Write Single Register) and requires a power cycle.

FAQ:
- Q: What exact HEX frame reads both Temperature and Humidity from XY-MD02?
  A: Send `01 04 00 01 00 02 20 0B` (Slave 1, FC04, Start 0x0001, Qty 2). Response bytes 3–4 are Temp ×10 and bytes 5–6 are Humidity ×10.
- Q: Why do negative temperatures show 65500 instead of -3.6 °C?
  A: Interpret the 16-bit register as signed Int16 (two's complement): if value > 32767, subtract 65536 before dividing by 10.

## Waveshare 8-Ch RS-485 Modbus RTU Relay Module
- URL: https://modbusbench.odbus-ench.workers.dev/maps/waveshare-8ch-modbus-relay/
- Vendor: Waveshare | Category: Controller / IO
- Typical Serial Defaults: 9600 bps, 8-N-1, RS-485 RTU (Default Slave ID: 1)
- Default Byte Order: AB | Default Function Code: FC01
- Summary: Reference Modbus RTU coil and register map for Waveshare 8-Channel Industrial RS-485 Modbus RTU Relay Modules covering individual relay control (FC05), all-relays mask (FC0F), and firmware/address config.

| Parameter | FC | 1-Based | 0-Based (Dec / Hex) | Type (Qty) | Unit | Exact RTU Frame (Slave 1) | Notes |
|---|---|---|---|---|---|---|---|
| Relay Channels 1–8 Status | FC01 | 00001 | 0 (0x0000) | Coils (8) (8) | ON/OFF | `01 01 00 00 00 08 3D CC` | FC01 read all 8 relays; FC05 write 0xFF00/0x0000 |
| All Relays Broadcast Control | FC01 | 00256 | 255 (0x00FF) | Coil (All) (1) | 0xFF00/0x0000 | `01 01 00 FF 00 01 CD FA` | FC05 to 0x00FF switches all 8 relays together |
| Baud Rate & Parity Config | FC03 | 48193 | 8192 (0x2000) | UInt16 (1) | code | `01 03 20 00 00 01 8F CA` | High byte: parity, Low byte: baud code |
| Device Slave Address | FC03 | 56385 | 16384 (0x4000) | UInt16 (1) | 1–255 | `01 03 40 00 00 01 91 CA` | FC06 write new Slave ID |
| Firmware Version | FC03 | 72769 | 32768 (0x8000) | UInt16 (1) | ver | `01 03 80 00 00 01 AD CA` | Read via FC03 (e.g. 0x0064 = v1.00) |

Key Commissioning Gotchas:
- Individual relays are controlled via Function Code 05 (Write Single Coil): 0xFF00 turns ON, 0x0000 turns OFF, and 0x5500 toggles (Waveshare extension).
- To read all 8 relay states at once, send FC01 (Read Coils) Start 0x0000 Quantity 8 (`01 01 00 00 00 08 3D CC`).
- Device address configuration lives at Holding Register 0x4000 (16384), and software version at 0x8000.

FAQ:
- Q: What exact HEX frame turns ON Relay 1 on a Waveshare 8-Ch module?
  A: Send `01 05 00 00 FF 00 8C 3A` (Slave 1, FC05, Coil 0x0000, Value 0xFF00). Send `01 05 00 00 00 00 CD CA` to turn it OFF.
- Q: How do I read all 8 relay states in one poll?
  A: Send `01 01 00 00 00 08 3D CC` (Slave 1, FC01, Start 0, Qty 8); the single returned data byte is a bitmask of Relays 1–8.


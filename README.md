# Industrial Modbus RTU Register Maps (24+ Flowmeters, VFDs, Power Meters & Controllers)

Open, machine-readable **Modbus RTU register map dataset** (JSON, CSV, Markdown) with **CRC-16/MODBUS (`0xA001`) verified HEX frames**, 0-based vs. 1-based (`4xxxx`/`3xxxx`) offsets, IEEE-754 Float32 byte-order notes, and field commissioning gotchas.

- **Live Free WebSerial Modbus RTU Workbench (Chrome / Edge, 100% Local)**: https://modbusbench.odbus-ench.workers.dev/
- **Interactive 24-Device Register Map Library**: https://modbusbench.odbus-ench.workers.dev/maps/
- **LLM / AI Coding Agent Index (`llms.txt`)**: https://modbusbench.odbus-ench.workers.dev/llms.txt
- **Full Markdown Knowledge Pack (`llms-full.txt`)**: https://modbusbench.odbus-ench.workers.dev/llms-full.txt
- **Live JSON Endpoint**: https://modbusbench.odbus-ench.workers.dev/maps/index.json

---

## Why This Dataset Exists

Commissioning RS-485 industrial instruments usually stalls on the same four bugs:
1. **Off-by-one addressing** (`40001` 1-based manual tables vs. `0`-based wire offsets);
2. **IEEE-754 Float32 byte-order swaps** (`ABCD` Big-Endian vs. `CDAB` Word-Swapped);
3. **Unexpected factory serial defaults** (e.g., Endress+Hauser default Slave ID `247`, Eastron SDM120 `2400 bps`, Delta VFD-M defaulting to Modbus ASCII, Omron E5CC defaulting to CompoWay/F);
4. **Hand-calculated CRC-16 typos** when testing raw HEX frames over USB-RS485.

Every single frame in this repository (177 registers across 24 devices) is checked automatically by [`scripts/verify_crc16.py`](scripts/verify_crc16.py).

---

## Included Industrial Devices (24 Models)

| Device Model | Category | Typical Serial Defaults | Byte Order | Primary Read Frame (Slave 1) |
|---|---|---|---|---|
| [Generic Electromagnetic Flowmeter (DN15–DN1000)](https://modbusbench.odbus-ench.workers.dev/maps/generic-electromagnetic-flowmeter/) | Flowmeter | `9600 bps, 8-N-1, RS-485 RTU (Default Slave ID: 1)` | `ABCD` | `01 03 07 D0 00 02 C4 86` |
| [Krohne OPTIFLUX / IFC 300 Magmeter](https://modbusbench.odbus-ench.workers.dev/maps/krohne-ifc-300/) | Flowmeter | `19200 bps, 8-E-1 (or 9600-8-N-1), RS-485 RTU` | `ABCD` | `01 04 00 00 00 02 71 CB` |
| [Endress+Hauser Promag W / P / H 400](https://modbusbench.odbus-ench.workers.dev/maps/endress-hauser-promag-400/) | Flowmeter | `19200 bps, 8-E-1, RS-485 RTU (Default Address: 247 or 1)` | `ABCD` | `01 03 07 D6 00 02 24 87` |
| [Emerson Rosemount 8732EM Magnetic Flowmeter](https://modbusbench.odbus-ench.workers.dev/maps/rosemount-8732/) | Flowmeter | `9600 bps, 8-N-1, RS-485 RTU (Default Slave ID: 1)` | `ABCD` | `01 03 00 F6 00 02 24 39` |
| [Yokogawa ADMAG AXF / AXG Magnetic Flowmeter](https://modbusbench.odbus-ench.workers.dev/maps/yokogawa-admag-axf/) | Flowmeter | `19200 bps, 8-E-1, RS-485 RTU` | `ABCD` | `01 04 00 00 00 02 71 CB` |
| [Siemens SITRANS F M MAG 6000 / MAG 5000](https://modbusbench.odbus-ench.workers.dev/maps/siemens-sitrans-mag-6000/) | Flowmeter | `19200 bps, 8-E-1, RS-485 RTU (USM II Add-on Module)` | `ABCD` | `01 03 0B BA 00 02 E7 CA` |
| [ABB ProcessMaster FEP630 / HygienicMaster FEH630](https://modbusbench.odbus-ench.workers.dev/maps/abb-processmaster-fep630/) | Flowmeter | `9600 or 19200 bps, 8-E-1, RS-485 RTU` | `ABCD` | `01 03 13 88 00 02 40 A5` |
| [Emerson Micro Motion 5700 / 2700 Coriolis Meter](https://modbusbench.odbus-ench.workers.dev/maps/emerson-micro-motion-5700/) | Flowmeter | `9600 bps, 8-O-1 or 8-N-1, RS-485 RTU` | `ABCD` | `01 03 00 F6 00 02 24 39` |
| [ABB ACS580 / ACS880 General Purpose VFD](https://modbusbench.odbus-ench.workers.dev/maps/abb-acs580/) | VFD / Drive | `9600 bps, 8-N-1, Embedded RS-485 EFB (Modbus RTU)` | `AB` | `01 03 00 00 00 01 84 0A` |
| [Siemens SINAMICS G120 (CU240E-2 / CU250S-2)](https://modbusbench.odbus-ench.workers.dev/maps/siemens-sinamics-g120/) | VFD / Drive | `19200 bps, 8-E-1, RS-485 RTU (USS / Modbus Port)` | `AB` | `01 03 00 63 00 01 74 14` |
| [Yaskawa GA500 / V1000 / A1000 AC Drive](https://modbusbench.odbus-ench.workers.dev/maps/yaskawa-ga500/) | VFD / Drive | `9600 bps, 8-N-1, RS-485 MEMOBUS/Modbus RTU` | `AB` | `01 03 00 01 00 01 D5 CA` |
| [Danfoss VLT AutomationDrive FC 302 / FC 102](https://modbusbench.odbus-ench.workers.dev/maps/danfoss-vlt-fc302/) | VFD / Drive | `9600 bps, 8-E-1, Built-in RS-485 FC Port` | `AB` | `01 03 0A F9 00 01 57 E3` |
| [Delta VFD-M / VFD-EL / MS300 AC Drive](https://modbusbench.odbus-ench.workers.dev/maps/delta-vfd-m/) | VFD / Drive | `9600 bps, 8-N-2 (or 7-N-2 ASCII), RS-485 RJ11/RJ45` | `AB` | `01 03 20 00 00 01 8F CA` |
| [Mitsubishi Electric FR-D700 / FR-E700 Inverter](https://modbusbench.odbus-ench.workers.dev/maps/mitsubishi-fr-d700/) | VFD / Drive | `19200 bps, 8-E-1, PU RJ45 RS-485 Port` | `AB` | `01 03 00 08 00 01 05 C8` |
| [Schneider Electric Altivar ATV320 / ATV340](https://modbusbench.odbus-ench.workers.dev/maps/schneider-altivar-atv320/) | VFD / Drive | `19200 bps, 8-E-1, RJ45 Modbus Port` | `AB` | `01 03 21 35 00 01 9E 38` |
| [Schneider Electric PowerLogic PM5100 / PM5300](https://modbusbench.odbus-ench.workers.dev/maps/schneider-pm5100/) | Power Meter | `19200 bps, 8-E-1, RS-485 RTU (Default Slave ID: 1)` | `ABCD` | `01 03 0B B7 00 02 76 09` |
| [Eastron SDM630-Modbus V2 3-Phase Energy Meter](https://modbusbench.odbus-ench.workers.dev/maps/eastron-sdm630/) | Power Meter | `9600 bps, 8-N-1, RS-485 RTU (Default Slave ID: 1)` | `ABCD` | `01 04 00 00 00 02 71 CB` |
| [Eastron SDM120-Modbus 1-Phase Energy Meter](https://modbusbench.odbus-ench.workers.dev/maps/eastron-sdm120/) | Power Meter | `2400 bps (default!) or 9600 bps, 8-N-1, RS-485 RTU` | `ABCD` | `01 04 00 00 00 02 71 CB` |
| [Schneider Electric Acti9 iEM3155 / iEM3255 Meter](https://modbusbench.odbus-ench.workers.dev/maps/schneider-iem3155/) | Power Meter | `19200 bps, 8-E-1, RS-485 RTU (Default Slave ID: 1)` | `ABCD` | `01 03 0B B7 00 02 76 09` |
| [Acrel ADL400 / ADL200 3-Phase DIN-Rail Meter](https://modbusbench.odbus-ench.workers.dev/maps/acrel-adl400/) | Power Meter | `9600 bps, 8-N-1, RS-485 RTU (Default Slave ID: 1)` | `ABCD` | `01 03 00 00 00 02 C4 0B` |
| [Omron E5CC / E5EC PID Temperature Controller](https://modbusbench.odbus-ench.workers.dev/maps/omron-e5cc/) | Controller / IO | `9600 bps, 8-E-2 (default!) or 8-N-1, RS-485 RTU` | `AB` | `01 03 20 00 00 01 8F CA` |
| [Autonics TK4S / TK4N PID Temperature Controller](https://modbusbench.odbus-ench.workers.dev/maps/autonics-tk4s/) | Controller / IO | `9600 bps, 8-N-2 (default) or 8-N-1, RS-485 RTU` | `AB` | `01 04 03 E8 00 01 B1 BA` |
| [XY-MD02 / SHT20 RS-485 Temp & Humidity Sensor](https://modbusbench.odbus-ench.workers.dev/maps/sht20-rs485-sensor/) | Controller / IO | `9600 bps, 8-N-1, RS-485 RTU (Default Slave ID: 1)` | `AB` | `01 04 00 01 00 01 60 0A` |
| [Waveshare 8-Ch RS-485 Modbus RTU Relay Module](https://modbusbench.odbus-ench.workers.dev/maps/waveshare-8ch-modbus-relay/) | Controller / IO | `9600 bps, 8-N-1, RS-485 RTU (Default Slave ID: 1)` | `AB` | `01 01 00 00 00 08 3D CC` |

---

## Files in This Repository

- [`data/register-maps.json`](data/register-maps.json) — Structured JSON dataset for Python/Node/Rust/Go tooling and AI coding agents
- [`data/register-maps.csv`](data/register-maps.csv) — Flat CSV table (177 register rows) ready for Excel, Ignition, Node-RED, or PLC tag import
- [`docs/ALL-24-DEVICES.md`](docs/ALL-24-DEVICES.md) — Complete Markdown reference with commissioning gotchas and troubleshooting FAQs
- [`scripts/verify_crc16.py`](scripts/verify_crc16.py) — Zero-dependency Python script verifying every RTU CRC-16 (`0xA001`) checksum

### Quick Verification (Python 3)

```bash
python scripts/verify_crc16.py
```

---

## Live Browser Tools (Zero Install, 100% Local)

Test these frames directly against a real USB-RS485 adapter or built-in DN100 electromagnetic flowmeter simulator at **[ModbusBench](https://modbusbench.odbus-ench.workers.dev/)**:
- WebSerial Modbus RTU Reader & Virtual DN100 Magmeter Simulator
- IEEE-754 Float32 4-Byte-Order Converter (`ABCD` / `CDAB` / `BADC` / `DCBA`)
- Raw RTU Frame Disassembler & CRC-16 Validator (with `0x01`–`0x06` exception decoding)
- 4–20 mA 5-Point Calibration Table & Magmeter Full-Pipe Velocity Checker (`1.0–3.0 m/s` optimal range)

---

## Engineering Verification Disclaimer

Register maps are compiled from standard vendor Modbus RTU protocol profiles for commissioning reference. Always verify exact firmware revision, 0-based vs. 1-based register offset, and float byte order against your instrument's official manual before writing coils or holding registers on live production equipment.

## Contributing

Found a firmware-specific offset or want to add an electromagnetic flowmeter, Coriolis meter, VFD, power meter, or PLC register map? Open an Issue or Pull Request!

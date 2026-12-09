#!/usr/bin/env python3
"""Verify every Modbus RTU request frame CRC-16 (poly 0xA001) in data/register-maps.json."""

from pathlib import Path
import json
import sys


def crc16_modbus(data: bytes) -> int:
    crc = 0xFFFF
    for b in data:
        crc ^= b
        for _ in range(8):
            if crc & 1:
                crc = (crc >> 1) ^ 0xA001
            else:
                crc >>= 1
    return crc


def main() -> int:
    path = Path(__file__).resolve().parent.parent / "data" / "register-maps.json"
    dataset = json.loads(path.read_text(encoding="utf-8"))
    checked = 0
    errors = 0

    for dev in dataset["devices"]:
        for reg in dev["registers"]:
            checked += 1
            raw = bytes.fromhex(reg["rtu_read_frame_slave1_hex"])
            if len(raw) != 8:
                print(f"FAIL length ({len(raw)}): {dev['slug']} -> {reg['parameter']}")
                errors += 1
                continue
            expected_crc = crc16_modbus(raw[:6])
            actual_crc = raw[6] | (raw[7] << 8)
            if expected_crc != actual_crc:
                print(
                    f"FAIL CRC: {dev['slug']} -> {reg['parameter']} "
                    f"(expected {expected_crc:04X}, got {actual_crc:04X})"
                )
                errors += 1

    print(f"Verified {checked} Modbus RTU frames across {len(dataset['devices'])} devices: {errors} errors.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

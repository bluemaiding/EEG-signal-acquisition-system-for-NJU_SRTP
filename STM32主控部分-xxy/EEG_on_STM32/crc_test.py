#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CRC-16/MODBUS parity helper.

Use this with the STM32 protocol unit frame to verify both sides produce the
same CRC for the same bytes.
"""
import sys

def crc16_modbus(data: bytes) -> int:
    crc = 0xFFFF
    for b in data:
        crc ^= b
        for _ in range(8):
            crc = (crc >> 1) ^ 0xA001 if crc & 1 else crc >> 1
    return crc & 0xFFFF

if __name__ == "__main__":
    raw = sys.argv[1].encode("latin1", errors="ignore") if len(sys.argv) > 1 else b"123456789"
    print(f"CRC-16/MODBUS({raw!r}) = 0x{crc16_modbus(raw):04X}")
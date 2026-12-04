#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EEG_on_STM32 Stage-A receiver (TEST DATA ONLY).

Frame:
    AA 55 | ver u8 | len u16 LE | seq u32 LE | ms u32 LE | samples u16 LE |
    channels u8 | fs_code u8 | status u16 LE | data | crc16 u16 LE | 0D 0A

len counts bytes from seq through end of data.
CRC-16/MODBUS over bytes from len through end of data (len included).

Usage:
    python eeg_rx.py --port COM6 --baud 115200
    python eeg_rx.py --port COM6 --seconds 600 --save

Requires: pyserial (pip install pyserial)
"""

import argparse
import struct
import sys
import time

try:
    import serial
except ImportError:
    print("pyserial missing. Install with: pip install pyserial")
    sys.exit(1)

MAGIC = b"\xAA\x55"
CRC_INIT = 0xFFFF
CRC_POLY = 0xA001


def crc16_modbus(data: bytes) -> int:
    crc = CRC_INIT
    for b in data:
        crc ^= b
        for _ in range(8):
            if crc & 1:
                crc = (crc >> 1) ^ CRC_POLY
            else:
                crc >>= 1
    return crc & 0xFFFF


class FrameParser:
    """Byte-stream parser. Handles frames split across reads and resyncs
    after bad bytes."""

    def __init__(self):
        self.buf = bytearray()
        self.bad_frames = 0
        self.last_seq = None
        self.lost_frames = 0
        self.good_frames = 0
        self.good_bytes = 0

    def feed(self, chunk: bytes):
        self.buf.extend(chunk)
        while True:
            # Drop bytes until magic is found.
            idx = self.buf.find(MAGIC)
            if idx < 0:
                # Keep at most 1 byte in case a split magic is arriving.
                if len(self.buf) > 1:
                    del self.buf[:-1]
                return
            if idx > 0:
                del self.buf[:idx]

            # Need: magic(2)+ver(1)+len(2) before deciding the frame size.
            if len(self.buf) < 5:
                return
            ver = self.buf[2]
            (length,) = struct.unpack_from("<H", self.buf, 3)
            if ver != 1 or length < 14:
                self.bad_frames += 1
                del self.buf[:2]  # resync after the bad magic
                continue

            total = 2 + 1 + 2 + length + 2 + 2
            if len(self.buf) < total:
                return  # wait for the rest of this frame

            frame = bytes(self.buf[:total])
            del self.buf[:total]

            tail_ok = frame[-2:] == b"\x0D\x0A"
            crc_rx = struct.unpack_from("<H", frame, total - 4)[0]
            crc_calc = crc16_modbus(frame[3:3 + 2 + length])  # len..data
            if not tail_ok or crc_rx != crc_calc:
                self.bad_frames += 1
                continue  # buffer starts at next possible magic

            (seq, ms, samples, channels, fs_code, status) = struct.unpack_from(
                "<IIHBBH", frame, 5
            )
            count = samples * channels
            if count == 0 or length != 14 + count * 4:
                self.bad_frames += 1
                continue

            data = struct.unpack_from(f"<{count}i", frame, 5 + 14)
            self.good_frames += 1
            self.good_bytes += total

            if self.last_seq is not None:
                delta = (seq - self.last_seq) & 0xFFFFFFFF
                if delta > 1:
                    self.lost_frames += delta - 1
            self.last_seq = seq

            yield {
                "seq": seq, "ms": ms, "samples": samples,
                "channels": channels, "fs_code": fs_code,
                "status": status, "data": data,
            }


def main():
    ap = argparse.ArgumentParser(description="EEG_on_STM32 stage-A receiver")
    ap.add_argument("--port", required=True, help="COM port, e.g. COM6")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--seconds", type=float, default=600.0)
    ap.add_argument("--save", action="store_true",
                    help="save raw bytes and parsed samples")
    args = ap.parse_args()

    ser = serial.Serial(args.port, args.baud, bytesize=8, parity="N",
                        stopbits=1, timeout=0.1)
    print(f"Opened {ser.port} @ {ser.baudrate}. TEST data expected.")

    parser = FrameParser()
    raw_file = None
    npz_path = None
    saved_samples = []
    saved_meta = []
    if args.save:
        stamp = time.strftime("%Y%m%d_%H%M%S")
        raw_file = open(f"eeg_raw_{stamp}.bin", "wb")
        npz_path = f"eeg_samples_{stamp}.npz"

    start = time.monotonic()
    stat_time = start
    stat_frames = 0
    stat_bytes = 0
    exit_code = 0

    try:
        while time.monotonic() - start < args.seconds:
            chunk = ser.read(4096)
            if chunk:
                if raw_file:
                    raw_file.write(chunk)
                stat_bytes += len(chunk)
                for frame in parser.feed(chunk):
                    stat_frames += 1
                    if args.save:
                        saved_samples.append(frame["data"])
                        saved_meta.append((frame["seq"], frame["ms"],
                                           frame["samples"],
                                           frame["channels"],
                                           frame["fs_code"],
                                           frame["status"]))

            now = time.monotonic()
            if now - stat_time >= 2.0:
                rate = stat_frames / (now - stat_time)
                brate = stat_bytes / (now - stat_time)
                print(f"t={now-start:7.1f}s frames={parser.good_frames:8d} "
                      f"rate={rate:6.2f}/s bytes={brate:8.0f}/s "
                      f"lost={parser.lost_frames:5d} bad={parser.bad_frames:4d}")
                stat_time = now
                stat_frames = 0
                stat_bytes = 0
    except KeyboardInterrupt:
        print("Interrupted by user.")
    except serial.SerialException as exc:
        print(f"Serial error: {exc}")
        exit_code = 2
    finally:
        ser.close()
        if raw_file:
            raw_file.close()
        if args.save and saved_samples:
            import numpy as np
            np.savez_compressed(
                npz_path,
                samples=np.concatenate(saved_samples).reshape(-1,
                        saved_samples[0].size // max(1, saved_meta[0][3])),
                meta=np.array(saved_meta, dtype=np.int64),
            )
            print(f"Saved {npz_path}")

    print(f"Done. good={parser.good_frames} lost={parser.lost_frames} "
          f"bad={parser.bad_frames}")
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
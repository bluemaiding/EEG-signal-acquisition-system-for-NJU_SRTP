#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EEG_on_STM32 Stage-A real-time GUI (TEST DATA ONLY).

8-channel waveform display + connection + loss statistics + file save.

Usage:
    python eeg_gui.py --port COM7
    python eeg_gui.py --port COM7 --baud 115200

Requires: pyserial, PySide6, numpy, matplotlib
(pipeline uses matplotlib qtagg backend, no pyqtgraph needed)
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

import numpy as np
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QComboBox, QLineEdit, QGroupBox,
    QPlainTextEdit,
)
from PySide6.QtCore import QTimer, Qt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure

MAGIC = b"\xAA\x55"
CRC_INIT = 0xFFFF
CRC_POLY = 0xA001
CHANNELS = 8
DISPLAY_POINTS = 600   # points visible per channel in plot
PLOT_REFRESH_MS = 100  # GUI update interval

CHANNEL_COLORS = [
    "#1f77b4", "#ff7f0e", "#2ca02c", "#d62728",
    "#9467bd", "#8c564b", "#e377c2", "#7f7f7f",
]

STATUS_FLAGS = {
    0x0001: "TEST_DATA",
    0x0002: "OVERRUN",
}


def crc16_modbus(data: bytes) -> int:
    crc = CRC_INIT
    for b in data:
        crc ^= b
        for _ in range(8):
            crc = (crc >> 1) ^ CRC_POLY if crc & 1 else crc >> 1
    return crc & 0xFFFF


class FrameParser:
    """Same parser as eeg_rx.py, adapted for GUI use."""

    def __init__(self):
        self.buf = bytearray()
        self.bad_frames = 0
        self.last_seq = None
        self.lost_frames = 0
        self.good_frames = 0

    def feed(self, chunk: bytes):
        self.buf.extend(chunk)
        while True:
            idx = self.buf.find(MAGIC)
            if idx < 0:
                if len(self.buf) > 1:
                    del self.buf[:-1]
                return
            if idx > 0:
                del self.buf[:idx]
            if len(self.buf) < 5:
                return
            ver = self.buf[2]
            (length,) = struct.unpack_from("<H", self.buf, 3)
            if ver != 1 or length < 14:
                self.bad_frames += 1
                del self.buf[:2]
                continue
            total = 2 + 1 + 2 + length + 2 + 2
            if len(self.buf) < total:
                return
            frame = bytes(self.buf[:total])
            del self.buf[:total]
            tail_ok = frame[-2:] == b"\x0D\x0A"
            crc_rx = struct.unpack_from("<H", frame, total - 4)[0]
            crc_calc = crc16_modbus(frame[3:3 + 2 + length])
            if not tail_ok or crc_rx != crc_calc:
                self.bad_frames += 1
                continue
            (seq, ms, samples, channels, fs_code, status) = struct.unpack_from(
                "<IIHBBH", frame, 5
            )
            count = samples * channels
            if count == 0 or length != 14 + count * 4:
                self.bad_frames += 1
                continue
            data = struct.unpack_from(f"<{count}i", frame, 5 + 14)
            self.good_frames += 1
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


class MainWindow(QMainWindow):
    def __init__(self, port, baud):
        super().__init__()
        self.port_name = port
        self.baud = baud
        self.parser = FrameParser()
        self.ser = None
        self.running = False

        # Per-channel display buffers (raw int32, latest DISPLAY_POINTS).
        self.data = np.zeros((CHANNELS, DISPLAY_POINTS), dtype=np.int32)
        self.total_samples = 0

        self.setWindowTitle("EEG_on_STM32 Stage-A - TEST DATA")
        self.resize(1100, 700)
        self._build_ui()

        # Serial read timer: fast enough to drain 11.5 KB/s.
        self.rx_timer = QTimer()
        self.rx_timer.setInterval(20)
        self.rx_timer.timeout.connect(self._read_serial)

        # GUI plot refresh timer: slower than data rate.
        self.plot_timer = QTimer()
        self.plot_timer.setInterval(PLOT_REFRESH_MS)
        self.plot_timer.timeout.connect(self._refresh_plot)

    def _build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        # --- Connection bar ---
        conn_group = QGroupBox("Connection")
        conn_layout = QHBoxLayout(conn_group)

        conn_layout.addWidget(QLabel("Port:"))
        self.port_edit = QLineEdit(self.port_name)
        self.port_edit.setFixedWidth(80)
        conn_layout.addWidget(self.port_edit)

        conn_layout.addWidget(QLabel("Baud:"))
        self.baud_edit = QLineEdit(str(self.baud))
        self.baud_edit.setFixedWidth(80)
        conn_layout.addWidget(self.baud_edit)

        self.btn_connect = QPushButton("Connect")
        self.btn_connect.clicked.connect(self._toggle_connect)
        conn_layout.addWidget(self.btn_connect)

        self.btn_save = QPushButton("Save")
        self.btn_save.setEnabled(False)
        self.btn_save.clicked.connect(self._save_data)
        conn_layout.addWidget(self.btn_save)

        conn_layout.addStretch()
        layout.addWidget(conn_group)

        # --- Status bar ---
        stat_group = QGroupBox("Status")
        stat_layout = QHBoxLayout(stat_group)

        self.lbl_frames = QLabel("Frames: 0")
        self.lbl_lost = QLabel("Lost: 0")
        self.lbl_bad = QLabel("Bad: 0")
        self.lbl_rate = QLabel("Rate: 0.0 f/s")
        self.lbl_bytes = QLabel("Bytes: 0/s")
        self.lbl_samples = QLabel("Samples: 0")
        self.lbl_status = QLabel("Flags: --")

        for w in [self.lbl_frames, self.lbl_lost, self.lbl_bad,
                  self.lbl_rate, self.lbl_bytes, self.lbl_samples,
                  self.lbl_status]:
            stat_layout.addWidget(w)
        stat_layout.addStretch()
        layout.addWidget(stat_group)


        # --- Command bar ---
        cmd_group = QGroupBox("Commands")
        cmd_layout = QHBoxLayout(cmd_group)
        self.btn_hello = QPushButton("HELLO")
        self.btn_hello.clicked.connect(lambda: self._send_cmd("HELLO"))
        self.btn_start = QPushButton("START")
        self.btn_start.clicked.connect(lambda: self._send_cmd("START"))
        self.btn_stop = QPushButton("STOP")
        self.btn_stop.clicked.connect(lambda: self._send_cmd("STOP"))
        self.btn_status = QPushButton("STATUS")
        self.btn_status.clicked.connect(lambda: self._send_cmd("STATUS"))
        for w in [self.btn_hello, self.btn_start, self.btn_stop, self.btn_status]:
            cmd_layout.addWidget(w)
        cmd_layout.addStretch()
        layout.addWidget(cmd_group)

        # --- Log area ---
        self.log_box = QPlainTextEdit()
        self.log_box.setMaximumHeight(100)
        self.log_box.setReadOnly(True)
        self.log_box.setPlaceholderText("Device responses appear here...")
        layout.addWidget(self.log_box)

        # --- Plot area: 8 stacked subplots sharing x ---
        self.fig = Figure(figsize=(10, 6))
        self.canvas = FigureCanvasQTAgg(self.fig)
        self.axes = []
        for ch in range(CHANNELS):
            ax = self.fig.add_subplot(CHANNELS, 1, ch + 1)
            ax.set_ylabel(f"CH{ch + 1}", fontsize=8)
            ax.tick_params(labelsize=7)
            line, = ax.plot([], [], lw=0.8, color=CHANNEL_COLORS[ch])
            self.axes.append(ax)
        self.lines = [ax.lines[0] for ax in self.axes]
        self.fig.subplots_adjust(hspace=0.25, left=0.07, right=0.97,
                                 top=0.97, bottom=0.05)
        layout.addWidget(self.canvas)

        self._update_ui_state(connected=False)

    def _toggle_connect(self):
        if self.running:
            self._disconnect()
        else:
            self._connect()

    def _connect(self):
        try:
            port = self.port_edit.text().strip()
            baud = int(self.baud_edit.text().strip())
            self.ser = serial.Serial(port, baud, timeout=0.05)
            self.port_name = port
            self.baud = baud
            self.running = True
            self.parser = FrameParser()  # fresh stats
            self.data[:] = 0
            self.total_samples = 0
            self.rx_timer.start()
            self.plot_timer.start()
            self.btn_connect.setText("Disconnect")
            self.btn_save.setEnabled(True)
            self._update_ui_state(connected=True)
            for b in [self.btn_hello, self.btn_start, self.btn_stop, self.btn_status]:
                b.setEnabled(True)
        except serial.SerialException as exc:
            self.setWindowTitle(f"Connection error: {exc}")

    def _disconnect(self):
        self.running = False
        self.rx_timer.stop()
        self.plot_timer.stop()
        if self.ser:
            self.ser.close()
            self.ser = None
        self.btn_connect.setText("Connect")
        self._update_ui_state(connected=False)
        for b in [self.btn_hello, self.btn_start, self.btn_stop, self.btn_status]:
            b.setEnabled(False)

    def _update_ui_state(self, connected):
        self.port_edit.setEnabled(not connected)
        self.baud_edit.setEnabled(not connected)

    def _read_serial(self):
        if not self.ser or not self.running:
            return
        try:
            chunk = self.ser.read(4096)
        except serial.SerialException:
            self._disconnect()
            return
        if not chunk:
            return
        # Device may send ASCII responses between binary frames.
        if chunk and chunk[0] != 0xAA and 0x20 <= chunk[0] < 0x7F:
            try:
                text_end = chunk.index(0x0A)
                text = chunk[:text_end+1].decode("ascii", errors="replace").strip()
                if text:
                    self.log_box.appendPlainText("< " + text)
            except ValueError:
                pass
        for frame in self.parser.feed(chunk):
            n = frame["samples"]
            ch = frame["channels"]
            if ch != CHANNELS:
                continue
            arr = np.array(frame["data"], dtype=np.int32).reshape(n, ch)
            # Append to ring buffer
            self.data = np.roll(self.data, -n, axis=1)
            self.data[:, -n:] = arr.T
            self.total_samples += n

    def _refresh_plot(self):
        x = np.arange(DISPLAY_POINTS)
        for ch in range(CHANNELS):
            self.lines[ch].set_data(x, self.data[ch])
            self.axes[ch].set_xlim(0, DISPLAY_POINTS)
            y = self.data[ch]
            if y.size > 0:
                lo, hi = int(y.min()), int(y.max())
                margin = max(1, (hi - lo) // 10)
                self.axes[ch].set_ylim(lo - margin, hi + margin)
        self.canvas.draw_idle()
        self._update_stats()

    def _update_stats(self):
        p = self.parser
        elapsed = time.monotonic() - getattr(self, '_start_time', time.monotonic())
        if elapsed < 1:
            rate = 0
        else:
            rate = p.good_frames / elapsed
        self.lbl_frames.setText(f"Frames: {p.good_frames}")
        self.lbl_lost.setText(f"Lost: {p.lost_frames}")
        self.lbl_bad.setText(f"Bad: {p.bad_frames}")
        self.lbl_rate.setText(f"Rate: {rate:.1f} f/s")
        self.lbl_bytes.setText(f"Samples: {self.total_samples}")
        flags = []
        if self.total_samples > 0:
            for bit, name in STATUS_FLAGS.items():
                if p.good_frames > 0:
                    pass  # status from latest frame; simplified here
        self.lbl_status.setText("Flags: TEST_DATA")

    def _send_cmd(self, cmd):
        if not self.ser or not self.running:
            self.log_box.appendPlainText("[Not connected]")
            return
        try:
            self.ser.write((cmd + "\n").encode("ascii"))
            self.log_box.appendPlainText("> " + cmd)
        except Exception as exc:
            self.log_box.appendPlainText("[TX error] " + str(exc))

    def _save_data(self):
        from PySide6.QtWidgets import QFileDialog
        path, _ = QFileDialog.getSaveFileName(
            self, "Save samples", "eeg_gui_data.npz", "NumPy (*.npz)")
        if not path:
            return
        np.savez_compressed(path,
                            data=self.data.copy(),
                            total_samples=self.total_samples,
                            frames=self.parser.good_frames,
                            lost=self.parser.lost_frames,
                            bad=self.parser.bad_frames)
        self.setWindowTitle(f"Saved: {path}")

    def closeEvent(self, event):
        self._disconnect()
        event.accept()


def main():
    ap = argparse.ArgumentParser(description="EEG_on_STM32 GUI")
    ap.add_argument("--port", default="COM7")
    ap.add_argument("--baud", type=int, default=115200)
    args = ap.parse_args()

    app = QApplication(sys.argv)
    win = MainWindow(args.port, args.baud)
    win.show()
    win._start_time = time.monotonic()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

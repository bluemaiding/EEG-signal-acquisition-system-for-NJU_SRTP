#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
读取串口助手(SSCOM)保存的交流电压采样数据,画波形并做基本分析。

用法:
    python plot_ac.py                # 读取当前目录下 recv.txt
    python plot_ac.py 数据文件.txt    # 或指定文件

说明:
    - 每行一个电压值(小数),来自工程 AC_Voltage(3.2 交流采样,整段上传)
    - 采样率默认 1000 Hz(TIM6 定时器 1ms 一次采样)
    - 自动跳过非数值行,兼容 SSCOM 保存时混入的时间戳/表头
    - 依赖 numpy、matplotlib;若未安装先执行: pip install numpy matplotlib

依赖分析数据时,请在 SSCOM 里:
    - 端口 COM6, 波特率 9600
    - 勾选"保存接收数据"存成 txt(文件里应是纯数字,每行一个)
    - 不要勾选"加时间戳"(会混入非数值内容,本脚本会跳过但可能丢行)
"""
import sys
import numpy as np
import matplotlib.pyplot as plt


def load_data(path):
    """读取文本,跳过非数值行,返回电压数组。"""
    vals = []
    with open(path, 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                vals.append(float(line))
            except ValueError:
                continue          # 跳过表头/时间戳/乱码行
    return np.array(vals)


def main():
    fs = 1000.0                     # 采样率 Hz(对应 TIM6 1kHz)
    path = sys.argv[1] if len(sys.argv) > 1 else "recv.txt"

    v = load_data(path)
    if v.size == 0:
        print("未读取到有效数据,请检查文件路径或数据内容。")
        return

    dt = 1.0 / fs
    t = np.arange(v.size) * dt

    # ---- 基本统计 ----
    vpp = v.max() - v.min()
    vmean = v.mean()
    print(f"采样点数: {v.size}")
    print(f"时长: {t[-1]:.3f} s")
    print(f"最小值/最大值: {v.min():.3f} / {v.max():.3f} V")
    print(f"峰峰值 Vpp: {vpp:.3f} V,  均值(偏置中心): {vmean:.3f} V")

    # ---- 频率估计:信号经 offset 抬升,以均值为中心线,上升沿穿越为周期计 ----
    center = vmean
    cross = np.where((v[:-1] <= center) & (v[1:] > center))[0]
    if cross.size >= 2:
        diffs = np.diff(cross)                 # 相邻两次上升穿越间隔 = 一个周期(样本数)
        period = np.median(diffs) * dt         # 中位数抗个别异常
        freq = 1.0 / period
        print(f"估计频率: {freq:.2f} Hz  (周期 {period:.3f} s)")
    else:
        print("无法估计频率(数据过短或非周期信号)。")

    # ---- 画图:最多显示前 2000 个点,便于看清波形 ----
    show = min(v.size, 2000)
    plt.figure(figsize=(10, 4))
    plt.plot(t[:show], v[:show], lw=1.2)
    plt.axhline(center, color='gray', ls='--', lw=0.8, label=f'均值 {center:.3f}V')
    plt.xlabel('时间 (s)')
    plt.ylabel('电压 (V)')
    plt.title(f'AC_Voltage 交流采样波形 (前 {show} 点, {t[show-1]:.3f}s)')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig("waveform.png", dpi=150)       # 同时保存图片
    plt.show()


if __name__ == "__main__":
    main()

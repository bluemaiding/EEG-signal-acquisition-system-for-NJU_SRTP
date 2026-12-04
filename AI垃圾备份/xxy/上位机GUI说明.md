# 上位机 GUI 说明

文件位置：`STM32主控部分-xxy\EEG_on_STM32\eeg_gui.py`

## 运行方式

```powershell
python eeg_gui.py --port COM7
python eeg_gui.py --port COM7 --baud 115200
```

也可以不传参数，默认 COM7 / 115200，界面里可改。

## 依赖

已确认你本机可用：

- pyserial（之前装过）
- PySide6 6.12.0
- numpy 2.3.3
- matplotlib 3.10.8（用 qtagg 后端画图，不需要 pyqtgraph）

pyqtgraph 因网络代理装不上，本 GUI 改用 matplotlib 的 Qt 后端。显示效果对阶段 A 足够。

## 功能

| 功能 | 说明 |
|---|---|
| 8 路实时波形 | 8 个纵向子图共享横轴，显示最近 600 个采样点 |
| 连接/断开 | 点 Connect 后自动启动接收和绘图 |
| 统计栏 | 帧数、丢帧数、坏帧数、帧速率、总样本数 |
| 状态标志 | 当前版本固定显示 TEST_DATA |
| 保存 | Save 按钮把当前显示数据和统计保存为 .npz |

## 已完成验证

- 脚本语法通过 `py_compile`。
- `FrameParser` 用乱序字节流、断帧、垃圾字节测试：3 个好帧解析正确，4 个丢帧被统计，坏帧后能重新同步。
- matplotlib qtagg 后端导入测试通过。

## 界面预期

打开后你会看到：

- 顶部连接栏：Port、Baud 输入框，Connect / Save 按钮。
- 中部状态栏：Frames / Lost / Bad / Rate / Samples / Flags。
- 下方 8 个波形窗口，CH1 到 CH8 从上到下排列。

点 Connect 后波形应开始滚动。CH1 是真实 ADC 值（0~4095），CH2 是锯齿波，CH3 固定在 1002，CH4~CH8 是 ADC 值加固定偏移。

## 已知限制

1. 显示是滚动窗口（最近 600 点），不做历史缩放；完整数据用 Save 保存。
2. 8 路窗口同时自动缩放 Y 轴，不同通道幅值差大时可能闪跳；后续可加锁定。
3. 状态栏 Flags 目前不逐帧更新 status 位，只显示静态 TEST_DATA；后续可改成随帧更新。
4. GUI 没有下行命令按钮（START/STOP/STATUS），等你跑通后下一步再加。

## 下一步建议

1. 跑 GUI 确认 8 路波形滚动正常。
2. 点 Save 检查 .npz 能重新读出。
3. 下一步加命令按钮：Send HELLO / Send STATUS / Send START / Send STOP。
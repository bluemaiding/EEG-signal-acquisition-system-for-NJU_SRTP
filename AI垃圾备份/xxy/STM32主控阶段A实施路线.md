# STM32 阶段 A 实施路线

说明：按你的要求，后续 Markdown 写到主文件夹 `D:\Desktop\知识库\03 项目\姜乃卓大创` 下。本文件对应当前 `STM32主控部分-xxy\EEG_on_STM32` 工程。

## 思路总览

现在做的是阶段 A：**先用现有 STM32F429 板和内部 ADC 数据，建立 8 通道二进制帧 + PC 实时接收/解析/显示/保存的闭环。** 不接 LHE7909，不改波特率，不画 PCB。

主线：

```mermaid
flowchart LR
    A[STM32 内部ADC/假数据源] --> B[协议层组帧+状态计数]
    B --> C[传输层 UART 115200]
    C --> D[PC 接收层]
    D --> E[协议层解析+CRC+丢帧统计]
    E --> F[显示层 8路波形]
    E --> G[文件保存]
```

升级时只替换数据源层或传输层，协议层和 PC 应用层长期复用。

## 改代码顺序

建议新增三个模块，不要把逻辑都塞进 `main.c`：

### 1. 先建协议头 `protocol.h`

固定第一版帧格式：

```c
#define EEG_FRAME_MAGIC0 0xAA
#define EEG_FRAME_MAGIC1 0x55
#define EEG_PROTO_VERSION 1
#define EEG_MAX_CHANNELS 8
#define EEG_SAMPLES_PER_FRAME 20
```

帧布局：

```text
AA 55
ver        u8
len        u16 LE     从 seq 开始到数据区结束
seq        u32 LE
ms         u32 LE
samples    u16 LE     每帧点数
channels   u8
fs_code    u8
status     u16 LE
data       samples * channels * s32 LE
crc16      u2 LE      CRC-16/MODBUS，覆盖 len..data
tail       0D 0A
```

临时用 `s32`；后续接真实 AFE 再压 24 位。

### 2. 数据源层

阶段 A 可直接用当前 ADC DMA 缓冲填充 8 个通道字段：

- `ch[0]` 放真实 ADC 值；
- `ch[1..7]` 放可识别测试码，例如 `1000+i`、慢斜坡或正弦；
- 所有假数据在文件头注释中标记 TEST。

以后接真实 AFE 时，只替换这个填充函数。

### 3. 组帧函数

在协议层实现：

- 填充字段；
- 按 little-endian 写入缓冲；
- 计算 CRC-16/MODBUS；
- 返回帧长度。

### 4. 传输层

阶段 A 先沿用阻塞 `HAL_UART_Transmit`，但抽成独立函数：

```c
int transport_send(const uint8_t *buf, uint16_t len);
```

后续只改这里换 DMA 或 USB。

### 5. 发送调度

- 每 20 个采样点组一帧；
- 250 SPS 时约每 80 ms 一帧；
- 1 kHz 内部 ADC 当前可先按每 20 点一帧发送，观察吞吐；
- 加 `frame_seq`、`tx_frame_count`、`overrun_count`。

### 6. PC 接收器

新建 `eeg_rx.py`，命令行第一版：

- pySerial 打开 COM，115200 8N1；
- 状态机找 `AA 55`；
- 读 `len`，等齐完整帧；
- CRC 校验；
- 解析 `seq/ms/samples/channels/fs_code/status`；
- 每秒打印帧数、丢帧数、坏帧数；
- 保存 `raw.bin` 和 `samples.csv` 或 `.npz`。

### 7. 8 路实时显示

解析稳定后再加 PySide6 + PyQtGraph；显示可降采样，保存保留原始点。

### 8. 下行命令

先做文本命令：

- `HELLO`：回版本和状态；
- `START/STOP`：控制发送；
- `STATUS`：回帧计数和溢出计数。

RX 解析放主循环，不在中断里处理长逻辑。

## 如何验证

### 单元级

1. STM32 组帧函数用已知输入生成一帧，串口助手抓十六进制，人工核对帧头、长度、seq 和 CRC。
2. Python CRC 与 STM32 CRC 对同一字节串结果一致。
3. 长度字段与实际帧长一致。

### 链路级

1. 250 SPS 假数据，PC 每秒约 12.5 帧；
2. 连续运行 10 分钟，帧号连续；
3. 人为拔插串口，程序报错误或退出，不静默卡死；
4. 保存文件能重新解析；
5. `STATUS` 能返回发送计数。

### 分层验证

1. 注释中能看到 TEST 标记，不会误当脑电；
2. 修改波特率或换 USB 时，不改协议层；
3. 接真实 AFE 时，只改数据源层。

## 当前第一步

1. 在工程里新增 `protocol.h/protocol.c`；
2. 把当前 ADC 发送流程改为 8 通道帧；
3. 同步写 `eeg_rx.py`；
4. 抓一帧十六进制核对；
5. 连续 10 分钟丢帧测试。

## 风险提示

- F429 板载 USB 转串口是否支持更高波特率，阶段 B 前要查教材或原理图；
- 当前阻塞发送只能用于阶段 A；
- CRC 两端必须一致，先做对拍测试；
- 假数据严禁写成真实脑电。
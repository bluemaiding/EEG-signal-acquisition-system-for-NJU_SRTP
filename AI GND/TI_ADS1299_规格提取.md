# TI ADS1299-x 数据手册 量化规格提取

- 来源文件：`TI ADS1299 数据手册.pdf_by_PaddleOCR-VL-1.6.md`（共 2070 行，PaddleOCR 识别版，TI 原文档 Rev C）
- 提取范围：`ADS1299`（8 通道）；`ADS1299-4`（4 通道）与 `ADS1299-6`（6 通道）为同族同封装
- 说明：凡标注「计算值/推导值」的是由手册公式推算，非手册直接给出；手册中确实没有的写 **未找到**

---

## 1. 通道数 / ADC 架构 / 数据率 / PGA

| 参数 | 数值 | 条件 |
|---|---|---|
| 器件型号 / 通道数 | ADS1299-4 = 4 ch；ADS1299-6 = 6 ch；**ADS1299 = 8 ch** | Device Comparison（L189） |
| ADC 架构 | 24 位 ΔΣ（二阶调制器，专为低噪声优化），**每通道一个 ADC，同步采样** | L480、L648 |
| 调制器采样率 | f_MOD = f_CLK / 2 | f_CLK = 2.048 MHz 时 f_MOD = 1.024 MHz（L648、L1719） |
| 分辨率 | 24 bits | 全器件（L263） |
| 数据率 DR | **250 SPS ~ 16 kSPS**（8 档） | f_CLK = 2.048 MHz（L263、L1215） |
| DR 档位（CONFIG1.DR[2:0]） | 000=16 kSPS(f_MOD/64)、001=8 kSPS、010=4 kSPS、011=2 kSPS、100=1 kSPS、101=500 SPS、110=250 SPS、111=保留 | f_MOD = f_CLK/2（L1215） |
| −3 dB 带宽对应 | DR=000 → 4193 Hz；001→2096；010→1048；011→524；100→262；101→131；110→65 Hz | 5 V 模拟电源（Table 1~4，L445/454/463/472） |
| PGA | 每通道 1 个差分输入/输出低噪声 PGA（位于通道 MUX 之后） | 七个增益档（L601） |
| 增益设置 | **1, 2, 4, 6, 8, 12, 24**（CHnSET.GAINn[2:0]；111 = Do not use） | L601、L1297 |
| PGA 小信号带宽 | 增益 1→662 kHz；2→332；4→165；6→110；8→83；12→55；24→27 kHz | 室温，小信号（Table 5，L614） |
| PGA 电阻串 | 增益 = 12 时为 39.6 kΩ | 构成 PGA 输出的差分电流通路（L616） |
| 数字滤波器 | 每通道**三阶 sinc** 可变抽取率低通；抽取率由 CONFIG1.DR[2:0] 全局设定（所有通道同速率） | L685、L689 |
| 滤波器建立 | 输入阶跃后需 3 × t_DR 建立；第 4 个 DRDY 输出已建立数据 | L703、L893 |

---

## 2. 输入参考噪声（核心指标）

**测试条件（全部 4 张表相同）**：正常工作模式，5 V 模拟电源（AVDD−AVSS = 5 V），4.5 V 基准，T_A = +25 °C，输入短接（无电极电阻），≥1000 点连续读数计算 RMS 与峰峰值，10 秒数据；低压降数据率下 µVpp/µVrms 比值 ≈ 6.6（L426、L440~L474）。

### Table 1：PGA 增益 = 1 / 2（L445）

| DR[2:0] | 数据率 (SPS) | −3 dB BW (Hz) | G=1 µVrms | G=1 µVpp | G=1 DR (dB) | G=1 ENOB | G=2 µVrms | G=2 µVpp | G=2 DR (dB) | G=2 ENOB |
|---|---|---|---|---|---|---|---|---|---|---|
| 000 | 16000 | 4193 | 21.70 | 151.89 | 103.3 | 17.16 | 10.85 | 75.94 | 103.3 | 17.16 |
| 001 | 8000 | 2096 | 6.93 | 48.53 | 113.2 | 18.81 | 3.65 | 25.52 | 112.8 | 18.74 |
| 010 | 4000 | 1048 | 4.33 | 30.34 | 117.3 | 19.49 | 2.28 | 15.95 | 116.9 | 19.41 |
| 011 | 2000 | 524 | 3.06 | 21.45 | 120.3 | 19.99 | 1.61 | 11.29 | 119.9 | 19.91 |
| 100 | 1000 | 262 | 2.17 | 15.17 | 123.3 | 20.49 | 1.14 | 7.98 | 122.9 | 20.41 |
| 101 | 500 | 131 | 1.53 | 10.73 | 126.3 | 20.99 | 0.81 | 5.65 | 125.9 | 20.91 |
| 110 | **250** | **65** | **1.08** | **7.59** | 129.3 | 21.48 | **0.57** | **3.99** | 128.9 | 21.41 |
| 111 | n/a | n/a | — | — | — | — | — | — | — | — |

### Table 2：PGA 增益 = 4 / 6（L454）

| DR[2:0] | 数据率 (SPS) | −3 dB BW (Hz) | G=4 µVrms | G=4 µVpp | G=4 DR (dB) | G=4 ENOB | G=6 µVrms | G=6 µVpp | G=6 DR (dB) | G=6 ENOB |
|---|---|---|---|---|---|---|---|---|---|---|
| 000 | 16000 | 4193 | 5.60 | 39.23 | 103.0 | 17.12 | 3.87 | 27.10 | 102.7 | 17.06 |
| 001 | 8000 | 2096 | 1.98 | 13.87 | 112.1 | 18.62 | 1.31 | 9.19 | 112.1 | 18.62 |
| 010 | 4000 | 1048 | 1.24 | 8.66 | 116.1 | 19.29 | 0.93 | 6.50 | 115.1 | 19.12 |
| 011 | 2000 | 524 | 0.88 | 6.13 | 119.2 | 19.79 | 0.66 | 4.60 | 118.1 | 19.62 |
| 100 | 1000 | 262 | 0.62 | 4.34 | 122.2 | 20.29 | 0.46 | 3.25 | 121.1 | 20.12 |
| 101 | 500 | 131 | 0.44 | 3.07 | 125.2 | 20.79 | 0.33 | 2.30 | 124.1 | 20.62 |
| 110 | **250** | **65** | **0.31** | **2.16** | 128.2 | 21.30 | **0.23** | **1.62** | 127.2 | 21.13 |

### Table 3：PGA 增益 = 8 / 12（L463）

| DR[2:0] | 数据率 (SPS) | −3 dB BW (Hz) | G=8 µVrms | G=8 µVpp | G=8 DR (dB) | G=8 ENOB | G=12 µVrms | G=12 µVpp | G=12 DR (dB) | G=12 ENOB |
|---|---|---|---|---|---|---|---|---|---|---|
| 000 | 16000 | 4193 | 3.05 | 21.32 | 102.3 | 16.99 | 2.27 | 15.89 | 101.3 | 16.83 |
| 001 | 8000 | 2096 | 1.11 | 7.80 | 111.0 | 18.45 | 0.92 | 6.41 | 109.2 | 18.14 |
| 010 | 4000 | 1048 | 0.79 | 5.52 | 114.0 | 18.95 | 0.65 | 4.53 | 112.2 | 18.64 |
| 011 | 2000 | 524 | 0.56 | 3.90 | 117.1 | 19.44 | 0.46 | 3.20 | 115.2 | 19.14 |
| 100 | 1000 | 262 | 0.39 | 2.76 | 120.1 | 19.94 | 0.32 | 2.26 | 118.3 | 19.65 |
| 101 | 500 | 131 | 0.28 | 1.95 | 123.1 | 20.44 | 0.23 | 1.61 | 121.2 | 20.14 |
| 110 | **250** | **65** | **0.20** | **1.38** | 126.1 | 20.95 | **0.16** | **1.13** | 124.3 | 20.65 |

### Table 4：PGA 增益 = 24（L472）

| DR[2:0] | 数据率 (SPS) | −3 dB BW (Hz) | µVrms | µVpp | DR (dB) | Noise-free bits | ENOB |
|---|---|---|---|---|---|---|---|
| 000 | 16000 | 4193 | 1.66 | 11.64 | 98.0 | 14.98 | 16.28 |
| 001 | 8000 | 2096 | 0.80 | 5.57 | 104.4 | 16.04 | 17.35 |
| 010 | 4000 | 1048 | 0.56 | 3.94 | 107.4 | 16.54 | 17.84 |
| 011 | 2000 | 524 | 0.40 | 2.79 | 110.4 | 17.04 | 18.35 |
| 100 | 1000 | 262 | 0.28 | 1.97 | 113.5 | 17.54 | 18.85 |
| 101 | 500 | 131 | 0.20 | 1.39 | 116.5 | 18.04 | 19.35 |
| 110 | **250** | **65** | **0.14** | **0.98** | 119.5 | 18.54 | 19.85 |

### 噪声相关公式与手册陈述

| 项目 | 数值/公式 | 条件 |
|---|---|---|
| ENOB 定义（RMS 噪声） | ENOB = log₂( VREF / (√2 × Gain × V_rms) ) | 式 1（L432） |
| 动态范围定义 | DR = 20 × log( VREF / (√2 × Gain × V_rms) ) | 式 2（L438） |
| 特征页头条噪声 | **1 µVpp（带宽 70 Hz）** | 特性章节（L7） |
| 电气特性表噪声 | 1 µVpp（typ） | 10 s 数据，0.01–70 Hz，增益 24（L263） |
| 电气特性表噪声（带 MAX） | 1 µVpp typ / **1.35 µVpp max** | 250 点、1 秒数据、增益 24、T_A = +25 °C（L263） |
| 电气特性表噪声（全温） | 1 µVpp typ / **1.6 µVpp max** | 250 点、1 秒数据、增益 24、T_A = −40~+85 °C（L263） |
| 手册结论 | 某些数据率/增益组合下输入参考噪声 **显著低于 1 µVrms**，足以应对 **10 µV_pk** 的最小信号幅度 | L1711 |
| 噪声密度（nV/√Hz） | **未找到**（仅 Figure 3「Input-Referred Noise」为图片，无数字） | L316–L355 |
| 峰值因子说明 | 低数据率下 µVpp/µVrms 比值 ≈ 6.6 | L426 |

### LSB 大小（由手册公式推导）

手册式 8：`1 LSB = (2 × VREF / Gain) / 2²⁴ = +FS / 2²³`（L1005）。取 VREF = 4.5 V：

| 增益 | 满量程差分输入（±VREF/Gain） | 1 LSB |
|---|---|---|
| 1 | ±4.5 V | 536.4 nV（计算值） |
| 2 | ±2.25 V | 268.2 nV（计算值） |
| 4 | ±1.125 V | 134.1 nV（计算值） |
| 6 | ±750 mV | 89.4 nV（计算值） |
| 8 | ±562.5 mV | 67.1 nV（计算值） |
| 12 | ±375 mV | 44.7 nV（计算值） |
| 24 | ±187.5 mV | **22.35 nV（计算值）** |

---

## 3. CMRR / PSRR / 失调 / 偏置电流 / 输入阻抗

**电气特性表统一条件**：T_A = −40~+85 °C（min/max），typ 为 +25 °C；AVDD−AVSS = 5 V，DVDD = 3.3 V，VREF = 4.5 V，外部 f_CLK = 2.048 MHz，数据率 250 SPS，增益 12（L259、L277）。

| 参数 | 数值 | 条件 |
|---|---|---|
| CMRR | **−110 dB (min) / −120 dB (typ)** | f_CM = 50 Hz 与 60 Hz；共模信号 AVSS+0.3 V ~ AVDD−0.3 V；取 8 通道中最差（L263、L267） |
| PSRR | **96 dB (typ)** | f_PS = 50 Hz 与 60 Hz（L263） |
| 串扰 Crosstalk | −110 dB (typ) | f_IN = 50/60 Hz（L263） |
| 输入失调电压 Offset error | **60 µV (typ)** | L263 |
| 失调漂移 Offset error drift | **80 nV/°C (typ)** | L263 |
| 增益误差 | 0.1 % FS (typ) / ±0.5 % FS (max) | 不含基准误差（L263） |
| 增益漂移 | 3 ppm/°C (typ) | 不含基准漂移（L263） |
| 通道间增益匹配 | 0.2 % FS (typ) | L263 |
| 输入偏置电流 | **±300 pA (typ)** | T_A = +25 °C，INxP/INxN = 2.5 V（L263） |
| 输入偏置电流（全温） | ±300 pA (typ) | T_A = −40~+85 °C，INxP/INxN = 2.5 V（L263） |
| 输入电容 | 20 pF (typ) | L263 |
| DC 输入阻抗（无导联脱落） | **1000 MΩ (min)**（正文另述 1 GΩ min） | L263、L1715 |
| DC 输入阻抗（电流源导联脱落开启） | **500 MΩ (typ)** | I_LEADOFF = 6 nA（L263）、L1715 |

---

## 4. 满量程输入范围

| 参数 | 数值 | 条件 |
|---|---|---|
| 满量程差分输入 | **±V_REF / gain** | Recommended Operating Conditions（L247） |
| 差分动态范围公式 | Full-Scale Range = ±V_REF / Gain = 2V_REF / Gain | 式 5（L644） |
| 共模输入范围 | 由方程约束：AVDD − 0.2 V − (Gain × V_MAX_DIFF / 2) > CM > AVSS + 0.2 V + (Gain × V_MAX_DIFF / 2) | 式 4，放大器距轨需 200 mV 余量（L622–L626） |
| 共模范围算例 | AVDD = 5 V、增益 12、V_MAX_DIFF = 350 mV → **2.3 V < CM < 2.7 V** | L636–L638 |
| 患者偏置放大器共模输入范围 | AVSS + 0.3 V ~ AVDD − 0.3 V | L263 |
| 推荐共模点 | (AVDD + AVSS) / 2（模拟电源中点） | 全差分配置下（L597） |
| 基准 | V_REF = 4.5 V（VREFN = AVSS，VREFP = AVSS + 4.5 V） | L247 |

---

## 5. 线性度 / 失真 / 信噪比

| 参数 | 数值 | 条件 |
|---|---|---|
| INL 积分非线性 | **8 ppm (typ)** | 满量程，增益 = 12，best fit（L263） |
| DNL | **未找到**（手册未给出 DNL 参数） | — |
| THD（ADC 通道） | **−99 dB (typ)** | V_IN = −0.5 dBFS，f_IN = 10 Hz（L263） |
| SNR | **121 dB (typ)** | V_IN = −2 dBFS，f_IN = 10 Hz，增益 = 12（L263） |
| SINAD | **未找到**（仅有 SNR 与 ENOB） | — |
| SFDR | **未找到** | — |
| THD（偏置放大器） | −80 dB (typ) | f_IN = 10 Hz，增益 = 1（L263） |
| ENOB | 见 Table 1~4（增益 24、250 SPS 时 19.85 bits） | L445/454/463/472 |
| 输出码格式 | 24 位二进制补码；+FS → 7FFFFFh，−FS → 800000h | Table 9（L1007、L1014） |

---

## 6. 电源、电流、功耗

| 参数 | 数值 | 条件 |
|---|---|---|
| AVDD（单极） | **4.75 / 5 / 5.25 V**（min/nom/max） | AVDD to AVSS（L247） |
| 双极供电 | **±2.5 V 模拟 + 3.3 V 数字**（§11.3 单列章节） | L1801 |
| AVDD − DVDD | −2.1 V ~ 3.6 V | L247 |
| DVDD | **1.8 / 1.8 / 3.6 V**（min/nom/max） | DVDD to DGND（L247） |
| 绝对最大 AVDD–AVSS | −0.3 V ~ 5.5 V | L223 |
| 绝对最大 DVDD–DGND | −0.3 V ~ 3.9 V | L223 |
| 绝对最大 AVSS–DGND | −3 V ~ 0.2 V | L223 |
| I_AVDD（正常工作，bias 关） | **ADS1299-4 = 4.06 mA；-6 = 5.57 mA；ADS1299 = 7.14 mA** | AVDD−AVSS = 5 V（L281） |
| I_DVDD @3.3 V | 0.54 / 0.66 / **1 mA**（4/6/8 ch） | DVDD = 3.3 V（L281） |
| I_DVDD @1.8 V | 0.27 / 0.34 / **0.5 mA**（4/6/8 ch） | DVDD = 1.8 V（L281） |
| 功耗（正常工作） | **8 ch：39 mW typ / 42 mW max**；6 ch：30/33 mW；4 ch：22/24 mW | 模拟电源 5 V，偏置放大器关（L281） |
| 每通道功耗 | **≈ 4.9 mW/ch（计算值）** | 39 mW ÷ 8 ch（由 L281 推导） |
| Power-down 功耗 | **10 µW**（三种通道数均同） | L281 |
| Standby 模式功耗 | **5.1 mW** | 含内部基准（L281） |
| Standby 唤醒时间 | 31.25 µs | L273 |
| 上电到 DRDY 拉低 | 150 ms | L273 |
| 电源旁路 | 每个电源 10 µF + 0.1 µF 固体陶瓷电容 | L1753 |
| VCAP 引脚电容 | VCAP1 = 100 µF；VCAP2 = 1 µF；VCAP3 = 1 µF ∥ 0.1 µF；VCAP4 = 1 µF；AVDD/AVDD1/DVDD 各 1 µF | L204、L215 |
| 上电时序 | 先供电稳定 → 给 CLK → 等 t_POR（≥ 2¹⁸ t_CLK）或 VCAP1 > 1.1 V（取更长者）→ 发 RESET；t_RST ≥ 2 t_CLK | Table 30（L1784） |
| ESD | HBM ±1000 V；CDM ±500 V | L233 |
| 热阻 | R_θJA = 46.2 °C/W；R_θJC(top) = 5.8；R_θJB = 19.6；ψ_JT = 0.2；ψ_JB = 19.2 | TQFP-64（L253） |

---

## 7. 内部功能模块

| 功能 | 数值 | 条件 |
|---|---|---|
| 内部振荡器频率 | **2.048 MHz** | L273、L484 |
| 内部振荡器精度 | **±0.5 %**（T_A = +25 °C）；**±2.5 %**（T_A = −40~+85 °C） | L273 |
| 振荡器启动时间 | 20 µs | L273 |
| 振荡器功耗 | 120 µW | L273 |
| 外部时钟输入范围 | 1.5 / 2.048 / 2.25 MHz（min/nom/max）；t_CLK = 414~666 ns | CLKSEL 引脚 = 0（L247、L290） |
| 时钟选择 | CLKSEL 引脚 + CONFIG1.CLK_EN 位；CLKSEL=0→外部时钟；=1 且 CLK_EN=0→内部振荡器（CLK 三态）；=1 且 CLK_EN=1→内部振荡器并在 CLK 引脚输出 | Table 6（L746） |
| 内部基准电压 | **4.5 V**（相对 AVSS 产生） | L273、L658 |
| 内部基准精度 | **±0.2 %** | L273 |
| 内部基准漂移 | **35 ppm/°C** | T_A = −40~+85 °C（L273） |
| 基准启动时间 | 150 ms | L273 |
| 基准外部电容 | VREFP 到 VREFN 至少接 10 µF | L215 |
| 基准降噪建议 | 外部限带电容使带宽 **< 10 Hz**，避免基准噪声主导系统噪声 | L669 |
| 外部基准 | 输入阻抗 5.6 kΩ；PD_REFBUF 关内部 buffer 后可外接 VREFP（默认上电为外部基准模式） | L273、L671 |
| 温度传感器 | 片内两个二极管（电流密度 16:1）；T = (读数(µV) − 145300 µV) / (490 µV/°C) + 25 °C | 读数 145 mV @ 25 °C，系数 490 µV/°C（L273、L534） |
| 电源电压监测 | MUX=011；通道 1/2/5/6/7/8 → 0.5 × (AVDD + AVSS)；通道 3/4 → DVDD / 4；建议增益设 1 | L546–L550 |
| 电压读数误差 | 模拟电源 2 %；数字电源 2 % | L273 |
| 测试信号 | 频率 f_CLK/2²¹、f_CLK/2²⁰（或 DC）；幅度 ±1 mV 或 ±2 mV；精度 ±2 % | CONFIG2：CAL_AMP = 1×或 2× (VREFP−VREFN)/2400（L273、L1237） |
| 导联脱落（DC） | 激励：外部上/下拉电阻（10 MΩ）或内部电流源/灌电流 **6 nA / 24 nA / 6 µA / 24 µA**；电流精度 ±20 % | ILEAD_OFF[1:0]（L273、L801、L1277） |
| 导联脱落（AC，单次/周期） | 带内频率 **7.8 Hz 或 31.2 Hz**；连续模式为 DC 或 f_DR/4（带外需外部电流源） | FLEAD_OFF[1:0]（L273、L830、L1277） |
| 导联脱落比较器阈值 | **8 档**：正端 95/92.5/90/87.5/85/80/75/70 %；负端 5/7.5/10/12.5/15/20/25/30 %；阈值精度 ±30 mV | COMP_TH[2:0]（L273、L1277） |
| 导联脱落状态 | LOFF_STATP / LOFF_STATN 寄存器，随输出数据流一起读出 | L824、L948 |
| 呼吸阻抗测量 | **未找到**（本手册不含 respiration 功能；仅 GPIO 寄存器描述里残留一句 ADS1298 的 "GPIO is not available in certain respiration modes"，L1469） | — |
| 偏置驱动 BIAS | 片内运放，可选取任意电极组合的平均作患者驱动；整合噪声 **2 µVrms**（BW = 150 Hz）；GBW 100 kHz；压摆率 0.07 V/µs；短路电流 1.1 mA；静态电流 20 µA | 负载 50 kΩ ∥ 10 pF，增益 1（L263） |
| BIAS 参考 | 内部 (AVDD + AVSS)/2 或外部电阻分压（CONFIG3.BIASREF_INT） | L867 |
| BIAS 回路直流增益 | V_out/V_in = −(R_f × N) / 330 kΩ（N = 使能作 BIAS 输入的通道数） | 式 11（L1729） |
| BIAS 上电导联脱落 | 上电时用电流源 + 比较器判断偏置电极连接状态；BIAS 放大器开启后电流源失效，仅比较器可用 | L844、L852 |
| SRB1 | MISC1[5] 置 1 时把 SRB1 引脚内部连到**所有 4/6/8 通道的反相输入**，实现参考montage | L1471–L1489、L1709 |
| SRB2 | CHnSET[3] 逐通道控制 SRB2 连接（0 = Open，1 = Closed） | L1297 |
| WCT（威尔逊中心端） | **未找到**（ADS1299 无 WCT 模块） | — |
| GPIO | 4 个通用数字 I/O（GPIO1~4，引脚 42/44/45/46）；寄存器 GPIO：GPIOD[4:1] 数据 / GPIOC[4:1] 方向（0 = 输出，1 = 输入）；复位默认 0Fh（全输入） | L204、L1469 |
| 输入 MUX 选项 | 000 正常电极；001 输入短路（失调/噪声测试）；010 配合 BIAS_MEAS 做 BIAS 测量；011 MVDD 电源测量；100 温度传感器；101 测试信号；110 BIAS_DRP；111 BIAS_DRN | CHnSET.MUXn[2:0]（L1297） |
| START / SYNC | 引脚 38；拉高 ≥ 2 t_CLK 或发 START 命令启动转换；多器件可用 START 引脚同步 | L215、L887、L1617 |
| DRDY | 引脚 47，低有效；新数据就绪时由高变低；CS 不影响 DRDY；SCLK 第一个下降沿 DRDY 拉高 | L204、L920–L928 |
| PWDN / RESET | PWDN 引脚 35（低有效，全芯片掉电）；RESET 引脚 36（低有效），RESET 命令在第 8 个 SCLK 下降沿生效，复位后需 18 t_CLK 完成初始化 | L215、L912 |
| 通道掉电 | CHnSET.PDn = 1；建议同时把 MUX 设为 001（输入短路） | L1297 |

---

## 8. 数字接口（SPI）

| 参数 | 数值 | 条件 |
|---|---|---|
| 接口 | SPI 兼容，4 线：CS(39)、SCLK(40)、DIN(34)、DOUT(43) | L1020、L204 |
| SPI 模式 | **CPOL = 0，CPHA = 1** | L304 |
| SCLK 最高速率 | t_SCLK,min = **50 ns → 20 MHz**；或 **66.6 ns → 15 MHz** | 50 ns：2.7 V ≤ DVDD ≤ 3.6 V；66.6 ns：1.8 V ≤ DVDD ≤ 2.0 V（L290） |
| SCLK 占空 | 高/低脉宽 ≥ 15 ns（3.3 V）/ 25 ns（1.8 V） | L290 |
| 数据边沿 | DIN 在 SCLK 下降沿移入；DOUT 在 SCLK 上升沿移出（MSB first） | L1030、L1050 |
| CS 时序 | CS 拉低到首个 SCLK ≥ 6 ns（3.3 V）/ 17 ns（1.8 V）；CS 高电平脉宽 ≥ 2 t_CLK；末个 SCLK 到 CS 拉高 ≥ 4 t_CLK | L290 |
| 命令译码时间 t_SDECODE | 4 t_CLK = **1.96 µs @ 2.048 MHz** | 多字节命令之间必须间隔 4 t_CLK（L1075–L1077） |
| 命令集 | 系统：WAKEUP 02h、STANDBY 04h、RESET 06h、START 08h、STOP 0Ah；数据读：RDATAC 10h（上电默认）、SDATAC 11h、RDATA 12h；寄存器：RREG 001r rrrr (2xh)、WREG 010r rrrr (4xh) + 第二字节 000n nnnn | Table 10（L1067） |
| RDATAC | 上电默认模式；每个 DRDY 自动输出数据；退出需 SDATAC；DRDY 前后 4 t_CLK 为禁入区 | L1099–L1103 |
| RDATA | 需发命令加载最新数据；可与下一个 DRDY 重叠而不损坏数据 | L1120 |
| 连续读 | 支持多次回读（RDATAC 下多发 SCLK，MSB 字节重复）；需 DAISY_EN = 1 | L950 |
| **8 通道每样本位数** | **216 bits = 24 状态位 + 24 bit × 8 通道** | L948 |
| 状态位格式 | 1100 + LOFF_STATP + LOFF_STATN + GPIO 寄存器 bits[4:7] | L948 |
| 最小 SCLK 速率约束 | t_SCLK < (t_DR − 4 t_CLK) / (N_BITS × N_CHANNELS + 24) | 式 9（L1040） |
| 例 | 8 通道 24 位 @ 500 SPS → 最小 SCLK **110 kHz** | L1036 |
| 菊花链最大器件数 | N_DEVICES = f_SCLK / [ f_DR × (N_BITS × N_CHANNELS + 24) ] | 式 10（L1666） |
| 例 | 8 通道 @ 2 kSPS、f_SCLK = 4 MHz → 可串 **10 片** | L1674 |
| 菊花链连线 | SCLK、DIN、CS 共享；第 2 片 DOUT 接第 1 片 DAISY_IN；无法使用多次回读；DAISY_IN 不用时接 DGND | L1638 |
| 级联（Cascade） | DOUT/SCLK/DIN 共享，每片独立 CS → 2 片组成 16 通道系统；n 片需 3 + n 根线 | L1611–L1632 |
| 菊花链限制 | 全部器件同寄存器设置时 DIN 也可共享（SPI 线降到 4 根），但 BIAS 驱动不能共享且必须用外部时钟 | L1652 |
| DRDY 与 START 时序 | START 拉低/STOP 命令到 DRDY 建立 ≥ 16 t_CLK；完成当前转换 ≥ 16 t_CLK | Table 8（L983） |
| 建立时间 t_SETTLE（DR[2:0]） | 000→521、001→1033、010→2057、011→4105、100→8201、101→16393、110→32777（单位 t_CLK） | Table 7（L908） |
| 寄存器映射 | 00h ID、01h CONFIG1、02h CONFIG2、03h CONFIG3、04h LOFF、05h~0Ch CH1SET~CH8SET、0Dh BIAS_SENSP、0Eh BIAS_SENSN、0Fh LOFF_SENSP、10h LOFF_SENSN、11h LOFF_FLIP、12h LOFF_STATP、13h LOFF_STATN、14h GPIO、15h MISC1、16h MISC2、17h CONFIG4 | Table 11（L1169） |
| CONFIG1 复位值 | 96h（DAISY_EN=0 菊花链；CLK_EN=0；DR[2:0]=110 → 250 SPS） | L1169、L1215 |
| CONFIG2 复位值 | C0h（INT_CAL=0 外部测试信号；CAL_AMP=0；CAL_FREQ=00） | L1169、L1237 |
| CONFIG3 复位值 | 60h（PD_REFBUF=0 内部基准 buffer 掉电） | L1169、L1257 |
| CONFIG4 复位值 | 00h（连续转换，SINGLE_SHOT=0） | L1169、L1529 |
| CHnSET 复位值 | 61h（PD=0，GAIN=110 → 24，SRB2=0，MUX=001 输入短路） | L1169、L1297 |
| GPIO 复位值 | 0Fh（GPIOD=0，GPIOC=Fh → 全为输入） | L1169 |
| 掉电通道输出 | 掉电通道输出被置为 '0'，但输出序列位置不变 | L948 |
| 单次模式 | CONFIG4.SINGLE_SHOT = 1；发 START 转换一次后 DRDY 保持低；发一次 START 会把数字滤波器复位，等效把数据率降为 1/4 | L989–L997 |

---

## 9. 封装 / 引脚 / 温度

| 参数 | 数值 | 条件 |
|---|---|---|
| 封装 | **TQFP-64（PAG）**，10.00 mm × 10.00 mm | 器件信息表（L64） |
| 工作温度 | **−40 °C ~ +85 °C** | L189、L247 |
| 可订购型号 | ADS1299-4PAG / -4PAGR；ADS1299-6PAG / -6PAGR；**ADS1299IPAG / ADS1299IPAGR / ADS1299IPAGR4**；MSL Level-3-260C-168 HR；Part marking = ADS1299 | L1920 |
| 关键引脚（节选） | AVDD：19/21/22/56（+59 电荷泵模拟电源）；AVDD1：54；AVSS：20/23/32/57（58 电荷泵地）；AVSS1：53；DVDD：48/50；DGND：33/49/51；VCAP1：28；VCAP2：30；VCAP3：55；VCAP4：26；VREFN：25；VREFP：24；BIASIN：62；BIASINV：61；BIASOUT：63；BIASREF：60；SRB1：17；SRB2：18；IN1P/N：16/15 … IN8P/N：2/1（IN5~IN8 仅 ADS1299-6/ADS1299 有）；CLK：37；CLKSEL：52；START：38；PWDN：35；RESET：36；CS：39；SCLK：40；DIN：34；DOUT：43；DRDY：47；DAISY_IN：41；GPIO1~4：42/44/45/46；NC：27/29；Reserved：64；RESV1：31（接 DGND） | L204、L215 |
| OCR 备注 | Pin Functions 表中 AVDD 行被 OCR 合并（"19, 21, 22, 56, 59" 后又单列 "59 电荷泵模拟电源"），AVDD/AVDD1 的引脚归属可能存在于原文中的两行，需以原 PDF 交叉核对 | L204 |
| 数字 I/O 电平 | V_IH ≥ 0.8 DVDD；V_IL ≤ 0.2 DVDD；V_OH ≥ 0.9 DVDD @ I_OH = −500 µA；V_OL ≤ 0.1 DVDD @ I_OL = +500 µA；输入电流 ±10 µA | DVDD = 1.8~3.6 V（L273） |

---

## 10. 应用与典型系统（TI 要求的外部元件）

### 手册列出的应用（L37–L49）

- 医疗器械：**脑电图（EEG）研究**、**胎儿心电图（ECG）**、睡眠研究监视器、双谱指数（BIS）、诱发音频电位（EAP）
- 手册同时说明可用于高性能多通道数据采集系统（把 ECG/EEG 专用电路掉电）

### 典型 EEG 采集系统设计指标（Table 29，L1703）

| 设计参数 | 数值 |
|---|---|
| 带宽 | 1 Hz – 50 Hz |
| 最小信号幅度 | 10 µV_pk |
| 输入阻抗 | > 10 MΩ |
| 耦合方式 | DC |

### TI 明确要求/建议的外部元件与连接

| 项目 | 内容 | 出处 |
|---|---|---|
| 输入 RC 滤波 | 无源 R_Filt + C_Filt 构成低通；**建议用跨接输入的差分电容 C_Filt**，而非各自对地的 RC，可显著提高 CMRR（消除元件失配依赖） | L1717 |
| 抗混叠 | 截止频率可远高于数据率（ΔΣ 先滤波后抽取）；需注意 f_MOD 及其整数倍处的通带重复（2.048 MHz f_CLK 时 f_MOD = 1.024 MHz）；R_Filt 最小值由医疗电子标准规定 | L1719 |
| 共模高频滤波 | 若加共模电容，其值应比差分电容小 **10~20 倍**，以免影响 CMRR | L1721 |
| 电极 | 推荐 montage：SEQUENTIAL（相邻电极差分，接 INxP/INxN）或 REFERENTIAL（参考电极接 **SRB1**，其余接各通道正输入） | L1707–L1709 |
| 是否需要额外放大/缓冲 | **不需要**：ADS1299 直接作 EEG 前端，无需电极与芯片之间的额外放大或缓冲级 | L1711 |
| DC 耦合 | 24 位分辨率允许信号 DC 耦合到 ADC（无需前端高通），可同时测量小 EEG 信号与较大 DC 失调 | L1713 |
| 基准电容 | VREFP 到 VREFN 至少 10 µF；高要求 EEG 使基准带宽 < 10 Hz；外部基准可用 REF5045 | L215、L669、L428 |
| 电源去耦 | 每个电源 10 µF + 0.1 µF 固体陶瓷电容；VCAP1 用非铁电电容（钽或 C0G/NPO）以防振动下压电噪声；内部基准时 VCAP1 噪声会劣化性能 | L1753、L1755 |
| VCAP 电容 | VCAP1 = 100 µF，VCAP2 = 1 µF，VCAP3 = 1 µF ∥ 0.1 µF，VCAP4 = 1 µF，各连到 AVSS | L215 |
| 时钟 | 内部振荡器（2.048 MHz，省电、适合电池系统）或外部时钟；菊花链时须由一片 master 输出内部时钟给其它片（CLKSEL = 1 且 CLK_EN = 1） | L737、L1615、L1652 |
| 晶振 | **未找到**（手册未要求晶振，仅要求外部时钟信号输入 CLK 引脚） | — |
| 偏置驱动环路外部元件 | BIASOUT→（外部 RC 滤波/反馈 R_f、C_f）→ BIASIN 闭环；运放所有端子均引出引脚；内部 PGA 输出端各有 330 kΩ 电阻，共模信号下并联参与 BIAS 直流增益 | L764、L856、L1727–L1729 |
| 需接 AVDD 的引脚 | 未用的模拟输入应掉电并**直接接 AVDD** | L1541 |
| 需悬空/接 AVSS | BIASOUT、BIASINV 悬空；BIASIN/BIASREF 悬空或接 AVSS；SRB1/SRB2 接 AVSS 或悬空 | L1543–L1547 |
| 数字引脚 | 未用数字输入**不可悬空**；两态设置引脚通过 ≥ 10 kΩ 上拉到 DVDD 或下拉到 DGND | L1549 |
| 其它 | 未用 DRDY 用弱上拉；不菊花链时 DAISY_IN 直接接 DGND | L1551、L1553 |
| 单极性连接 | AVDD 参考 AVSS，DVDD 参考 DGND；5 V + 3.3 V | L1788 |
| 双极性连接 | ±2.5 V 模拟 + 3.3 V 数字 | L1803 |
| PCB | 最少 2 层；模拟/数字分区、模拟信号从左、数字从右、电源在上下；差分输入跨接电容用 C0G/NPO | L1838、L1842 |
| 应用曲线 | 用 952 kΩ/10.3 kΩ 分压产生 **3.5 µVrms、10 Hz 正弦**输入，可清晰辨识（代表可测的最小颅外 EEG 信号量级） | L1743 |

---

## 11. 与「常见误传」的差异提示（供 LHE7909 对比时避坑）

| 常见误解 | 手册实际值 | 出处 |
|---|---|---|
| 内部基准 = 2.4 V / 4 V | **内部基准 = 4.5 V**（精度 ±0.2 %，漂移 35 ppm/°C） | L273、L658 |
| AVDD 只支持 4.75–5.25 V 单极 | 支持单极 4.75–5.25 V 与 **双极 ±2.5 V**（§11.3） | L247、L1801 |
| CMRR ≈ −110 dB 是典型值 | −110 dB 是 **min**，typ 为 **−120 dB** | L263 |
| 噪声 = 1 µVpp 是最大值 | 1 µVpp 是 **typ**（条件：10 s 数据、0.01–70 Hz、G = 24）；**max = 1.35 µVpp @ 25 °C / 1.6 µVpp 全温** | L263 |
| 有 WCT / 呼吸阻抗测量 | ADS1299 **均无**（WCT、respiration 在手册中未找到；respiration 仅在 GPIO 寄存器描述里残留 ADS1298 的遗留句） | L1469 |
| 有 DNL / SINAD / 噪声密度 | **未找到**；只有 INL = 8 ppm、SNR = 121 dB、THD = −99 dB | L263 |

---

## 关键规格表所在行号索引

| 内容 | 行号 |
|---|---|
| 特性（含 1 µVpp、250 SPS~16 kSPS、CMRR −110 dB、增益表、电源范围） | L5–L35 |
| 应用列表 | L37–L49 |
| 说明（TQFP-64、−40~+85 °C、菊花链） | L51–L57 |
| 器件信息表（封装 10×10 mm） | L64 |
| 目录 | L76–L118 |
| 修订历史 | L120–L183 |
| **Device Comparison（通道数/分辨率/最大采样率）** | **L189** |
| Pin Configuration / Pin Functions 表 | L204、L215 |
| Absolute Maximum Ratings | L223 |
| ESD Ratings | L233 |
| **Recommended Operating Conditions（电源、满量程、VREF、f_CLK、温度）** | **L247** |
| Thermal Information | L253 |
| **Electrical Characteristics 表（噪声/INL/CMRR/PSRR/SNR/THD/偏置放大器）** | **L263**；脚注 L265–L267 |
| **Electrical Characteristics (continued) 表（导联脱落/基准/系统监测/时钟/数字 I/O）** | **L273** |
| **Electrical Characteristics (continued) 表（电源电流/功耗）** | **L281** |
| Timing Requirements: Serial Interface | L290 |
| Switching Characteristics / SPI 时序图 / CPOL=0 CPHA=1 | L299、L304 |
| Typical Characteristics（全为图片，无数字） | L316–L417 |
| Noise Measurements 文字说明（测试条件、ENOB/DR 公式） | L418–L438 |
| **Table 1 噪声（G = 1, 2）** | **L445** |
| **Table 2 噪声（G = 4, 6）** | **L454** |
| **Table 3 噪声（G = 8, 12）** | **L463** |
| **Table 4 噪声（G = 24）** | **L472** |
| Overview | L480–L484 |
| Input Multiplexer / 噪声测试 / 测试信号 / 温度传感器 / 电源测量 | L499–L554 |
| PGA 与增益 / Table 5 增益-带宽 | L599–L616 |
| Input Common-Mode Range（式 4） | L618–L638 |
| Input Differential Dynamic Range（式 5 满量程） | L640–L644 |
| ΔΣ 调制器 | L646–L648 |
| Reference（内部/外部、10 Hz 带宽建议、R1/R2/R3） | L656–L671 |
| Digital Decimation Filter（三阶 sinc） | L681–L703 |
| Clock / Table 6 CLKSEL+CLK_EN | L735–L746 |
| GPIO | L748–L752 |
| BIAS 路由 / BIAS 测量 | L764–L784 |
| Lead-Off Detection（DC / AC / BIAS lead-off） | L787–L852 |
| Bias Drive（式 11、多器件） | L854–L880 |
| Start / Settling Time / Table 7 | L885–L908 |
| Reset / Power-Down / DRDY | L910–L928 |
| Reading Back Data（**216 bits**） | L938–L950 |
| Continuous / Single-Shot 模式、Table 8 | L952–L997 |
| **Data Format（式 8 LSB）、Table 9 理想输出码** | **L1001–L1016** |
| SPI Interface（CS/SCLK/DIN/DOUT、式 9） | L1018–L1055 |
| **Table 10 SPI 命令定义** | **L1067** |
| 多字节命令 t_SDECODE | L1073–L1077 |
| WAKEUP/STANDBY/RESET/START/STOP/RDATAC/SDATAC/RDATA/RREG 说明 | L1079–L1142 |
| **Table 11 寄存器映射总表** | **L1169** |
| CONFIG1（DR[2:0] 数据率） | L1197–L1215 |
| CONFIG2（测试信号） | L1219–L1237 |
| CONFIG3（基准/BIAS） | L1239–L1257 |
| LOFF（导联脱落电流/频率/阈值） | L1259–L1277 |
| CHnSET（增益 / SRB2 / MUX） | L1279–L1297 |
| MISC1（SRB1） | L1471–L1489 |
| CONFIG4（SINGLE_SHOT / PD_LOFF_COMP） | L1511–L1529 |
| Unused Inputs and Outputs | L1539–L1553 |
| Lead-Off / Bias Drive 示例代码 | L1569–L1593 |
| Establishing the Input Common-Mode | L1595–L1606 |
| **Multiple Device Configuration / Cascade / Daisy-Chain / 式 10** | **L1611–L1674** |
| Typical Application（montage、设计说明） | L1676–L1731 |
| **Table 29 EEG 设计指标** | **L1703** |
| Application Curves（3.5 µVrms 测试） | L1733–L1748 |
| Power Supply Recommendations | L1751–L1755 |
| Power-Up Sequencing / Table 30 | L1757–L1784 |
| 单极性 5 V + 3.3 V 连接 | L1786–L1798 |
| **双极性 ±2.5 V + 3.3 V 连接** | **L1801–L1811** |
| Layout Guidelines / Layout Example | L1816–L1846 |
| 器件和文档支持 | L1852–L1910 |
| **PACKAGING INFORMATION（可订购型号）** | **L1916–L1938** |
| Tape and Reel | L1940–L1975 |
| PAG (S-PQFP-G64) 机械图 | L1998–L2054 |

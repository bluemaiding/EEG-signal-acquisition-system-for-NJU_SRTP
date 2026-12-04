# 电极输入接口：烧结 Ag/AgCl、ESD 与阻抗匹配

## 1. 烧结型 Ag/AgCl 湿电极是什么

烧结型（sintered）Ag/AgCl 电极通常以多孔银/氯化银结构提供较大的有效电化学表面积，再配合凝胶或导电膏与皮肤接触。它的价值不是“增益更高”，而是降低极化电势和接触阻抗漂移，使低频 EEG 的电极—皮肤界面更容易重复。烧结结构、氯化层厚度、凝胶配方和机械固定仍会影响结果，不能把“Ag/AgCl”四个字当成统一规格。

**原始依据**：Tallgren 等比较了不同 EEG 电极，指出可重复使用的烧结 Ag/AgCl 电极在慢变化 EEG 记录中表现出较低噪声/较小漂移；DOI 见索引文件。该文是电极材料与结构的原始比较，适合汇报时说明“为什么首版选湿式 Ag/AgCl”。

## 2. 电极类型比较

| 类型 | 优点 | 主要缺点/接口风险 | 本项目定位 |
|---|---|---|---|
| 烧结/多孔 Ag/AgCl 湿电极 | 极化较小，低频稳定性好；接触阻抗易通过凝胶控制；适合建立可重复基线 | 需要涂凝胶和清洁；线缆、凝胶干燥会改变阻抗；不能直接当作一次性医疗耗材规格 | **首版 EEG 基线首选** |
| 一次性 Ag/AgCl 湿电极 | 采购方便、批次和黏胶规格清楚；临床流程成熟 | 一次性耗材成本；长期佩戴易干燥；不同厂商凝胶阻抗差异需实测 | 与烧结电极并列做基线 |
| 盐水/半干式电极 | 减少凝胶量，便携性较好 | 盐水蒸发、接触压力和时间依赖性明显；高阻抗时工频和运动伪迹增大 | 湿式稳定后再比较 |
| 无源干电极（针、爪、微针、金属镀层） | 不用凝胶、佩戴快；可用于头发区 | 头发、压力和位移敏感；通道间阻抗失配明显；长线缆易拾取工频 | 不作为第一版唯一电极 |
| 有源干电极（近电极缓冲器） | 缓冲器把高源阻抗与长线缆隔离；头发区可获得更稳定波形 | 每个电极增加器件、供电和噪声；ESD/EMI 保护更复杂；需要机械固定 | 作为第二阶段便携化方向 |
| 电容/非接触电极 | 可隔衣物或头盔采集，佩戴舒适 | 对运动、屏蔽、输入偏置和环境电场极敏感；必须使用超高输入阻抗前端 | 仅作扩展研究，不替代湿式基线 |

### 已核实的实验数字（只能按原实验条件引用）

- Zhao 等 EMBC 2018 在 10 名受试者中，用 ADS1299 估算 **125 Hz** 电极对阻抗：湿式 Ag/AgCl 约 **17 kΩ**，盐水毛毡 **21 kΩ**，干式 Ag/AgCl **360 kΩ**，银镀层干电极 **250 kΩ**，金合金镀层干电极 **208 kΩ**。这些是该论文的观测均值，不是所有电极的通用额定值。
- 同一研究的 15 Hz SSVEP 检出次数为：湿 Ag/AgCl 5/10、有源金合金 8/9；不同电极的试验次数不完全相同，不能据此做简单材料排名。
- Wang 等 2024 的主动爪形干电极系统为“爪形电极→单位增益有源缓冲→ADS1299→STM32L432→Wi-Fi”：有发区被动干电极约 **122.15 kΩ**，主动缓冲后约 **100 Ω**；论文报告 EEG SNR 高于被动干电极但仍低于湿电极。这个案例说明“有源”解决的是线缆/源阻抗接口问题，不是把金属材料本身变成低阻。

## 3. 输入接口建议

### 3.1 测量、参考和 BIAS/DRL 分工

1. 每个测量通道使用一对差分输入（`INxP/INxN`）。
2. 参考电极接到项目确定的公共参考节点；若采用 ADS1299 的 SRB2/SRB1 方案，必须在寄存器和原理图中明确是“所有通道共参考”还是逐通道参考。
3. BIAS/DRL 电极只承担共模反馈，不应与测量参考电极混为一谈。ADS1299 的 BIAS 放大器由选定通道的共模信息驱动人体，TI 手册将其作为 EEG 典型应用的一部分。
4. 参考和 BIAS 电极也要记录阻抗、位置和固定方式。只比较测量电极、却使用不一致的参考/BIAS，会把系统差异误判为测量电极差异。

### 3.2 ESD 静电防护：芯片等级不等于人体安全

TI ADS1299 OCR 手册 §7.2 给出：

- HBM（ANSI/ESDA/JEDEC JS-001）：±1000 V；
- CDM（JEDEC JESD22-C101）：±500 V。

这是器件 ESD 额定值，不能证明电极连接器、患者电缆或整机达到 IEC 60601-1/IEC 60601-1-2 的患者安全/EMC 要求。TI 绝对最大额定值还说明输入脚内部有电源轨箝位，外部过压时输入电流必须限制在 **10 mA 或以下**（ADS1299 手册 §7.1 注释）。

**建议的保护层级（需实测和安全评估）**：

```text
电极连接器 → 低漏电/低电容 ESD 箝位（靠连接器）
          → 每根输入对称串联限流电阻
          → 对称差分 RC（靠 AFE）
          → ADS1299/LHE7909 INxP/INxN
```

- 串联电阻的首要目的为限制异常电流和隔离电缆电容；P、N 两侧应尽量匹配，避免 CMRR 被保护网络破坏。
- 直接把大电容 TVS 跨接到高阻抗 EEG 输入会增加输入电容、失配和噪声；器件选型至少同时核对漏电流、结电容、箝位电压和 IEC 测试波形。
- BIASOUT 接人体时另设限流与故障路径；不能把 BIAS 放大器的片内 ESD 等级当成患者保护。
- 人体实验前，应由老师按学校伦理和电气安全流程确定隔离、漏电流、单故障和 ESD/EMC 测试，不在本资料中宣称“已合规”。

## 4. 阻抗匹配与差分滤波

### 4.1 为什么“高输入阻抗”仍会被干电极击穿

ADS1299 手册 §10.2.2 给出：关闭导联检测时，通道直流输入阻抗最低约 **1 GΩ**；启用内部导联检测电流时典型约 **500 MΩ**。高输入阻抗降低了电极—前端分压，但不自动消除两侧阻抗不匹配造成的共模转差模。

O'Sullivan 等（2019）在使用 ADS1299 的低成本 EEG 系统中讨论干电极：即使两侧各约 100 kΩ，纯分压衰减仍很小；真正显著的风险是**通道/电极阻抗不匹配导致 CMRR 下降**。因此验收时不应只看“平均阻抗低不低”，还应看两侧差值、随时间变化、50/60 Hz 峰值和运动伪迹。

### 4.2 TI 推荐的输入网络思路

ADS1299 手册 §10.2.2 明确建议：

- 每个输入串联 `R_Filt`，P、N 两侧取相同值；
- 主要用一个跨 `INxP–INxN` 的差分电容 `C_Filt` 形成低通；相比两个分别对地的 RC，差分电容对元件失配更不敏感，CMRR 更容易保持；
- 若高频 EMI 明显，可加小的共模电容；TI 建议共模电容约为差分电容的 **1/10～1/20**，以减少对 CMRR 的影响；
- 截止频率、串阻和电极电容须结合采样率、导联检测激励和人体安全要求仿真/实测，不宜直接照搬某一张网上原理图。

### 4.3 共参考的权衡

TI EEG-FE 用户指南 §8.3–§8.4 用 5 kΩ 输入电阻做了对照：共参考直接接到各通道负端时，输入电阻噪声会进入测量；加 OPA376 缓冲可以减小参考电极总泄漏，但缓冲器自身噪声会增加。用户指南还提醒，多个通道共用参考时，通道输入偏置电流会叠加。因此：

- 首版先用简单、可测的公共参考；
- 若参考电极泄漏或通道数增大，再评估参考缓冲；
- 将“参考缓冲噪声”和“参考电极接触改善”分开做 A/B 测试。

## 5. 建议的接口验收项目

| 项目 | 测试方法 | 通过判据（建议，不是标准限值） |
|---|---|---|
| 输入保护漏电 | 在目标温度下测 P/N 两路漏电和保护器件偏置 | 不造成可见 DC 漂移；P/N 对称 |
| 差分 RC 匹配 | LCR/示波器测两路 R、C，记录误差 | 采用同批同封装器件；把实测值写入 BOM |
| 输入短路噪声 | `CHnSET.MUX=001`，记录 10 s RMS/峰峰值和 50 Hz | 作为板级基线；不要把手册典型值当成实测保证 |
| 电极阻抗 | 记录测试频率、激励电流、P/N 各自阻抗及随时间变化 | 同时检查失配和 50/60 Hz，不只看均值 |
| 导联脱落 | 插拔每根电极，读取 `LOFF_STATP/N` 或数据状态位 | 脱落/接回状态不漏报；导联检测激励不使 EEG 饱和 |
| BIAS 闭环 | 测 BIASOUT、BIASINV 和共模波形 | 不振荡、不超输入范围；故障时有限流 |

## 6. 原始资料

1. Tallgren P, Vanhatalo S, Kaila K, Voipio J. *Evaluation of commercially available electrodes and gels for recording of slow EEG potentials*. **Clinical Neurophysiology**, 2005. DOI: [10.1016/j.clinph.2004.10.001](https://doi.org/10.1016/j.clinph.2004.10.001)；[PubMed](https://pubmed.ncbi.nlm.nih.gov/15792889/)；[论文全文](https://aaltodoc.aalto.fi/bitstreams/c85e2bcb-bcf4-4edd-9329-c6e1487f04b0/download)。烧结 Ag/AgCl 与凝胶的原始比较。
2. Zhao Z, et al. *Signal Quality and Electrode-Skin Impedance Evaluation in the Context of Wearable Electroencephalographic Systems*. **EMBC 2018**, DOI: [10.1109/EMBC.2018.8513457](https://doi.org/10.1109/EMBC.2018.8513457)。本地 OCR：`../1/Signal_Quality_and_Electrode-Skin_Impedance_Evaluation_in_the_Context_of_Wearable_Electroencephalographic_Systems_translated.pdf_by_PaddleOCR-VL-1.6.md`。
3. Wang Y, et al. *Active Claw-Shaped Dry Electrodes for EEG Measurement in Hair Areas*. **Bioengineering**, 2024, 11(3):276. [PMC10968078](https://pmc.ncbi.nlm.nih.gov/articles/PMC10968078/)。
4. O'Sullivan M, et al. *Analysis of a Low-Cost EEG Monitoring System and Dry Electrodes toward Clinical Use in the Neonatal ICU*. **Sensors**, 2019, 19(11):2637. DOI: [10.3390/s19112637](https://doi.org/10.3390/s19112637)；[PMC6603568](https://pmc.ncbi.nlm.nih.gov/articles/PMC6603568)。
5. IFCN–ILAE. *Routine and sleep EEG: minimum recording standards*. [PMC10006292](https://pmc.ncbi.nlm.nih.gov/articles/PMC10006292/)。临床常规湿电极阻抗建议，不能直接作为干电极系统的统一门槛。
6. Texas Instruments. *ADS1299 Low-Noise, 8-Channel, 24-Bit Analog Front-End for Biopotential Measurements*, datasheet。TI 原厂页：[ADS1299](https://www.ti.com/product/ADS1299)；项目内 OCR：`../2/TI ADS1299 数据手册.pdf_by_PaddleOCR-VL-1.6.md`，重点为 §7.1、§7.2、§10.1.2、§10.2.2、§12。
7. Texas Instruments. *EEG Front-End Performance Demonstration Kit User's Guide*, SLAU443B。原厂指南：[SLAU443B](https://www.ti.com/lit/ug/slau443b/slau443b.pdf)；项目内 OCR：`../1/TI ADS1299 EEG应用.pdf_by_PaddleOCR-VL-1.6.md`。

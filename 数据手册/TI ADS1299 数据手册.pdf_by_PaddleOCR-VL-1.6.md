# ADS1299-x 适用于 EEG 和生物电势测量的低噪声 4 通道、6 通道、8 通道、24 位模数转换器

## 1 特性

多达8个低噪声可编程增益放大器(PGA)和8个高分辨率同步采样模数转换器(ADC)

• 输入参考噪声：1 μV_{pp}（带宽为 70Hz）

• 输入偏置电流：300pA

数据速率：250每秒采样率(SPS)至16每秒千次采样(kSPS)

共模抑制比(CMRR): -110dB

可编程增益：1，2，4，6，8，12 或者 24

单极或者双极电源：

– 模拟：4.75V 至 5.25V

– 数字：1.8V 至 3.6V

内置偏置驱动放大器，持续断线检测，测试信号

内置振荡器

内部或者外部基准

灵活的省电、待机模式

与ADS129x引脚兼容

兼容串行外设接口(SPI)的串行接口

- 工作温度范围：-40℃ 至 +85℃

## 2 应用

医疗器械，包括：

– 脑电图（EEG）研究

- 胎儿心电图 (ECG)

– 睡眠研究监视器

- 双谱指数 (BIS)

– 诱发音频电位 (EAP)

## 3 说明

ADS1299-4、ADS1299-6 和 ADS1299 器件是一系列四通道、六通道和八通道低噪声、24 位同步采样  $ \Delta $-Σ 模数转换器(ADC)系列产品。该系列内置可编程增益放大器 (PGA)、内部基准以及板载振荡器。ADS1299-x 具备颅外脑电图 (EEG) 和心电图 (ECG) 应用所需的全部常用功能。凭借高集成度和出色性能，ADS1299-x 能够以大幅缩小的尺寸、显著降低的功耗和整体成本构建可扩展的医疗仪器系统。

ADS1299-x 在每条通道中配有一个灵活的输入多路复用器，该复用器可与内部生成的信号独立相连，完成测试、温度和导联断开检测。此外，可选择输入通道的任一配置生成患者偏置输出信号。提供可选 SRB 引脚，旨在将公共信号路由至参考蒙太奇配置的多路输入。ADS1299-x 以 250SPS 至 16kSPS 的数据传输速率运行。可通过激励电流阱/电流源在器件内部实现导联断开检测。

可在通道较多的系统中采用菊花链配置串联多个ADS1299-4、ADS1299-6或ADS1299器件。ADS1299-x采用TQFP-64封装，工作温度介于 $ -40^{\circ}C $至 $ +85^{\circ}C $之间。

<div style="text-align: center;"><div style="text-align: center;">器件信息 $ ^{(1)} $</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>器件型号</td><td style='text-align: center; word-wrap: break-word;'>封装</td><td style='text-align: center; word-wrap: break-word;'>封装尺寸（标称值）</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-x</td><td style='text-align: center; word-wrap: break-word;'>TQFP(64)</td><td style='text-align: center; word-wrap: break-word;'>10.00mm  $ \times $ 10.00mm</td></tr></table>

(1) 要了解所有可用封装，请参见数据表末尾的可订购产品附录。

<div style="text-align: center;"><div style="text-align: center;">方框图</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//99b742f1-aa78-4932-a426-157c11e9ac54/markdown_0/imgs/img_in_image_box_634_765_1121_1213.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A49Z%2F-1%2F%2F6d5bc32fd06b0721fe3f0a7a123e2a8a8b6dfc104a44fea00b08fd62220628cd" alt="Image" width="39%" /></div>


## 目录

1 特性.....1    
2 应用.....1    
3 说明.....1    
4 修订历史记录.....2    
5 Device Comparison.....5    
6 Pin Configuration and Functions.....5    
7 Specifications.....7    
7.1 Absolute Maximum Ratings.....7    
7.2 ESD Ratings.....7    
7.3 Recommended Operating Conditions.....8    
7.4 Thermal Information.....8    
7.5 Electrical Characteristics.....9    
7.6 Timing Requirements: Serial Interface.....12    
7.7 Switching Characteristics: Serial Interface.....12    
7.8 Typical Characteristics.....13    
8 Parametric Measurement Information.....16    
8.1 Noise Measurements.....16    
9 Detailed Description.....18    
9.1 Overview.....18    
9.2 Functional Block Diagram.....19    
9.3 Feature Description.....20    
9.4 Device Functional Modes.....34    
9.5 Programming.....38    
9.6 Register Maps.....44    
10 Applications and Implementation.....61    
10.1 Application Information.....61    
10.2 Typical Application.....66    
11 Power Supply Recommendations.....70    
11.1 Power-Up Sequencing.....70    
11.2 Connecting the Device to Unipolar (5 V and 3.3 V) Supplies.....70    
11.3 Connecting the Device to Bipolar (±2.5 V and 3.3 V) Supplies.....71    
12 Layout.....72    
12.1 Layout Guidelines.....72    
12.2 Layout Example.....72    
13 器件和文档支持.....74    
13.1 文档支持.....74    
13.2 相关链接.....74    
13.3 接收文档更新通知.....74    
13.4 社区资源.....74    
13.5 商标.....74    
13.6 静电放电警告.....74    
13.7 Glossary.....74    
14 机械、封装和可订购信息.....75

## 4 修订历史记录

注：之前版本的页码可能与当前版本有所不同。

Changes from Revision B (October 2010) to Revision C    
    
- Changed Maximum Junction parameter name to Junction in Absolute Maximum Ratings table ..... 7    
- Changed Recommended Operating Conditions table: changed free-air to ambient in conditions statement, changed specifications of Input voltage parameter, and added  $ V_{CM} $ and  $ f_{CLK} $ symbols ..... 8    
- Changed conditions statement of Electrical Characteristics table: added  $ T_{A} $ to temperature conditions, moved DVDD condition to after AVDD – AVSS condition ..... 9    
- Changed Input bias current parameter test conditions from input to InxP and INxN ..... 9    
- Changed Drift parameter unit from ppm to ppm/°C and changed Internal clock accuracy parameter test conditions from  $ -40^{\circ}C \leq T_{A} \leq +85^{\circ}C $ to  $ T_{A} = -40^{\circ}C $ to  $ +85^{\circ}C $ in Electrical Characteristics table ..... 10    
- Changed  $ I_{AVDD} $ and  $ I_{DVDD} $ parameters [deleted (normal mode) from parameter names and added Normal mode to test conditions], and deleted Quiescent from Power dissipation parameter name in Electrical Characteristics table ..... 11    
- Changed free-air to ambient in conditions statement of Timing Requirements: Serial Interface table ..... 12    
- Changed Analog Input section ..... 22    
- Changed Table 9 cross-reference to Table 7 in Settling Time section ..... 34    
- Changed Ideal Output Code versus Input Signal table: changed all  $ V_{REF} $ in first column to FS in and deleted footnote 1 ..... 38    
- Changed reset settings of bits 4 and 3 in bit register of CONFIG1 register ..... 46    
- Changed reset value settings of bits 7 to 5 in CONFIG2 register: split cells apart ..... 47    
- Changed reset value settings of bits 6 to 5 in CONFIG3 register: split cells apart ..... 48    
- Changed AVDD – AVSS to AVDD + AVSS in description of bit 3 in Configuration Register 3 Field Descriptions ..... 48    
- Changed Lead-Off Control Register Field Descriptions table: changed 01 bit setting of bits 3:2 to 24 nA from 12 nA changed description of bits 1:0 ..... 49    
- Changed Unused Inputs and Outputs section: added  $ \overline{DRDY} $ description, deleted statement of not floating unused digital inputs ..... 61

### 修订历史记录(接下页)

Deleted second Layout Guidelines sub-section from Layout section ..... 72

已添加 ESD 额定值表，特性描述部分，器件功能模式，应用和实施部分，电源相关建议部分，布局部分，器件和文档支持部分以及机械、封装和可订购信息部分.....1    
已添加 ADS1299-4 和 ADS1299-6 至文档.....1    
已添加 .....1    
已删除 低功耗 特性要点.....1    
已更改 颅外脑电图 (EEG) (位于应用和说明部分.....1    
已删除 最后一个应用要点.....1    
已更改 说明部分：已添加有关 SRB 引脚的句子，已更改第二段的最后一句.....1    
已更改 通篇文档中的 ADS1299 系列器件至 ADS1299-x.....1    
已更改 框图：已添加虚线框.....1    
Changed specifications for Lead-Off Detect, Frequency parameter of Electrical Characteristics table.....10    
Added specifications for ADS1299-4 and ADS1299-6 in Supply Current (Bias Turned Off) and Power Dissipation (Analog Supply = 5 V, Bias Amplifiers Turned Off) sections of Electrical Characteristics table.....11    
Changed Noise Measurements section.....16    
Changed Functional Block Diagram to show channels 5-8 not covered in ADS1299-4 and channels 7-8 not covered in ADS1299-6.....19    
Changed INxP and INxN pins in Figure 18.....20    
Changed Figure 23: changed PgaP, PgaN to PGAp, PGAn.....23    
Changed Input Common-Mode Range section: changed input common-mode range description.....23    
Changed differential input voltage range in the Input Differential Dynamic Range section.....24    
Changed Figure 34: MUX8[2:0] = 010 on IN8N, and BIAS_MEAS = 1 on BIASIN.....29    
Changed first sentence of second paragraph in Lead-Off Detection section.....30    
Changed AC Lead-Off (One Time or Periodic) section.....31    
Changed Bias Lead-Off section.....32    
Changed title of Figure 38 and power-down description in Bias Drive (DC Bias Circuit) section.....33    
Changed START Opcode to START in Figure 39.....34    
Changed Reset (RESET) section for clarity.....35    
Changed title, first paragraph, START Opcode and STOP Opcode to START and STOP (Figure 42), and STOP Opcode to STOP Command (Figure 43) in Continuous Conversion Mode section.....36    
Added last sentence to Data Input (DIN) section.....39    
Added cross-reference to the Sending Multi-Byte Commands section in RDATAC: Read Data Continuous section.....41    
Changed RDATAC Opcode to RDATAC in Figure 46.....41    
Changed RDATA Opcode to RDATA in Figure 46.....42    
Changed description of SCLK rate restrictions, OPCODE 1 and OPCODE 2 to BYTE 1 and BYTE 2 in Figure 48 of RREG: Read From Register section.....43    
Changed footnotes 1 and 2 and added more cross-references to footnotes in rows 0Dh to 11h in Table 11.....44    
Changed register description and description of bit 5 in MISC1: Miscellaneous 1 Register section.....59    
Changed output names in Figure 68 from RA, LA, and RL to Electrode 1, Electrode 2, and BIAS Electrode, respectively.....63    
Changed Power-Up Sequencing section.....70

Changes from Original (July 2012) to Revision A Page    
已更改 器件系列和订购信息表的产品栏 1

## 5 Device Comparison



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>PRODUCT</td><td style='text-align: center; word-wrap: break-word;'>PACKAGE OPTIONS</td><td style='text-align: center; word-wrap: break-word;'>OPERATING TEMPERATURE RANGE</td><td style='text-align: center; word-wrap: break-word;'>CHANNELS</td><td style='text-align: center; word-wrap: break-word;'>ADC RESOLUTION</td><td style='text-align: center; word-wrap: break-word;'>MAXIMUM SAMPLING RATE</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-4</td><td style='text-align: center; word-wrap: break-word;'>TQFP-64</td><td style='text-align: center; word-wrap: break-word;'>-40°C to +85°C</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>24</td><td style='text-align: center; word-wrap: break-word;'>16 kSPS</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-6</td><td style='text-align: center; word-wrap: break-word;'>TQFP-64</td><td style='text-align: center; word-wrap: break-word;'>-40°C to +85°C</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>24</td><td style='text-align: center; word-wrap: break-word;'>16 kSPS</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299</td><td style='text-align: center; word-wrap: break-word;'>TQFP-64</td><td style='text-align: center; word-wrap: break-word;'>-40°C to +85°C</td><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>24</td><td style='text-align: center; word-wrap: break-word;'>16 kSPS</td></tr></table>

## 6 Pin Configuration and Functions

<div style="text-align: center;"><div style="text-align: center;">PAG Package 64-Pin TQFP Top View</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//fe5cd171-720b-4262-a830-1ba493ecb1d0/markdown_1/imgs/img_in_chart_box_253_492_968_1233.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A52Z%2F-1%2F%2Fc450c72f1ac0ba62a6cdf664cc001961dc29635b772474b8ebabb7ee2704c757" alt="Image" width="58%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Pin Functions</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td colspan="5">PIN</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>NAME</td><td style='text-align: center; word-wrap: break-word;'>NO.</td><td style='text-align: center; word-wrap: break-word;'>TYPE</td><td colspan="2">DESCRIPTION</td></tr><tr><td rowspan="2">AVDD</td><td style='text-align: center; word-wrap: break-word;'>19, 21, 22, 56, 59</td><td style='text-align: center; word-wrap: break-word;'>Supply</td><td colspan="2">Analog supply. Connect a  $ 1-\mu F $ capacitor to AVSS.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>59</td><td style='text-align: center; word-wrap: break-word;'>Supply</td><td colspan="2">Charge pump analog supply. Connect a  $ 1-\mu F $ capacitor to AVSS, pin 58.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>AVDD1</td><td style='text-align: center; word-wrap: break-word;'>54</td><td style='text-align: center; word-wrap: break-word;'>Supply</td><td colspan="2">Analog supply. Connect a  $ 1-\mu F $ capacitor to AVSS1.</td></tr><tr><td rowspan="2">AVSS</td><td style='text-align: center; word-wrap: break-word;'>20, 23, 32, 57</td><td style='text-align: center; word-wrap: break-word;'>Supply</td><td colspan="2">Analog ground</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>58</td><td style='text-align: center; word-wrap: break-word;'>Supply</td><td colspan="2">Analog ground for charge pump</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>AVSS1</td><td style='text-align: center; word-wrap: break-word;'>53</td><td style='text-align: center; word-wrap: break-word;'>Supply</td><td colspan="2">Analog ground</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>BIASIN</td><td style='text-align: center; word-wrap: break-word;'>62</td><td style='text-align: center; word-wrap: break-word;'>Analog input</td><td colspan="2">Bias drive input to MUX</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>BIASINV</td><td style='text-align: center; word-wrap: break-word;'>61</td><td style='text-align: center; word-wrap: break-word;'>Analog input/output</td><td colspan="2">Bias drive inverting input</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>BIASOUT</td><td style='text-align: center; word-wrap: break-word;'>63</td><td style='text-align: center; word-wrap: break-word;'>Analog output</td><td colspan="2">Bias drive output</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>BIASREF</td><td style='text-align: center; word-wrap: break-word;'>60</td><td style='text-align: center; word-wrap: break-word;'>Analog input</td><td colspan="2">Bias drive noninverting input</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>CS</td><td style='text-align: center; word-wrap: break-word;'>39</td><td style='text-align: center; word-wrap: break-word;'>Digital input</td><td colspan="2">Chip select, active low</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>CLK</td><td style='text-align: center; word-wrap: break-word;'>37</td><td style='text-align: center; word-wrap: break-word;'>Digital input</td><td colspan="2">Master clock input</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>CLKSEL</td><td style='text-align: center; word-wrap: break-word;'>52</td><td style='text-align: center; word-wrap: break-word;'>Digital input</td><td colspan="2">Master clock select $ ^{(1)} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>DAISY_IN</td><td style='text-align: center; word-wrap: break-word;'>41</td><td style='text-align: center; word-wrap: break-word;'>Digital input</td><td colspan="2">Daisy-chain input</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>DGND</td><td style='text-align: center; word-wrap: break-word;'>33, 49, 51</td><td style='text-align: center; word-wrap: break-word;'>Supply</td><td colspan="2">Digital ground</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>DIN</td><td style='text-align: center; word-wrap: break-word;'>34</td><td style='text-align: center; word-wrap: break-word;'>Digital input</td><td colspan="2">Serial data input</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>DOUT</td><td style='text-align: center; word-wrap: break-word;'>43</td><td style='text-align: center; word-wrap: break-word;'>Digital output</td><td colspan="2">Serial data output</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>DRDY</td><td style='text-align: center; word-wrap: break-word;'>47</td><td style='text-align: center; word-wrap: break-word;'>Digital output</td><td colspan="2">Data ready, active low</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>DVDD</td><td style='text-align: center; word-wrap: break-word;'>48, 50</td><td style='text-align: center; word-wrap: break-word;'>Supply</td><td colspan="2">Digital power supply. Connect a  $ 1-\mu F $ capacitor to DGND.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>GPIO1</td><td style='text-align: center; word-wrap: break-word;'>42</td><td style='text-align: center; word-wrap: break-word;'>Digital input/output</td><td colspan="2">General-purpose input/output pin 1. Connect to DGND with a  $ \geq 10\text{-}k\Omega $ resistor if unused.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>GPIO2</td><td style='text-align: center; word-wrap: break-word;'>44</td><td style='text-align: center; word-wrap: break-word;'>Digital input/output</td><td colspan="2">General-purpose input/output pin 2. Connect to DGND with a  $ \geq 10\text{-}k\Omega $ resistor if unused.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>GPIO3</td><td style='text-align: center; word-wrap: break-word;'>45</td><td style='text-align: center; word-wrap: break-word;'>Digital input/output</td><td colspan="2">General-purpose input/output pin 3. Connect to DGND with a  $ \geq 10\text{-}k\Omega $ resistor if unused.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>GPIO4</td><td style='text-align: center; word-wrap: break-word;'>46</td><td style='text-align: center; word-wrap: break-word;'>Digital input/output</td><td colspan="2">General-purpose input/output pin 4. Connect to DGND with a  $ \geq 10\text{-}k\Omega $ resistor if unused.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>IN1N</td><td style='text-align: center; word-wrap: break-word;'>15</td><td style='text-align: center; word-wrap: break-word;'>Analog input</td><td colspan="2">Differential analog negative input 1 $ ^{(2)} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>IN1P</td><td style='text-align: center; word-wrap: break-word;'>16</td><td style='text-align: center; word-wrap: break-word;'>Analog input</td><td colspan="2">Differential analog positive input 1 $ ^{(2)} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>IN2N</td><td style='text-align: center; word-wrap: break-word;'>13</td><td style='text-align: center; word-wrap: break-word;'>Analog input</td><td colspan="2">Differential analog negative input 2 $ ^{(2)} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>IN2P</td><td style='text-align: center; word-wrap: break-word;'>14</td><td style='text-align: center; word-wrap: break-word;'>Analog input</td><td colspan="2">Differential analog positive input 2 $ ^{(2)} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>IN3N</td><td style='text-align: center; word-wrap: break-word;'>11</td><td style='text-align: center; word-wrap: break-word;'>Analog input</td><td colspan="2">Differential analog negative input 3 $ ^{(2)} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>IN3P</td><td style='text-align: center; word-wrap: break-word;'>12</td><td style='text-align: center; word-wrap: break-word;'>Analog input</td><td colspan="2">Differential analog positive input 3 $ ^{(2)} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>IN4N</td><td style='text-align: center; word-wrap: break-word;'>9</td><td style='text-align: center; word-wrap: break-word;'>Analog input</td><td colspan="2">Differential analog negative input 4 $ ^{(2)} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>IN4P</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'>Analog input</td><td colspan="2">Differential analog positive input 4 $ ^{(2)} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>IN5N</td><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>Analog input</td><td colspan="2">Differential analog negative input 5 $ ^{(2)} $ (ADS1299-6 and ADS1299 only)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>IN5P</td><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>Analog input</td><td colspan="2">Differential analog positive input 5 $ ^{(2)} $ (ADS1299-6 and ADS1299 only)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>IN6N</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>Analog input</td><td colspan="2">Differential analog negative input 6 $ ^{(2)} $ (ADS1299-6 and ADS1299 only)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>IN6P</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>Analog input</td><td colspan="2">Differential analog positive input 6 $ ^{(2)} $ (ADS1299-6 and ADS1299 only)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>IN7N</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>Analog input</td><td colspan="2">Differential analog negative input 7 $ ^{(2)} $ (ADS1299 only)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>IN7P</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>Analog input</td><td colspan="2">Differential analog positive input 7 $ ^{(2)} $ (ADS1299 only)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>IN8N</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>Analog input</td><td colspan="2">Differential analog negative input 8 $ ^{(2)} $ (ADS1299 only)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>IN8P</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>Analog input</td><td colspan="2">Differential analog positive input 8 $ ^{(2)} $ (ADS1299 only)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>NC</td><td style='text-align: center; word-wrap: break-word;'>27, 29</td><td style='text-align: center; word-wrap: break-word;'>—</td><td colspan="2">No connection, leave as open circuit</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Reserved</td><td style='text-align: center; word-wrap: break-word;'>64</td><td style='text-align: center; word-wrap: break-word;'>Analog output</td><td colspan="2">Reserved for future use, leave as open circuit</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>RESET</td><td style='text-align: center; word-wrap: break-word;'>36</td><td style='text-align: center; word-wrap: break-word;'>Digital input</td><td colspan="2">System reset, active low</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>RESV1</td><td style='text-align: center; word-wrap: break-word;'>31</td><td style='text-align: center; word-wrap: break-word;'>Digital input</td><td colspan="2">Reserved for future use, connect directly to DGND</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>SCLK</td><td style='text-align: center; word-wrap: break-word;'>40</td><td style='text-align: center; word-wrap: break-word;'>Digital input</td><td colspan="2">Serial clock input</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>SRB1</td><td style='text-align: center; word-wrap: break-word;'>17</td><td style='text-align: center; word-wrap: break-word;'>Analog input/output</td><td colspan="2">Patient stimulus, reference, and bias signal 1</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>SRB2</td><td style='text-align: center; word-wrap: break-word;'>18</td><td style='text-align: center; word-wrap: break-word;'>Analog input/output</td><td colspan="2">Patient stimulus, reference, and bias signal 2</td></tr></table>

(1) Set the two-state mode setting pins high to DVDD or low to DGND through  $ \geq 10 $-k $ \Omega $ resistors.

(2) Connect unused analog inputs directly to AVDD.

<div style="text-align: center;"><div style="text-align: center;">Pin Functions (continued)</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td colspan="2">PIN</td><td rowspan="2">TYPE</td><td rowspan="2">DESCRIPTION</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>NAME</td><td style='text-align: center; word-wrap: break-word;'>NO.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>START</td><td style='text-align: center; word-wrap: break-word;'>38</td><td style='text-align: center; word-wrap: break-word;'>Digital input</td><td style='text-align: center; word-wrap: break-word;'>Synchronization signal to start or restart a conversion</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>PWDN</td><td style='text-align: center; word-wrap: break-word;'>35</td><td style='text-align: center; word-wrap: break-word;'>Digital input</td><td style='text-align: center; word-wrap: break-word;'>Power-down, active low</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>VCAP1</td><td style='text-align: center; word-wrap: break-word;'>28</td><td style='text-align: center; word-wrap: break-word;'>Analog output</td><td style='text-align: center; word-wrap: break-word;'>Analog bypass capacitor pin. Connect a 100-μF capacitor to AVSS.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>VCAP2</td><td style='text-align: center; word-wrap: break-word;'>30</td><td style='text-align: center; word-wrap: break-word;'>Analog output</td><td style='text-align: center; word-wrap: break-word;'>Analog bypass capacitor pin. Connect a 1-μF capacitor to AVSS.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>VCAP3</td><td style='text-align: center; word-wrap: break-word;'>55</td><td style='text-align: center; word-wrap: break-word;'>Analog output</td><td style='text-align: center; word-wrap: break-word;'>Analog bypass capacitor pin. Connect a parallel combination of 1-μF and 0.1-μF capacitors to AVSS.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>VCAP4</td><td style='text-align: center; word-wrap: break-word;'>26</td><td style='text-align: center; word-wrap: break-word;'>Analog output</td><td style='text-align: center; word-wrap: break-word;'>Analog bypass capacitor pin. Connect a 1-μF capacitor to AVSS.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>VREFN</td><td style='text-align: center; word-wrap: break-word;'>25</td><td style='text-align: center; word-wrap: break-word;'>Analog input</td><td style='text-align: center; word-wrap: break-word;'>Negative analog reference voltage.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>VREFP</td><td style='text-align: center; word-wrap: break-word;'>24</td><td style='text-align: center; word-wrap: break-word;'>Analog input/output</td><td style='text-align: center; word-wrap: break-word;'>Positive analog reference voltage. Connect a minimum 10-μF capacitor to VREFN.</td></tr></table>

## 7 Specifications

### 7.1 Absolute Maximum Ratings $ ^{(1)} $



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td colspan="2"></td><td style='text-align: center; word-wrap: break-word;'>MIN</td><td style='text-align: center; word-wrap: break-word;'>MAX</td><td style='text-align: center; word-wrap: break-word;'>UNIT</td></tr><tr><td rowspan="7">Voltage</td><td style='text-align: center; word-wrap: break-word;'>AVDD to AVSS</td><td style='text-align: center; word-wrap: break-word;'>-0.3</td><td style='text-align: center; word-wrap: break-word;'>5.5</td><td rowspan="7">V</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>DVDD to DGND</td><td style='text-align: center; word-wrap: break-word;'>-0.3</td><td style='text-align: center; word-wrap: break-word;'>3.9</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>AVSS to DGND</td><td style='text-align: center; word-wrap: break-word;'>-3</td><td style='text-align: center; word-wrap: break-word;'>0.2</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>VREFP to AVSS</td><td style='text-align: center; word-wrap: break-word;'>-0.3</td><td style='text-align: center; word-wrap: break-word;'>AVDD + 0.3</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>VREFN to AVSS</td><td style='text-align: center; word-wrap: break-word;'>-0.3</td><td style='text-align: center; word-wrap: break-word;'>AVDD + 0.3</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Analog input</td><td style='text-align: center; word-wrap: break-word;'>AVSS - 0.3</td><td style='text-align: center; word-wrap: break-word;'>AVDD + 0.3</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Digital input</td><td style='text-align: center; word-wrap: break-word;'>DGND - 0.3</td><td style='text-align: center; word-wrap: break-word;'>DVDD + 0.3</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Current</td><td style='text-align: center; word-wrap: break-word;'>Input, continuous, any pin except power supply pins $ ^{(2)} $</td><td style='text-align: center; word-wrap: break-word;'>-10</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'>mA</td></tr><tr><td rowspan="2">Temperature</td><td style='text-align: center; word-wrap: break-word;'>Junction,  $ T_J $</td><td colspan="2">150</td><td rowspan="2">°C</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Storage,  $ T_{stg} $</td><td style='text-align: center; word-wrap: break-word;'>-60</td><td style='text-align: center; word-wrap: break-word;'>150</td></tr></table>

(1) Stresses beyond those listed under Absolute Maximum Ratings may cause permanent damage to the device. These are stress ratings only, which do not imply functional operation of the device at these or any other conditions beyond those indicated under Recommended Operating Conditions. Exposure to absolute-maximum-rated conditions for extended periods may affect device reliability.

(2) Input pins are diode-clamped to the power-supply rails. Limit the input current to 10 mA or less if the analog input voltage exceeds AVDD + 0.3 V or is less than AVSS - 0.3 V, or if the digital input voltage exceeds DVDD + 0.3 V or is less than DGND - 0.3 V.

### 7.2 ESD Ratings



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td colspan="3"></td><td style='text-align: center; word-wrap: break-word;'>VALUE</td><td style='text-align: center; word-wrap: break-word;'>UNIT</td></tr><tr><td rowspan="2">$ V_{(ESD)} $</td><td rowspan="2">Electrostatic discharge</td><td style='text-align: center; word-wrap: break-word;'>Human-body model (HBM), per ANSI/ESDA/JEDEC JS-001 $ ^{(1)} $</td><td style='text-align: center; word-wrap: break-word;'>$ \pm 1000 $</td><td rowspan="2">V</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Charged-device model (CDM), per JEDEC specification JESD22-C101 $ ^{(2)} $</td><td style='text-align: center; word-wrap: break-word;'>$ \pm 500 $</td></tr></table>

(1) JEDEC document JEP155 states that 500-V HBM allows safe manufacturing with a standard ESD control process.

(2) JEDEC document JEP157 states that 250-V CDM allows safe manufacturing with a standard ESD control process.

<div style="text-align: center;"><div style="text-align: center;">7.3 Recommended Operating Conditions</div> </div>


<div style="text-align: center;"><div style="text-align: center;">over operating ambient temperature range (unless otherwise noted)</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td colspan="2"></td><td style='text-align: center; word-wrap: break-word;'>MIN</td><td style='text-align: center; word-wrap: break-word;'>NOM</td><td style='text-align: center; word-wrap: break-word;'>MAX</td><td style='text-align: center; word-wrap: break-word;'>UNIT</td></tr><tr><td colspan="6">POWER SUPPLY</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Analog power supply</td><td style='text-align: center; word-wrap: break-word;'>AVDD to AVSS</td><td style='text-align: center; word-wrap: break-word;'>4.75</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>5.25</td><td style='text-align: center; word-wrap: break-word;'>V</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Digital power supply</td><td style='text-align: center; word-wrap: break-word;'>DVDD to DGND</td><td style='text-align: center; word-wrap: break-word;'>1.8</td><td style='text-align: center; word-wrap: break-word;'>1.8</td><td style='text-align: center; word-wrap: break-word;'>3.6</td><td style='text-align: center; word-wrap: break-word;'>V</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Analog to Digital supply</td><td style='text-align: center; word-wrap: break-word;'>AVDD – DVDD</td><td style='text-align: center; word-wrap: break-word;'>-2.1</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>3.6</td><td style='text-align: center; word-wrap: break-word;'>V</td></tr><tr><td colspan="6">ANALOG INPUTS</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Full-scale differential input voltage</td><td style='text-align: center; word-wrap: break-word;'>$ V_{INxP} - V_{INxN} $</td><td colspan="3">$ \pm V_{REF} / gain $</td><td style='text-align: center; word-wrap: break-word;'>V</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ V_{CM} $ Input common-mode range</td><td style='text-align: center; word-wrap: break-word;'>$ (V_{INxP} + V_{INxN}) / 2 $</td><td colspan="3">See the Input Common-Mode Range subsection of the PGA Settings and Input Range section</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td colspan="6">VOLTAGE REFERENCE INPUTS</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ V_{REF} $ Reference input voltage</td><td style='text-align: center; word-wrap: break-word;'>$ V_{REF} = (V_{VREFP} - V_{VREFN}) $</td><td colspan="3">4.5</td><td style='text-align: center; word-wrap: break-word;'>V</td></tr><tr><td colspan="2">VREFN Negative input</td><td colspan="3">AVSS</td><td style='text-align: center; word-wrap: break-word;'>V</td></tr><tr><td colspan="2">VREFP Positive input</td><td colspan="3">AVSS + 4.5</td><td style='text-align: center; word-wrap: break-word;'>V</td></tr><tr><td colspan="6">CLOCK INPUT</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ f_{CLK} $ External clock input frequency</td><td style='text-align: center; word-wrap: break-word;'>CLKSEL pin = 0</td><td style='text-align: center; word-wrap: break-word;'>1.5</td><td style='text-align: center; word-wrap: break-word;'>2.048</td><td style='text-align: center; word-wrap: break-word;'>2.25</td><td style='text-align: center; word-wrap: break-word;'>MHz</td></tr><tr><td colspan="6">DIGITAL INPUTS</td></tr><tr><td colspan="2">Input voltage</td><td style='text-align: center; word-wrap: break-word;'>DGND – 0.1</td><td colspan="2">DVDD + 0.1</td><td style='text-align: center; word-wrap: break-word;'>V</td></tr><tr><td colspan="6">TEMPERATURE RANGE</td></tr><tr><td colspan="2">$ T_{A} $ Operating temperature range</td><td style='text-align: center; word-wrap: break-word;'>-40</td><td colspan="2">85</td><td style='text-align: center; word-wrap: break-word;'>°C</td></tr></table>

### 7.4 Thermal Information



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td rowspan="3" colspan="2">THERMAL METRIC $ ^{(1)} $</td><td style='text-align: center; word-wrap: break-word;'>ADS1299-4, ADS1299-6, ADS1299</td><td rowspan="3">UNIT</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>PAG (TQFP)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>64 PINS</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ R_{\theta JA} $</td><td style='text-align: center; word-wrap: break-word;'>Junction-to-ambient thermal resistance</td><td style='text-align: center; word-wrap: break-word;'>46.2</td><td style='text-align: center; word-wrap: break-word;'>°C/W</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ R_{\theta JC(top)} $</td><td style='text-align: center; word-wrap: break-word;'>Junction-to-case (top) thermal resistance</td><td style='text-align: center; word-wrap: break-word;'>5.8</td><td style='text-align: center; word-wrap: break-word;'>°C/W</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ R_{\theta JB} $</td><td style='text-align: center; word-wrap: break-word;'>Junction-to-board thermal resistance</td><td style='text-align: center; word-wrap: break-word;'>19.6</td><td style='text-align: center; word-wrap: break-word;'>°C/W</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ \psi_{JT} $</td><td style='text-align: center; word-wrap: break-word;'>Junction-to-top characterization parameter</td><td style='text-align: center; word-wrap: break-word;'>0.2</td><td style='text-align: center; word-wrap: break-word;'>°C/W</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ \psi_{JB} $</td><td style='text-align: center; word-wrap: break-word;'>Junction-to-board characterization parameter</td><td style='text-align: center; word-wrap: break-word;'>19.2</td><td style='text-align: center; word-wrap: break-word;'>°C/W</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ R_{\theta JC(bot)} $</td><td style='text-align: center; word-wrap: break-word;'>Junction-to-case (bottom) thermal resistance</td><td style='text-align: center; word-wrap: break-word;'>n/a</td><td style='text-align: center; word-wrap: break-word;'>°C/W</td></tr></table>

(1) For more information about traditional and new thermal metrics, see the Semiconductor and IC Package Thermal Metrics application report.

### 7.5 Electrical Characteristics

Minimum and maximum specifications apply from  $ T_A = -40^\circ\text{C} $ to 85°C. Typical specifications are at  $ T_A = +25^\circ\text{C} $. All specifications are at AVDD - AVSS = 5 V, DVDD = 3.3 V,  $ V_{REF} = 4.5\text{ V} $, external  $ f_{CLK} = 2.048\text{ MHz} $, data rate = 250 SPS, and gain = 12 (unless otherwise noted)



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>PARAMETER</td><td style='text-align: center; word-wrap: break-word;'>TEST CONDITIONS</td><td style='text-align: center; word-wrap: break-word;'>MIN</td><td style='text-align: center; word-wrap: break-word;'>TYP</td><td style='text-align: center; word-wrap: break-word;'>MAX</td><td style='text-align: center; word-wrap: break-word;'>UNIT</td></tr><tr><td colspan="6">ANALOG INPUTS</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Input capacitance</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>20</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>pF</td></tr><tr><td rowspan="2">Input bias current</td><td style='text-align: center; word-wrap: break-word;'>$ T_A = +25°C $, InxP and INxN = 2.5 V</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>$ \pm 300 $</td><td style='text-align: center; word-wrap: break-word;'></td><td rowspan="2">pA</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ T_A = -40°C $ to +85°C, InxP and INxN = 2.5 V</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>$ \pm 300 $</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td rowspan="2">DC input impedance</td><td style='text-align: center; word-wrap: break-word;'>No lead-off</td><td style='text-align: center; word-wrap: break-word;'>1000</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td><td rowspan="2">M $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Current source lead-off detection ( $ I_{LEADOFF} = 6 $ nA)</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>500</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td colspan="6">PGA PERFORMANCE</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Gain settings</td><td style='text-align: center; word-wrap: break-word;'></td><td colspan="3">1, 2, 4, 6, 8, 12, 24</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>BW Bandwidth</td><td style='text-align: center; word-wrap: break-word;'></td><td colspan="3">See Table 5</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td colspan="6">ADC PERFORMANCE</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Resolution</td><td style='text-align: center; word-wrap: break-word;'></td><td colspan="3">24</td><td style='text-align: center; word-wrap: break-word;'>Bits</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>DR Data rate</td><td style='text-align: center; word-wrap: break-word;'>$ f_{CLK} = 2.048 $ MHz</td><td colspan="2">250</td><td style='text-align: center; word-wrap: break-word;'>16000</td><td style='text-align: center; word-wrap: break-word;'>SPS</td></tr><tr><td colspan="6">DC CHANNEL PERFORMANCE</td></tr><tr><td rowspan="4">Input-referred noise (0.01 Hz to 70 Hz)</td><td style='text-align: center; word-wrap: break-word;'>10 seconds of data, gain = 24 $ ^{(1)} $</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'></td><td rowspan="3">$ \mu V_{PP} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>250 points, 1 second of data, gain = 24,  $ T_A = +25°C $</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>1.35</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>250 points, 1 second of data, gain = 24,  $ T_A = -40°C $ to +85°C</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>1.6</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>All other sample rates and gain settings</td><td colspan="3">See Noise Measurements</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>INL Integral nonlinearity</td><td style='text-align: center; word-wrap: break-word;'>Full-scale with gain = 12, best fit</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>ppm</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Offset error</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>60</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>$ \mu V $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Offset error drift</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>80</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>nV/°C</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Gain error</td><td style='text-align: center; word-wrap: break-word;'>Excluding voltage reference error</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>0.1</td><td style='text-align: center; word-wrap: break-word;'>$ \pm 0.5 $</td><td style='text-align: center; word-wrap: break-word;'>% of FS</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Gain drift</td><td style='text-align: center; word-wrap: break-word;'>Excluding voltage reference drift</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>ppm/°C</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Gain match between channels</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>0.2</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>% of FS</td></tr><tr><td colspan="6">AC CHANNEL PERFORMANCE</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>CMRR Common-mode rejection ratio</td><td style='text-align: center; word-wrap: break-word;'>$ f_{CM} = 50 $ Hz and 60 Hz $ ^{(2)} $</td><td style='text-align: center; word-wrap: break-word;'>-110</td><td style='text-align: center; word-wrap: break-word;'>-120</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>dB</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>PSRR Power-supply rejection ratio</td><td style='text-align: center; word-wrap: break-word;'>$ f_{PS} = 50 $ Hz and 60 Hz</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>96</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>dB</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Crosstalk</td><td style='text-align: center; word-wrap: break-word;'>$ f_{IN} = 50 $ Hz and 60 Hz</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>-110</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>dB</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>SNR Signal-to-noise ratio</td><td style='text-align: center; word-wrap: break-word;'>$ V_{IN} = -2 $ dBFs,  $ f_{IN} = 10 $-Hz input, gain = 12</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>121</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>dB</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>THD Total harmonic distortion</td><td style='text-align: center; word-wrap: break-word;'>$ V_{IN} = -0.5 $ dBFs,  $ f_{IN} = 10 $ Hz</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>-99</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>dB</td></tr><tr><td colspan="6">PATIENT BIAS AMPLIFIER</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Integrated noise</td><td style='text-align: center; word-wrap: break-word;'>BW = 150 Hz</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>$ \mu V_{RMS} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Gain bandwidth product</td><td style='text-align: center; word-wrap: break-word;'>50-k $ \Omega $ || 10-pF load, gain = 1</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>100</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>kHz</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Slew rate</td><td style='text-align: center; word-wrap: break-word;'>50-k $ \Omega $ || 10-pF load, gain = 1</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>0.07</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>V/ $ \mu s $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>THD Total harmonic distortion</td><td style='text-align: center; word-wrap: break-word;'>$ f_{IN} = 10 $ Hz, gain = 1</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>-80</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>dB</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Common-mode input range</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>AVSS + 0.3</td><td colspan="2">AVDD - 0.3</td><td style='text-align: center; word-wrap: break-word;'>V</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Short-circuit current</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>1.1</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>mA</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Quiescent power consumption</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>20</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>$ \mu A $</td></tr></table>

(1) Noise data measured in a 10-second interval. Test not performed in production. Input-referred noise is calculated with the input shorted (without electrode resistance) over a 10-second interval.

(2) CMRR is measured with a common-mode signal of AVSS + 0.3 V to AVDD - 0.3 V. The values indicated are the minimum of the eight channels.

Minimum and maximum specifications apply from  $ T_A = -40^\circ\text{C} $ to 85°C. Typical specifications are at  $ T_A = +25^\circ\text{C} $. All specifications are at AVDD - AVSS = 5 V, DVDD = 3.3 V,  $ V_{REF} = 4.5\text{ V} $, external  $ f_{CLK} = 2.048\ \text{MHz} $, data rate = 250 SPS, and gain = 12 (unless otherwise noted)



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td colspan="2">PARAMETER</td><td style='text-align: center; word-wrap: break-word;'>TEST CONDITIONS</td><td style='text-align: center; word-wrap: break-word;'>MIN</td><td style='text-align: center; word-wrap: break-word;'>TYP</td><td style='text-align: center; word-wrap: break-word;'>MAX</td><td style='text-align: center; word-wrap: break-word;'>UNIT</td></tr><tr><td colspan="7">LEAD-OFF DETECT</td></tr><tr><td rowspan="2" colspan="2">Frequency</td><td style='text-align: center; word-wrap: break-word;'>Continuous</td><td colspan="3">At dc,  $ f_{DR} $ / 4, see Register Maps for settings</td><td rowspan="2">Hz</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>One time or periodic</td><td colspan="3">7.8, 31.2</td></tr><tr><td rowspan="4" colspan="2">Current</td><td style='text-align: center; word-wrap: break-word;'>ILEAD_OFF[1:0] = 00</td><td colspan="3">6</td><td rowspan="2">nA</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ILEAD_OFF[1:0] = 01</td><td colspan="3">24</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ILEAD_OFF[1:0] = 10</td><td colspan="3">6</td><td rowspan="2">\mu A</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ILEAD_OFF[1:0] = 11</td><td colspan="3">24</td></tr><tr><td colspan="2">Current accuracy</td><td style='text-align: center; word-wrap: break-word;'></td><td colspan="3">$ \pm 20\% $</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td colspan="2">Comparator threshold accuracy</td><td style='text-align: center; word-wrap: break-word;'></td><td colspan="3">$ \pm 30 $</td><td style='text-align: center; word-wrap: break-word;'>mV</td></tr><tr><td colspan="7">EXTERNAL REFERENCE</td></tr><tr><td colspan="2">Input impedance</td><td style='text-align: center; word-wrap: break-word;'></td><td colspan="3">5.6</td><td style='text-align: center; word-wrap: break-word;'>kΩ</td></tr><tr><td colspan="7">INTERNAL REFERENCE</td></tr><tr><td colspan="2">$ V_{REF} $ Internal reference voltage</td><td style='text-align: center; word-wrap: break-word;'></td><td colspan="3">4.5</td><td style='text-align: center; word-wrap: break-word;'>V</td></tr><tr><td colspan="2">$ V_{REF} $ accuracy</td><td style='text-align: center; word-wrap: break-word;'></td><td colspan="3">$ \pm 0.2\% $</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td colspan="2">Drift</td><td style='text-align: center; word-wrap: break-word;'>$ T_A = -40°C $ to +85°C</td><td colspan="3">35</td><td style='text-align: center; word-wrap: break-word;'>ppm/°C</td></tr><tr><td colspan="2">Start-up time</td><td style='text-align: center; word-wrap: break-word;'></td><td colspan="3">150</td><td style='text-align: center; word-wrap: break-word;'>ms</td></tr><tr><td colspan="7">SYSTEM MONITORS</td></tr><tr><td rowspan="2">Reading error</td><td style='text-align: center; word-wrap: break-word;'>Analog supply</td><td style='text-align: center; word-wrap: break-word;'></td><td colspan="3">2%</td><td rowspan="2"></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Digital supply</td><td style='text-align: center; word-wrap: break-word;'></td><td colspan="3">2%</td></tr><tr><td rowspan="2" colspan="2">Device wake up</td><td style='text-align: center; word-wrap: break-word;'>From power-up to DRDY low</td><td colspan="3">150</td><td style='text-align: center; word-wrap: break-word;'>ms</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>STANDBY mode</td><td colspan="3">31.25</td><td style='text-align: center; word-wrap: break-word;'>\mu s</td></tr><tr><td rowspan="2">Temperature sensor reading</td><td style='text-align: center; word-wrap: break-word;'>Voltage</td><td style='text-align: center; word-wrap: break-word;'>$ T_A = +25°C $</td><td colspan="3">145</td><td style='text-align: center; word-wrap: break-word;'>mV</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Coefficient</td><td style='text-align: center; word-wrap: break-word;'></td><td colspan="3">490</td><td style='text-align: center; word-wrap: break-word;'>\mu V/°C</td></tr><tr><td rowspan="3">Test signal</td><td style='text-align: center; word-wrap: break-word;'>Signal frequency</td><td style='text-align: center; word-wrap: break-word;'>See Register Maps section for settings</td><td colspan="3">$ f_{CLK} / 2^{21} $,  $ f_{CLK} / 2^{20} $</td><td style='text-align: center; word-wrap: break-word;'>Hz</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Signal voltage</td><td style='text-align: center; word-wrap: break-word;'>See Register Maps section for settings</td><td colspan="3">$ \pm 1 $,  $ \pm 2 $</td><td style='text-align: center; word-wrap: break-word;'>mV</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Accuracy</td><td style='text-align: center; word-wrap: break-word;'></td><td colspan="3">$ \pm 2\% $</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td colspan="7">CLOCK</td></tr><tr><td colspan="2">Internal oscillator clock frequency</td><td style='text-align: center; word-wrap: break-word;'>Nominal frequency</td><td colspan="3">2.048</td><td style='text-align: center; word-wrap: break-word;'>MHz</td></tr><tr><td rowspan="2" colspan="2">Internal clock accuracy</td><td style='text-align: center; word-wrap: break-word;'>$ T_A = +25°C $</td><td colspan="3">$ \pm 0.5\% $</td><td rowspan="2"></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ T_A = -40°C $ to +85°C</td><td colspan="3">$ \pm 2.5\% $</td></tr><tr><td colspan="2">Internal oscillator start-up time</td><td style='text-align: center; word-wrap: break-word;'></td><td colspan="3">20</td><td style='text-align: center; word-wrap: break-word;'>\mu s</td></tr><tr><td colspan="2">Internal oscillator power consumption</td><td style='text-align: center; word-wrap: break-word;'></td><td colspan="3">120</td><td style='text-align: center; word-wrap: break-word;'>\mu W</td></tr><tr><td colspan="7">DIGITAL INPUT/OUTPUT (DVDD = 1.8 V to 3.6 V)</td></tr><tr><td colspan="2">$ V_{IH} $ High-level input voltage</td><td style='text-align: center; word-wrap: break-word;'></td><td colspan="2">0.8 DVDD</td><td style='text-align: center; word-wrap: break-word;'>DVDD + 0.1</td><td style='text-align: center; word-wrap: break-word;'>V</td></tr><tr><td colspan="2">$ V_{IL} $ Low-level input voltage</td><td style='text-align: center; word-wrap: break-word;'></td><td colspan="2">-0.1</td><td style='text-align: center; word-wrap: break-word;'>0.2 DVDD</td><td style='text-align: center; word-wrap: break-word;'>V</td></tr><tr><td colspan="2">$ V_{OH} $ High-level output voltage</td><td style='text-align: center; word-wrap: break-word;'>$ I_{OH} = -500 \mu A $</td><td colspan="3">0.9 DVDD</td><td style='text-align: center; word-wrap: break-word;'>V</td></tr><tr><td colspan="2">$ V_{OL} $ Low-level output voltage</td><td style='text-align: center; word-wrap: break-word;'>$ I_{OL} = +500 \mu A $</td><td colspan="2"></td><td style='text-align: center; word-wrap: break-word;'>0.1 DVDD</td><td style='text-align: center; word-wrap: break-word;'>V</td></tr><tr><td colspan="2">Input current</td><td style='text-align: center; word-wrap: break-word;'>0 V &lt;  $ V_{DigitalInput} $ &lt; DVDD</td><td colspan="2">-10</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'>\mu A</td></tr></table>

#### Electrical Characteristics (continued)

Minimum and maximum specifications apply from  $ T_A = -40^\circ\text{C} $ to 85°C. Typical specifications are at  $ T_A = +25^\circ\text{C} $. All specifications are at AVDD - AVSS = 5 V, DVDD = 3.3 V,  $ V_{REF} = 4.5\text{ V} $, external  $ f_{CLK} = 2.048\ \text{MHz} $, data rate = 250 SPS, and gain = 12 (unless otherwise noted)



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td colspan="2">PARAMETER</td><td style='text-align: center; word-wrap: break-word;'>TEST CONDITIONS</td><td style='text-align: center; word-wrap: break-word;'>MIN</td><td style='text-align: center; word-wrap: break-word;'>TYP</td><td style='text-align: center; word-wrap: break-word;'>MAX</td><td style='text-align: center; word-wrap: break-word;'>UNIT</td></tr><tr><td colspan="7">SUPPLY CURRENT (Bias Turned Off)</td></tr><tr><td rowspan="3">I $ _{AVDD} $</td><td rowspan="3">AVDD current</td><td style='text-align: center; word-wrap: break-word;'>ADS1299-4</td><td rowspan="3">Normal mode, AVDD - AVSS = 5 V</td><td style='text-align: center; word-wrap: break-word;'>4.06</td><td rowspan="3"></td><td rowspan="3">mA</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-6</td><td style='text-align: center; word-wrap: break-word;'>5.57</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299</td><td style='text-align: center; word-wrap: break-word;'>7.14</td></tr><tr><td rowspan="6">I $ _{DVDD} $</td><td rowspan="6">DVDD current</td><td style='text-align: center; word-wrap: break-word;'>ADS1299-4</td><td rowspan="3">Normal mode, DVDD = 3.3 V</td><td style='text-align: center; word-wrap: break-word;'>0.54</td><td rowspan="3"></td><td rowspan="6">mA</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-6</td><td style='text-align: center; word-wrap: break-word;'>0.66</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299</td><td style='text-align: center; word-wrap: break-word;'>1</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-4</td><td rowspan="3">Normal mode, DVDD = 1.8 V</td><td style='text-align: center; word-wrap: break-word;'>0.27</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-6</td><td style='text-align: center; word-wrap: break-word;'>0.34</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299</td><td style='text-align: center; word-wrap: break-word;'>0.5</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td colspan="7">POWER DISSIPATION (Analog Supply = 5 V, Bias Amplifiers Turned Off)</td></tr><tr><td rowspan="9" colspan="2">Power dissipation</td><td rowspan="3">ADS1299-4</td><td style='text-align: center; word-wrap: break-word;'>Normal mode</td><td style='text-align: center; word-wrap: break-word;'>22</td><td style='text-align: center; word-wrap: break-word;'>24</td><td style='text-align: center; word-wrap: break-word;'>mW</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Power-down</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>$ \mu $W</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Standby mode, internal reference</td><td style='text-align: center; word-wrap: break-word;'>5.1</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>mW</td></tr><tr><td rowspan="3">ADS1299-6</td><td style='text-align: center; word-wrap: break-word;'>Normal mode</td><td style='text-align: center; word-wrap: break-word;'>30</td><td style='text-align: center; word-wrap: break-word;'>33</td><td style='text-align: center; word-wrap: break-word;'>mW</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Power-down</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>$ \mu $W</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Standby mode, internal reference</td><td style='text-align: center; word-wrap: break-word;'>5.1</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>mW</td></tr><tr><td rowspan="3">ADS1299</td><td style='text-align: center; word-wrap: break-word;'>Normal mode</td><td style='text-align: center; word-wrap: break-word;'>39</td><td style='text-align: center; word-wrap: break-word;'>42</td><td style='text-align: center; word-wrap: break-word;'>mW</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Power-down</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>$ \mu $W</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Standby mode, internal reference</td><td style='text-align: center; word-wrap: break-word;'>5.1</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>mW</td></tr></table>

### 7.6 Timing Requirements: Serial Interface

<div style="text-align: center;"><div style="text-align: center;">over operating ambient temperature range (unless otherwise noted)</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td rowspan="2" colspan="2"></td><td colspan="2">2.7 V ≤ DVDD ≤ 3.6 V</td><td colspan="2">1.8 V ≤ DVDD ≤ 2.0 V</td><td rowspan="2">UNIT</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>MIN</td><td style='text-align: center; word-wrap: break-word;'>MAX</td><td style='text-align: center; word-wrap: break-word;'>MIN</td><td style='text-align: center; word-wrap: break-word;'>MAX</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ t_{CLK} $</td><td style='text-align: center; word-wrap: break-word;'>Master clock period</td><td style='text-align: center; word-wrap: break-word;'>414</td><td style='text-align: center; word-wrap: break-word;'>666</td><td style='text-align: center; word-wrap: break-word;'>414</td><td style='text-align: center; word-wrap: break-word;'>666</td><td style='text-align: center; word-wrap: break-word;'>ns</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ t_{CSSC} $</td><td style='text-align: center; word-wrap: break-word;'>Delay time,  $ \overline{CS} $ low to first SCLK</td><td colspan="2">6</td><td colspan="2">17</td><td style='text-align: center; word-wrap: break-word;'>ns</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ t_{SCLK} $</td><td style='text-align: center; word-wrap: break-word;'>SCLK period</td><td colspan="2">50</td><td colspan="2">66.6</td><td style='text-align: center; word-wrap: break-word;'>ns</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ t_{SPWH, L} $</td><td style='text-align: center; word-wrap: break-word;'>Pulse duration, SCLK pulse duration, high or low</td><td colspan="2">15</td><td colspan="2">25</td><td style='text-align: center; word-wrap: break-word;'>ns</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ t_{DIST} $</td><td style='text-align: center; word-wrap: break-word;'>Setup time, DIN valid to SCLK falling edge</td><td colspan="2">10</td><td colspan="2">10</td><td style='text-align: center; word-wrap: break-word;'>ns</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ t_{DIHD} $</td><td style='text-align: center; word-wrap: break-word;'>Hold time, valid DIN after SCLK falling edge</td><td colspan="2">10</td><td colspan="2">11</td><td style='text-align: center; word-wrap: break-word;'>ns</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ t_{CSH} $</td><td style='text-align: center; word-wrap: break-word;'>Pulse duration,  $ \overline{CS} $ high</td><td colspan="2">2</td><td colspan="2">2</td><td style='text-align: center; word-wrap: break-word;'>$ t_{CLK} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ t_{SCCS} $</td><td style='text-align: center; word-wrap: break-word;'>Delay time, final SCLK falling edge to  $ \overline{CS} $ high</td><td colspan="2">4</td><td colspan="2">4</td><td style='text-align: center; word-wrap: break-word;'>$ t_{CLK} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ t_{SDECODE} $</td><td style='text-align: center; word-wrap: break-word;'>Command decode time</td><td colspan="2">4</td><td colspan="2">4</td><td style='text-align: center; word-wrap: break-word;'>$ t_{CLK} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ t_{DISCK2ST} $</td><td style='text-align: center; word-wrap: break-word;'>Setup time, DAISY_IN valid to SCLK rising edge</td><td colspan="2">10</td><td colspan="2">10</td><td style='text-align: center; word-wrap: break-word;'>ns</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ t_{DISCK2HT} $</td><td style='text-align: center; word-wrap: break-word;'>Hold time, DAISY_IN valid after SCLK rising edge</td><td colspan="2">10</td><td colspan="2">10</td><td style='text-align: center; word-wrap: break-word;'>ns</td></tr></table>

### 7.7 Switching Characteristics: Serial Interface

<div style="text-align: center;"><div style="text-align: center;">over operating ambient temperature range (unless otherwise noted)</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td rowspan="2" colspan="2">PARAMETER</td><td colspan="2">2.7 V ≤ DVDD ≤ 3.6 V</td><td colspan="2">1.8 V ≤ DVDD ≤ 2.0 V</td><td rowspan="2">UNIT</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>MIN</td><td style='text-align: center; word-wrap: break-word;'>MAX</td><td style='text-align: center; word-wrap: break-word;'>MIN</td><td style='text-align: center; word-wrap: break-word;'>MAX</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>t $ _{DOHD} $</td><td style='text-align: center; word-wrap: break-word;'>Hold time, SCLK falling edge to invalid DOUT</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>ns</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>t $ _{DOPD} $</td><td style='text-align: center; word-wrap: break-word;'>Propagation delay time, SCLK rising edge to DOUT valid</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>17</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>32</td><td style='text-align: center; word-wrap: break-word;'>ns</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>t $ _{CSDOD} $</td><td style='text-align: center; word-wrap: break-word;'>Propagation delay time,  $ \overline{CS} $ low to DOUT driven</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>20</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>ns</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>t $ _{CSDOZ} $</td><td style='text-align: center; word-wrap: break-word;'>Propagation delay time,  $ \overline{CS} $ high to DOUT Hi-Z</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>20</td><td style='text-align: center; word-wrap: break-word;'>ns</td></tr></table>

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//eb3cfb54-10d1-482c-b61c-4b1267ed6bcf/markdown_2/imgs/img_in_image_box_215_809_1006_1094.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A51Z%2F-1%2F%2F718960b88dc90f82873675e50ae0c09a1b5a6b67b725b2f315e138406e166fa4" alt="Image" width="64%" /></div>


<div style="text-align: center;"><div style="text-align: center;">NOTE: SPI settings are CPOL = 0 and CPHA = 1.</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 1. Serial Interface Timing</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 2. Daisy-Chain Interface Timing</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//eb3cfb54-10d1-482c-b61c-4b1267ed6bcf/markdown_2/imgs/img_in_image_box_250_1188_974_1343.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A51Z%2F-1%2F%2Fe4f911b3693cc19b58d815a369661f84736206311e35037223fef58c4fe9c254" alt="Image" width="59%" /></div>


### 7.8 Typical Characteristics

At  $ T_A = 25^\circ\text{C} $, AVDD = 5 V, AVSS = 0 V, DVDD = 3.3 V, internal VREFP = 4.5 V, VREFN = AVSS, external clock = 2.048 MHz, data rate = 250 SPS, and gain = 12 (unless otherwise noted)

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//183d4b96-9b4d-4650-b4a5-915828524b43/markdown_0/imgs/img_in_chart_box_145_255_595_549.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A44Z%2F-1%2F%2F7cac03b9319c4db633c18771104ede31b6c2eab4e8d8322edd59a9c4948d2e56" alt="Image" width="36%" /></div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//183d4b96-9b4d-4650-b4a5-915828524b43/markdown_0/imgs/img_in_chart_box_647_254_1108_573.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A44Z%2F-1%2F%2F6b4af63f676f98e50c2607b83f81f501c3d0cea9408e45d60b5d4855d02f7315" alt="Image" width="37%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 3. Input-Referred Noise</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 4. Noise Histogram</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//183d4b96-9b4d-4650-b4a5-915828524b43/markdown_0/imgs/img_in_chart_box_140_640_593_935.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A44Z%2F-1%2F%2F9cec9f51a241663bb6bcaf3199bbc44ca95140080bd9be6f449ee95d97d09ba7" alt="Image" width="37%" /></div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//183d4b96-9b4d-4650-b4a5-915828524b43/markdown_0/imgs/img_in_chart_box_646_639_1105_938.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A44Z%2F-1%2F%2F010e3898f2fc5d47073e60ff49500ea5ab76feb6c193bf6d55845198c32e0ed4" alt="Image" width="37%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 5. Common-Mode Rejection Ratio vs Frequency</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//183d4b96-9b4d-4650-b4a5-915828524b43/markdown_0/imgs/img_in_chart_box_143_999_589_1295.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A44Z%2F-1%2F%2Faa8d4fdc6d9512ae269fdca4ddb1777130043f398f4a418dec1f6f0c58c6ad5e" alt="Image" width="36%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 6. Leakage Current vs Input Voltage</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 7. Leakage Current vs Temperature</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//183d4b96-9b4d-4650-b4a5-915828524b43/markdown_0/imgs/img_in_chart_box_647_1000_1107_1297.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A44Z%2F-1%2F%2F38e8891ceb513b3aa774c86fb1c9c5bb60d43950b9f1075e5f5ecf621f35ec31" alt="Image" width="37%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 8. PSRR vs Frequency</div> </div>


### Typical Characteristics (continued)

At  $ T_A = 25^\circ\text{C} $, AVDD = 5 V, AVSS = 0 V, DVDD = 3.3 V, internal VREFP = 4.5 V, VREFN = AVSS, external clock = 2.048 MHz, data rate = 250 SPS, and gain = 12 (unless otherwise noted)

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//183d4b96-9b4d-4650-b4a5-915828524b43/markdown_1/imgs/img_in_chart_box_129_235_606_531.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A45Z%2F-1%2F%2F2c7b9a909187c17ac9e038d86ba5004248f49ca2994fa6bc8319d87e2047b454" alt="Image" width="38%" /></div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//183d4b96-9b4d-4650-b4a5-915828524b43/markdown_1/imgs/img_in_chart_box_643_235_1112_530.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A45Z%2F-1%2F%2Fc4e61b27a4baeb13fcdabfbefa4c6ad19d4f386dbcb8b2fb8ec8e12633f738ca" alt="Image" width="38%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 9. THD vs Frequency</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 10. INL vs PGA Gain</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//183d4b96-9b4d-4650-b4a5-915828524b43/markdown_1/imgs/img_in_chart_box_137_592_597_893.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A45Z%2F-1%2F%2Ffaebcc220ccb01944c97310bdbc661c790516d935b21262e4fc00415944bb247" alt="Image" width="37%" /></div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//183d4b96-9b4d-4650-b4a5-915828524b43/markdown_1/imgs/img_in_chart_box_646_594_1105_892.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A46Z%2F-1%2F%2Fca24f804d897cffb4df748bae5de52cf682a4af44abe8269cb53a16e4e375d67" alt="Image" width="37%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 11. INL vs Temperature</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//183d4b96-9b4d-4650-b4a5-915828524b43/markdown_1/imgs/img_in_chart_box_132_955_595_1254.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A46Z%2F-1%2F%2Fdec224a88cbf634df838e9a15ec268673ac3cd32025dd049a94f28151064c1d5" alt="Image" width="37%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 12. THD FFT Plot (60-Hz Signal)</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 13. FFT Plot (60-Hz Signal)</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//183d4b96-9b4d-4650-b4a5-915828524b43/markdown_1/imgs/img_in_chart_box_646_952_1111_1256.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A46Z%2F-1%2F%2F7d9067256080b16ef97a3b23bdb19af486b43029a502e76e6601e210cca21303" alt="Image" width="37%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 14. Offset vs PGA Gain (Absolute Value)</div> </div>


### Typical Characteristics (continued)

At  $ I_A = 25^\circ\text{C} $, AVDD = 5 V, AVSS = 0 V, DVDD = 3.3 V, internal VREFP = 4.5 V, VREFN = AVSS, external clock = 2.048 MHz, data rate = 250 SPS, and gain = 12 (unless otherwise noted)

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//183d4b96-9b4d-4650-b4a5-915828524b43/markdown_2/imgs/img_in_chart_box_140_234_583_562.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A47Z%2F-1%2F%2F29743710a73fd86587ba7532e7fc3c8e3a258e825f523d46704ea6d1c811cb43" alt="Image" width="36%" /></div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//183d4b96-9b4d-4650-b4a5-915828524b43/markdown_2/imgs/img_in_chart_box_629_236_1090_565.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A47Z%2F-1%2F%2Fa4031225cc8c73ab570d5f3483a36663813fd80ae5291016997b07f9d0f6dc90" alt="Image" width="37%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 15. Test Signal Amplitude Accuracy</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 16. Lead-Off Comparator Threshold Accuracy</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//183d4b96-9b4d-4650-b4a5-915828524b43/markdown_2/imgs/img_in_chart_box_396_629_839_946.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A47Z%2F-1%2F%2F12756bbaf792cf72106d98e6c26b91e084af51c75c92c2d1290ab227264559ef" alt="Image" width="36%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 17. Lead-Off Current Source Accuracy Distribution</div> </div>


## 8 Parametric Measurement Information

### 8.1 Noise Measurements

Unless otherwise noted, ADS1299-x refers to all specifications and functional descriptions of the ADS1299-4, ADS1299-6, and ADS1299.

Optimize the ADS1299-x noise performance by adjusting the data rate and PGA setting. Reduce the data rate to increase the averaging, and the noise drops correspondingly. Increase the PGA value to reduce the input-referred noise. This is a�-10 for the data rate of the input-referred noise. This is avaraging, and the noise drops correspondingly. Increase the PGA value to reduce the input-referred noise. This is avaraging, and the noise drops correspondingly.

Table 1 to Table 4 summarizes the ADS1299-x noise performance with a 5-V analog power supply. The data are representative of typical noise performance at  $ T_{A} = +25^{\circ} $C. The data shown are the result of averaging the readings from multiple devices and are measured with the inputs shorted together. A minimum of 1000 consecutive readings are used to calculate the RMS and peak-to-peak noise for each reading. For the lower data rates, the ratio is approximately 6.6.

Table 1 shows measurements taken with an internal reference. The data are also representative of the ADS1299-x noise performance when using a low-noise external reference such as the REF5045.

Table 1, Table 2, Table 3, and Table 4 list the input-referred noise in units of  $ \mu V_{RMS} $ and  $ \mu V_{pp} $ for the conditions shown. The corresponding data in units of effective number of bits (ENOB) where ENOB for the RMS noise is defined as in Equation 1:

 $$ \mathrm{ENOB}=\log_{2}\left(\frac{\mathrm{VREF}}{\sqrt{2}\times\mathrm{Gain}\times\mathrm{V}_{\mathrm{RMS}}}\right) $$ 

Noise-free bits for the peak-to-peak noise are calculated with the same method.

The dynamic range data in Table 1, Table 2, Table 3, and Table 4 are calculated using Equation 2:

 $$ Dynamic~Range=20\times\log\left(\frac{VREF}{\sqrt{2}\times Gain\times V_{RMS}}\right) $$ 

<div style="text-align: center;"><div style="text-align: center;">Table 1. Input-Referred Noise ( $ \mu V_{RMS} $,  $ \mu V_{PP} $) in Normal Mode 5-V Analog Supply and 4.5-V Reference $ ^{(1)} $</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td rowspan="2">DR BITS OF CONFIG1 REGISTER</td><td rowspan="2">OUTPUT DATA RATE (SPS)</td><td rowspan="2">-3-dB BANDWIDTH (Hz)</td><td colspan="5">PGA GAIN = 1</td><td colspan="5">PGA GAIN = 2</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ \mu V_{RMS} $</td><td style='text-align: center; word-wrap: break-word;'>$ \mu V_{PP} $</td><td style='text-align: center; word-wrap: break-word;'>DYNAMIC RANGE (dB)</td><td style='text-align: center; word-wrap: break-word;'>NOISE-FREE BITS</td><td style='text-align: center; word-wrap: break-word;'>ENOB</td><td style='text-align: center; word-wrap: break-word;'>$ \mu V_{RMS} $</td><td style='text-align: center; word-wrap: break-word;'>$ \mu V_{PP} $</td><td style='text-align: center; word-wrap: break-word;'>DYNAMIC RANGE (dB)</td><td style='text-align: center; word-wrap: break-word;'>NOISE-FREE BITS</td><td style='text-align: center; word-wrap: break-word;'>ENOB</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>000</td><td style='text-align: center; word-wrap: break-word;'>16000</td><td style='text-align: center; word-wrap: break-word;'>4193</td><td style='text-align: center; word-wrap: break-word;'>21.70</td><td style='text-align: center; word-wrap: break-word;'>151.89</td><td style='text-align: center; word-wrap: break-word;'>103.3</td><td style='text-align: center; word-wrap: break-word;'>15.85</td><td style='text-align: center; word-wrap: break-word;'>17.16</td><td style='text-align: center; word-wrap: break-word;'>10.85</td><td style='text-align: center; word-wrap: break-word;'>75.94</td><td style='text-align: center; word-wrap: break-word;'>103.3</td><td style='text-align: center; word-wrap: break-word;'>15.85</td><td style='text-align: center; word-wrap: break-word;'>17.16</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>001</td><td style='text-align: center; word-wrap: break-word;'>8000</td><td style='text-align: center; word-wrap: break-word;'>2096</td><td style='text-align: center; word-wrap: break-word;'>6.93</td><td style='text-align: center; word-wrap: break-word;'>48.53</td><td style='text-align: center; word-wrap: break-word;'>113.2</td><td style='text-align: center; word-wrap: break-word;'>17.50</td><td style='text-align: center; word-wrap: break-word;'>18.81</td><td style='text-align: center; word-wrap: break-word;'>3.65</td><td style='text-align: center; word-wrap: break-word;'>25.52</td><td style='text-align: center; word-wrap: break-word;'>112.8</td><td style='text-align: center; word-wrap: break-word;'>17.43</td><td style='text-align: center; word-wrap: break-word;'>18.74</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>010</td><td style='text-align: center; word-wrap: break-word;'>4000</td><td style='text-align: center; word-wrap: break-word;'>1048</td><td style='text-align: center; word-wrap: break-word;'>4.33</td><td style='text-align: center; word-wrap: break-word;'>30.34</td><td style='text-align: center; word-wrap: break-word;'>117.3</td><td style='text-align: center; word-wrap: break-word;'>18.18</td><td style='text-align: center; word-wrap: break-word;'>19.49</td><td style='text-align: center; word-wrap: break-word;'>2.28</td><td style='text-align: center; word-wrap: break-word;'>15.95</td><td style='text-align: center; word-wrap: break-word;'>116.9</td><td style='text-align: center; word-wrap: break-word;'>18.11</td><td style='text-align: center; word-wrap: break-word;'>19.41</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>011</td><td style='text-align: center; word-wrap: break-word;'>2000</td><td style='text-align: center; word-wrap: break-word;'>524</td><td style='text-align: center; word-wrap: break-word;'>3.06</td><td style='text-align: center; word-wrap: break-word;'>21.45</td><td style='text-align: center; word-wrap: break-word;'>120.3</td><td style='text-align: center; word-wrap: break-word;'>18.68</td><td style='text-align: center; word-wrap: break-word;'>19.99</td><td style='text-align: center; word-wrap: break-word;'>1.61</td><td style='text-align: center; word-wrap: break-word;'>11.29</td><td style='text-align: center; word-wrap: break-word;'>119.9</td><td style='text-align: center; word-wrap: break-word;'>18.60</td><td style='text-align: center; word-wrap: break-word;'>19.91</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>100</td><td style='text-align: center; word-wrap: break-word;'>1000</td><td style='text-align: center; word-wrap: break-word;'>262</td><td style='text-align: center; word-wrap: break-word;'>2.17</td><td style='text-align: center; word-wrap: break-word;'>15.17</td><td style='text-align: center; word-wrap: break-word;'>123.3</td><td style='text-align: center; word-wrap: break-word;'>19.18</td><td style='text-align: center; word-wrap: break-word;'>20.49</td><td style='text-align: center; word-wrap: break-word;'>1.14</td><td style='text-align: center; word-wrap: break-word;'>7.98</td><td style='text-align: center; word-wrap: break-word;'>122.9</td><td style='text-align: center; word-wrap: break-word;'>19.10</td><td style='text-align: center; word-wrap: break-word;'>20.41</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>101</td><td style='text-align: center; word-wrap: break-word;'>500</td><td style='text-align: center; word-wrap: break-word;'>131</td><td style='text-align: center; word-wrap: break-word;'>1.53</td><td style='text-align: center; word-wrap: break-word;'>10.73</td><td style='text-align: center; word-wrap: break-word;'>126.3</td><td style='text-align: center; word-wrap: break-word;'>19.68</td><td style='text-align: center; word-wrap: break-word;'>20.99</td><td style='text-align: center; word-wrap: break-word;'>0.81</td><td style='text-align: center; word-wrap: break-word;'>5.65</td><td style='text-align: center; word-wrap: break-word;'>125.9</td><td style='text-align: center; word-wrap: break-word;'>19.60</td><td style='text-align: center; word-wrap: break-word;'>20.91</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>110</td><td style='text-align: center; word-wrap: break-word;'>250</td><td style='text-align: center; word-wrap: break-word;'>65</td><td style='text-align: center; word-wrap: break-word;'>1.08</td><td style='text-align: center; word-wrap: break-word;'>7.59</td><td style='text-align: center; word-wrap: break-word;'>129.3</td><td style='text-align: center; word-wrap: break-word;'>20.18</td><td style='text-align: center; word-wrap: break-word;'>21.48</td><td style='text-align: center; word-wrap: break-word;'>0.57</td><td style='text-align: center; word-wrap: break-word;'>3.99</td><td style='text-align: center; word-wrap: break-word;'>128.9</td><td style='text-align: center; word-wrap: break-word;'>20.10</td><td style='text-align: center; word-wrap: break-word;'>21.41</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>111</td><td style='text-align: center; word-wrap: break-word;'>n/a</td><td style='text-align: center; word-wrap: break-word;'>n/a</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td></tr></table>

(1) At least 1000 consecutive readings were used to calculate the RMS and peak-to-peak noise values in this table.

<div style="text-align: center;"><div style="text-align: center;">Table 2. Input-Referred Noise ( $ \mu V_{RMS} $,  $ \mu V_{PP} $) in Normal Mode 5-V Analog Supply and 4.5-V Reference $ ^{(1)} $</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td rowspan="2">DR BITS OF CONFIG1 REGISTER</td><td rowspan="2">OUTPUT DATA RATE (SPS)</td><td rowspan="2">-3-dB BANDWIDTH (Hz)</td><td colspan="5">PGA GAIN = 4</td><td colspan="5">PGA GAIN = 6</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ \mu V_{RMS} $</td><td style='text-align: center; word-wrap: break-word;'>$ \mu V_{PP} $</td><td style='text-align: center; word-wrap: break-word;'>DYNAMIC RANGE (dB)</td><td style='text-align: center; word-wrap: break-word;'>NOISE-FREE BITS</td><td style='text-align: center; word-wrap: break-word;'>ENOB</td><td style='text-align: center; word-wrap: break-word;'>$ \mu V_{RMS} $</td><td style='text-align: center; word-wrap: break-word;'>$ \mu V_{PP} $</td><td style='text-align: center; word-wrap: break-word;'>DYNAMIC RANGE (dB)</td><td style='text-align: center; word-wrap: break-word;'>NOISE-FREE BITS</td><td style='text-align: center; word-wrap: break-word;'>ENOB</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>000</td><td style='text-align: center; word-wrap: break-word;'>16000</td><td style='text-align: center; word-wrap: break-word;'>4193</td><td style='text-align: center; word-wrap: break-word;'>5.60</td><td style='text-align: center; word-wrap: break-word;'>39.23</td><td style='text-align: center; word-wrap: break-word;'>103.0</td><td style='text-align: center; word-wrap: break-word;'>15.81</td><td style='text-align: center; word-wrap: break-word;'>17.12</td><td style='text-align: center; word-wrap: break-word;'>3.87</td><td style='text-align: center; word-wrap: break-word;'>27.10</td><td style='text-align: center; word-wrap: break-word;'>102.7</td><td style='text-align: center; word-wrap: break-word;'>15.76</td><td style='text-align: center; word-wrap: break-word;'>17.06</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>001</td><td style='text-align: center; word-wrap: break-word;'>8000</td><td style='text-align: center; word-wrap: break-word;'>2096</td><td style='text-align: center; word-wrap: break-word;'>1.98</td><td style='text-align: center; word-wrap: break-word;'>13.87</td><td style='text-align: center; word-wrap: break-word;'>112.1</td><td style='text-align: center; word-wrap: break-word;'>17.31</td><td style='text-align: center; word-wrap: break-word;'>18.62</td><td style='text-align: center; word-wrap: break-word;'>1.31</td><td style='text-align: center; word-wrap: break-word;'>9.19</td><td style='text-align: center; word-wrap: break-word;'>112.1</td><td style='text-align: center; word-wrap: break-word;'>17.32</td><td style='text-align: center; word-wrap: break-word;'>18.62</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>010</td><td style='text-align: center; word-wrap: break-word;'>4000</td><td style='text-align: center; word-wrap: break-word;'>1048</td><td style='text-align: center; word-wrap: break-word;'>1.24</td><td style='text-align: center; word-wrap: break-word;'>8.66</td><td style='text-align: center; word-wrap: break-word;'>116.1</td><td style='text-align: center; word-wrap: break-word;'>17.99</td><td style='text-align: center; word-wrap: break-word;'>19.29</td><td style='text-align: center; word-wrap: break-word;'>0.93</td><td style='text-align: center; word-wrap: break-word;'>6.50</td><td style='text-align: center; word-wrap: break-word;'>115.1</td><td style='text-align: center; word-wrap: break-word;'>17.82</td><td style='text-align: center; word-wrap: break-word;'>19.12</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>011</td><td style='text-align: center; word-wrap: break-word;'>2000</td><td style='text-align: center; word-wrap: break-word;'>524</td><td style='text-align: center; word-wrap: break-word;'>0.88</td><td style='text-align: center; word-wrap: break-word;'>6.13</td><td style='text-align: center; word-wrap: break-word;'>119.2</td><td style='text-align: center; word-wrap: break-word;'>18.49</td><td style='text-align: center; word-wrap: break-word;'>19.79</td><td style='text-align: center; word-wrap: break-word;'>0.66</td><td style='text-align: center; word-wrap: break-word;'>4.60</td><td style='text-align: center; word-wrap: break-word;'>118.1</td><td style='text-align: center; word-wrap: break-word;'>18.32</td><td style='text-align: center; word-wrap: break-word;'>19.62</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>100</td><td style='text-align: center; word-wrap: break-word;'>1000</td><td style='text-align: center; word-wrap: break-word;'>262</td><td style='text-align: center; word-wrap: break-word;'>0.62</td><td style='text-align: center; word-wrap: break-word;'>4.34</td><td style='text-align: center; word-wrap: break-word;'>122.2</td><td style='text-align: center; word-wrap: break-word;'>18.99</td><td style='text-align: center; word-wrap: break-word;'>20.29</td><td style='text-align: center; word-wrap: break-word;'>0.46</td><td style='text-align: center; word-wrap: break-word;'>3.25</td><td style='text-align: center; word-wrap: break-word;'>121.1</td><td style='text-align: center; word-wrap: break-word;'>18.81</td><td style='text-align: center; word-wrap: break-word;'>20.12</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>101</td><td style='text-align: center; word-wrap: break-word;'>500</td><td style='text-align: center; word-wrap: break-word;'>131</td><td style='text-align: center; word-wrap: break-word;'>0.44</td><td style='text-align: center; word-wrap: break-word;'>3.07</td><td style='text-align: center; word-wrap: break-word;'>125.2</td><td style='text-align: center; word-wrap: break-word;'>19.49</td><td style='text-align: center; word-wrap: break-word;'>20.79</td><td style='text-align: center; word-wrap: break-word;'>0.33</td><td style='text-align: center; word-wrap: break-word;'>2.30</td><td style='text-align: center; word-wrap: break-word;'>124.1</td><td style='text-align: center; word-wrap: break-word;'>19.31</td><td style='text-align: center; word-wrap: break-word;'>20.62</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>110</td><td style='text-align: center; word-wrap: break-word;'>250</td><td style='text-align: center; word-wrap: break-word;'>65</td><td style='text-align: center; word-wrap: break-word;'>0.31</td><td style='text-align: center; word-wrap: break-word;'>2.16</td><td style='text-align: center; word-wrap: break-word;'>128.2</td><td style='text-align: center; word-wrap: break-word;'>19.99</td><td style='text-align: center; word-wrap: break-word;'>21.30</td><td style='text-align: center; word-wrap: break-word;'>0.23</td><td style='text-align: center; word-wrap: break-word;'>1.62</td><td style='text-align: center; word-wrap: break-word;'>127.2</td><td style='text-align: center; word-wrap: break-word;'>19.82</td><td style='text-align: center; word-wrap: break-word;'>21.13</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>111</td><td style='text-align: center; word-wrap: break-word;'>n/a</td><td style='text-align: center; word-wrap: break-word;'>n/a</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td></tr></table>

(1) At least 1000 consecutive readings were used to calculate the RMS and peak-to-peak noise values in this table.

<div style="text-align: center;"><div style="text-align: center;">Table 3. Input-Referred Noise ( $ \mu V_{RMS} $,  $ \mu V_{PP} $) in Normal Mode 5-V Analog Supply and 4.5-V Reference $ ^{(1)} $</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td rowspan="2">DR BITS OF CONFIG1 REGISTER</td><td rowspan="2">OUTPUT DATA RATE (SPS)</td><td rowspan="2">-3-dB BANDWIDTH (Hz)</td><td colspan="5">PGA GAIN = 8</td><td colspan="5">PGA GAIN = 12</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ \mu V_{RMS} $</td><td style='text-align: center; word-wrap: break-word;'>$ \mu V_{PP} $</td><td style='text-align: center; word-wrap: break-word;'>DYNAMIC RANGE (dB)</td><td style='text-align: center; word-wrap: break-word;'>NOISE-FREE BITS</td><td style='text-align: center; word-wrap: break-word;'>ENOB</td><td style='text-align: center; word-wrap: break-word;'>$ \mu V_{RMS} $</td><td style='text-align: center; word-wrap: break-word;'>$ \mu V_{PP} $</td><td style='text-align: center; word-wrap: break-word;'>DYNAMIC RANGE (dB)</td><td style='text-align: center; word-wrap: break-word;'>NOISE-FREE BITS</td><td style='text-align: center; word-wrap: break-word;'>ENOB</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>000</td><td style='text-align: center; word-wrap: break-word;'>16000</td><td style='text-align: center; word-wrap: break-word;'>4193</td><td style='text-align: center; word-wrap: break-word;'>3.05</td><td style='text-align: center; word-wrap: break-word;'>21.32</td><td style='text-align: center; word-wrap: break-word;'>102.3</td><td style='text-align: center; word-wrap: break-word;'>15.69</td><td style='text-align: center; word-wrap: break-word;'>16.99</td><td style='text-align: center; word-wrap: break-word;'>2.27</td><td style='text-align: center; word-wrap: break-word;'>15.89</td><td style='text-align: center; word-wrap: break-word;'>101.3</td><td style='text-align: center; word-wrap: break-word;'>15.53</td><td style='text-align: center; word-wrap: break-word;'>16.83</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>001</td><td style='text-align: center; word-wrap: break-word;'>8000</td><td style='text-align: center; word-wrap: break-word;'>2096</td><td style='text-align: center; word-wrap: break-word;'>1.11</td><td style='text-align: center; word-wrap: break-word;'>7.80</td><td style='text-align: center; word-wrap: break-word;'>111.0</td><td style='text-align: center; word-wrap: break-word;'>17.14</td><td style='text-align: center; word-wrap: break-word;'>18.45</td><td style='text-align: center; word-wrap: break-word;'>0.92</td><td style='text-align: center; word-wrap: break-word;'>6.41</td><td style='text-align: center; word-wrap: break-word;'>109.2</td><td style='text-align: center; word-wrap: break-word;'>16.84</td><td style='text-align: center; word-wrap: break-word;'>18.14</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>010</td><td style='text-align: center; word-wrap: break-word;'>4000</td><td style='text-align: center; word-wrap: break-word;'>1048</td><td style='text-align: center; word-wrap: break-word;'>0.79</td><td style='text-align: center; word-wrap: break-word;'>5.52</td><td style='text-align: center; word-wrap: break-word;'>114.0</td><td style='text-align: center; word-wrap: break-word;'>17.64</td><td style='text-align: center; word-wrap: break-word;'>18.95</td><td style='text-align: center; word-wrap: break-word;'>0.65</td><td style='text-align: center; word-wrap: break-word;'>4.53</td><td style='text-align: center; word-wrap: break-word;'>112.2</td><td style='text-align: center; word-wrap: break-word;'>17.34</td><td style='text-align: center; word-wrap: break-word;'>18.64</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>011</td><td style='text-align: center; word-wrap: break-word;'>2000</td><td style='text-align: center; word-wrap: break-word;'>524</td><td style='text-align: center; word-wrap: break-word;'>0.56</td><td style='text-align: center; word-wrap: break-word;'>3.90</td><td style='text-align: center; word-wrap: break-word;'>117.1</td><td style='text-align: center; word-wrap: break-word;'>18.14</td><td style='text-align: center; word-wrap: break-word;'>19.44</td><td style='text-align: center; word-wrap: break-word;'>0.46</td><td style='text-align: center; word-wrap: break-word;'>3.20</td><td style='text-align: center; word-wrap: break-word;'>115.2</td><td style='text-align: center; word-wrap: break-word;'>17.84</td><td style='text-align: center; word-wrap: break-word;'>19.14</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>100</td><td style='text-align: center; word-wrap: break-word;'>1000</td><td style='text-align: center; word-wrap: break-word;'>262</td><td style='text-align: center; word-wrap: break-word;'>0.39</td><td style='text-align: center; word-wrap: break-word;'>2.76</td><td style='text-align: center; word-wrap: break-word;'>120.1</td><td style='text-align: center; word-wrap: break-word;'>18.64</td><td style='text-align: center; word-wrap: break-word;'>19.94</td><td style='text-align: center; word-wrap: break-word;'>0.32</td><td style='text-align: center; word-wrap: break-word;'>2.26</td><td style='text-align: center; word-wrap: break-word;'>118.3</td><td style='text-align: center; word-wrap: break-word;'>18.34</td><td style='text-align: center; word-wrap: break-word;'>19.65</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>101</td><td style='text-align: center; word-wrap: break-word;'>500</td><td style='text-align: center; word-wrap: break-word;'>131</td><td style='text-align: center; word-wrap: break-word;'>0.28</td><td style='text-align: center; word-wrap: break-word;'>1.95</td><td style='text-align: center; word-wrap: break-word;'>123.1</td><td style='text-align: center; word-wrap: break-word;'>19.14</td><td style='text-align: center; word-wrap: break-word;'>20.44</td><td style='text-align: center; word-wrap: break-word;'>0.23</td><td style='text-align: center; word-wrap: break-word;'>1.61</td><td style='text-align: center; word-wrap: break-word;'>121.2</td><td style='text-align: center; word-wrap: break-word;'>18.83</td><td style='text-align: center; word-wrap: break-word;'>20.14</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>110</td><td style='text-align: center; word-wrap: break-word;'>250</td><td style='text-align: center; word-wrap: break-word;'>65</td><td style='text-align: center; word-wrap: break-word;'>0.20</td><td style='text-align: center; word-wrap: break-word;'>1.38</td><td style='text-align: center; word-wrap: break-word;'>126.1</td><td style='text-align: center; word-wrap: break-word;'>19.64</td><td style='text-align: center; word-wrap: break-word;'>20.95</td><td style='text-align: center; word-wrap: break-word;'>0.16</td><td style='text-align: center; word-wrap: break-word;'>1.13</td><td style='text-align: center; word-wrap: break-word;'>124.3</td><td style='text-align: center; word-wrap: break-word;'>19.34</td><td style='text-align: center; word-wrap: break-word;'>20.65</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>111</td><td style='text-align: center; word-wrap: break-word;'>n/a</td><td style='text-align: center; word-wrap: break-word;'>n/a</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td></tr></table>

(1) At least 1000 consecutive readings were used to calculate the RMS and peak-to-peak noise values in this table.

<div style="text-align: center;"><div style="text-align: center;">Table 4. Input-Referred Noise ( $ \mu V_{RMS} $,  $ \mu V_{PP} $) in Normal Mode 5-V Analog Supply and 4.5-V Reference $ ^{(1)} $</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td rowspan="2">DR BITS OF CONFIG1\nREGISTER</td><td rowspan="2">OUTPUT DATA\nRATE (SPS)</td><td rowspan="2">-3-dB BANDWIDTH (Hz)</td><td colspan="5">PGA\nGAIN = 24</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ \mu V_{RMS} $</td><td style='text-align: center; word-wrap: break-word;'>$ \mu V_{PP} $</td><td style='text-align: center; word-wrap: break-word;'>DYNAMIC\nRANGE (dB)</td><td style='text-align: center; word-wrap: break-word;'>NOISE-FREE\nBITS</td><td style='text-align: center; word-wrap: break-word;'>ENOB</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>000</td><td style='text-align: center; word-wrap: break-word;'>16000</td><td style='text-align: center; word-wrap: break-word;'>4193</td><td style='text-align: center; word-wrap: break-word;'>1.66</td><td style='text-align: center; word-wrap: break-word;'>11.64</td><td style='text-align: center; word-wrap: break-word;'>98.0</td><td style='text-align: center; word-wrap: break-word;'>14.98</td><td style='text-align: center; word-wrap: break-word;'>16.28</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>001</td><td style='text-align: center; word-wrap: break-word;'>8000</td><td style='text-align: center; word-wrap: break-word;'>2096</td><td style='text-align: center; word-wrap: break-word;'>0.80</td><td style='text-align: center; word-wrap: break-word;'>5.57</td><td style='text-align: center; word-wrap: break-word;'>104.4</td><td style='text-align: center; word-wrap: break-word;'>16.04</td><td style='text-align: center; word-wrap: break-word;'>17.35</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>010</td><td style='text-align: center; word-wrap: break-word;'>4000</td><td style='text-align: center; word-wrap: break-word;'>1048</td><td style='text-align: center; word-wrap: break-word;'>0.56</td><td style='text-align: center; word-wrap: break-word;'>3.94</td><td style='text-align: center; word-wrap: break-word;'>107.4</td><td style='text-align: center; word-wrap: break-word;'>16.54</td><td style='text-align: center; word-wrap: break-word;'>17.84</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>011</td><td style='text-align: center; word-wrap: break-word;'>2000</td><td style='text-align: center; word-wrap: break-word;'>524</td><td style='text-align: center; word-wrap: break-word;'>0.40</td><td style='text-align: center; word-wrap: break-word;'>2.79</td><td style='text-align: center; word-wrap: break-word;'>110.4</td><td style='text-align: center; word-wrap: break-word;'>17.04</td><td style='text-align: center; word-wrap: break-word;'>18.35</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>100</td><td style='text-align: center; word-wrap: break-word;'>1000</td><td style='text-align: center; word-wrap: break-word;'>262</td><td style='text-align: center; word-wrap: break-word;'>0.28</td><td style='text-align: center; word-wrap: break-word;'>1.97</td><td style='text-align: center; word-wrap: break-word;'>113.5</td><td style='text-align: center; word-wrap: break-word;'>17.54</td><td style='text-align: center; word-wrap: break-word;'>18.85</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>101</td><td style='text-align: center; word-wrap: break-word;'>500</td><td style='text-align: center; word-wrap: break-word;'>131</td><td style='text-align: center; word-wrap: break-word;'>0.20</td><td style='text-align: center; word-wrap: break-word;'>1.39</td><td style='text-align: center; word-wrap: break-word;'>116.5</td><td style='text-align: center; word-wrap: break-word;'>18.04</td><td style='text-align: center; word-wrap: break-word;'>19.35</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>110</td><td style='text-align: center; word-wrap: break-word;'>250</td><td style='text-align: center; word-wrap: break-word;'>65</td><td style='text-align: center; word-wrap: break-word;'>0.14</td><td style='text-align: center; word-wrap: break-word;'>0.98</td><td style='text-align: center; word-wrap: break-word;'>119.5</td><td style='text-align: center; word-wrap: break-word;'>18.54</td><td style='text-align: center; word-wrap: break-word;'>19.85</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>111</td><td style='text-align: center; word-wrap: break-word;'>n/a</td><td style='text-align: center; word-wrap: break-word;'>n/a</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td><td style='text-align: center; word-wrap: break-word;'>—</td></tr></table>

(1) At least 1000 consecutive readings were used to calculate the RMS and peak-to-peak noise values in this table.

## 9 Detailed Description

### 9.1 Overview

The ADS1299-x is a low-noise, low-power, multichannel, simultaneously-sampling, 24-bit, delta-sigma ( $ \Delta\Sigma $) analog-to-digital converter (ADC) with an integrated programmable gain amplifier (PGA). These devices integrate various EEG-specific functions that makes the family well-suited for scalable electrocardiogram (ECG), electroencephalography (EEG) applications. These devices can also be used in high-performance, multichannel, data acquisition systems by powering down the ECG or EEG-specific circuitry.

The devices have a highly-programmable multiplexer that allows for temperature, supply, input short, and bias measurements. Additionally, the multiplexer allows any input electrodes to be programmed as the patient reference drive. The PGA gain can be chosen from one of seven settings (1, 2, 4, 6, 8, 12, and 24). The ADCs in the device offer data rates from 250 SPS to 16 kSPS. Communication to the device is accomplished using an SPI-compatible interface. The device provides four general-purpose input/output (GPIO) pins for general use. Multiple devices can be synchronized using the START pin.

The internal reference generates a low noise 4.5 V internal voltage when enabled and the internal oscillator generates a 2.048-MHz clock when enabled. The versatile patient bias drive block allows the average of any electrode combination to be chosen in order to generate the patient drive signal. Lead-off detection can be accomplished by using a current source or sink. A one-time, in-band, lead-off option and a continuous, out-of-band, internal lead-off option are available.

### 9.2 Functional Block Diagram

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//33d5c90c-d097-45d0-8607-d38d78bb339f/markdown_0/imgs/img_in_chart_box_103_198_1114_1366.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A46Z%2F-1%2F%2F54a91db81e8092eb468d041668457d74dc27a4af22011a2e41f27670d7d6c1e4" alt="Image" width="82%" /></div>


### 9.3 Feature Description

This section contains details of the ADS1299-x internal functional elements. The analog blocks are discussed first, followed by the digital interface. Blocks implementing EEG-specific functions are covered at the end of this section.

Throughout this document,  $ f_{CLK} $ denotes the CLK pin signal frequency,  $ t_{CLK} $ denotes the CLK pin signal period,  $ f_{DR} $ denotes the output data rate,  $ t_{DR} $ denotes the output data time period, and  $ f_{MOD} $ denotes the frequency at which the modulator samples the input.

#### 9.3.1 Analog Functionality

##### 9.3.1.1 Input Multiplexer

The ADS1299-x input multiplexers are very flexible and provide many configurable signal-switching options. Figure 18 shows the multiplexer on a single channel of the device. Note that the device has either four (ADS1299-4), six (ADS1299-6) or eight (ADS1299) such blocks, one for each channel. SRB1, SRB2, and BIASIN are common to all blocks. INxP and INxN are separate for each of the four, six, or eight blocks. This flexibility allows for significant device and sub-system diagnostics, calibration, and configuration. Switch setting selections for each channel by writing the appropriate values to the CHnSET[3:0] register (see the CHnSET: Individual Channel Settings section for details) using the BIAS_MEAS bit in the CONFIG3 register and the SRB1 bit in the MISC1 register (see the CONFIG3: Configuration Register 3 subsection of the Register Maps section for details). See the Input Multiplexer section for further information regarding the EEG-specific features of the multiplexer.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//33d5c90c-d097-45d0-8607-d38d78bb339f/markdown_1/imgs/img_in_image_box_106_661_1115_1295.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A47Z%2F-1%2F%2Fcf44bfea677e74b94fac51fbde7ef759c6f6677b045f46420e1ecdff46dd1dd9" alt="Image" width="82%" /></div>


Copyright © 2016, Texas Instruments Incorporated

<div style="text-align: center;"><div style="text-align: center;">(1) MAIN is equal to either MUX[2:0] = 000, MUX[2:0] = 110, or MUX[2:0] = 111.</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 18. Input Multiplexer Block for One Channel</div> </div>


### Feature Description (continued)

###### 9.3.1.1.1 Device Noise Measurements

Setting CHnSET[2:0] = 001 sets the common-mode voltage of  $ [(V_{VREFP} + V_{VREFN}) / 2] $ to both channel inputs. This setting can be used to test inherent device noise in the user system.

###### 9.3.1.1.2 Test Signals (TestP and TestN)

Setting CHnSET[2:0] = 101 provides internally-generated test signals for use in sub-system verification at power-up. This functionality allows the device internal signal chain to be tested out.

Test signals are controlled through register settings (see the CONFIG2: Configuration Register 2 subsection in the Register Maps section for details). TEST_AMP controls the signal amplitude and TEST_FREQ controls switching at the required frequency.

###### 9.3.1.1.3 Temperature Sensor (TempP, TempN)

The ADS1299-x contains an on-chip temperature sensor. This sensor uses two internal diodes with one diode having a current density 16x that of the other, as shown in Figure 19. The difference in diode current densities yields a voltage difference proportional to absolute temperature.

As a result of the low thermal resistance of the package to the printed circuit board (PCB), the internal device temperature tracks PCB temperature closely. Note that self-heating of the ADS1299-x causes a higher reading than the temperature of the surrounding PCB.

The scale factor of Equation 3 converts the temperature reading to degrees Celsius. Before using this equation, the temperature reading code must first be scaled to microvolts.

 $$  Temperature(^{\circ}C)=\left(\frac{Temperature Reading(\mu V)-145,300\mu V}{490\mu V/^{\circ}C}\right)+25^{\circ}C $$ 

Temperature Sensor Monitor

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//33d5c90c-d097-45d0-8607-d38d78bb339f/markdown_2/imgs/img_in_image_box_462_818_769_1068.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A48Z%2F-1%2F%2F973c43fc5f0d02e86e72867e24e4393e1582e46317be27f490247835761d4b58" alt="Image" width="25%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 19. Temperature Sensor Measurement in the Input</div> </div>


###### 9.3.1.1.4 Supply Measurements (MVDDP, MVDDN)

Setting CHnSET[2:0] = 011 sets the channel inputs to different supply voltages of the device. For channels 1, 2, 5, 6, 7, and 8, (MVDDP – MVDDN) is  $ [0.5 \times (AVDD + AVSS)] $.

For channels 3 and 4, (MVDDP – MVDDN) is DVDD / 4.

To avoid saturating the PGA when measuring power supplies, set the gain to 1.

###### 9.3.1.1.5 Lead-Off Excitation Signals (LoffP, LoffN)

The lead-off excitation signals are fed into the multiplexer before the switches. The comparators that detect the lead-off condition are also connected to the multiplexer block before the switches. For a detailed description of the lead-off block, see the Lead-Off Detection section.

### Feature Description (continued)

###### 9.3.1.1.6 Auxiliary Single-Ended Input

The BIASIN pin is primarily used for routing the bias signal to any electrodes in case the bias electrode falls off. However, the BIASIN pin can be used as a multiple single-ended input channel. The signal at the BIASIN pin can be measured with respect to the voltage at the BIASREF pin using any of the eight channels. This measurement is done by setting the channel multiplexer setting to '010' and the BIAS_MEAS bit of the CONFIG3 register to '1'.

##### 9.3.1.2 Analog Input

The analog inputs to the device connect directly to an integrated low-noise, low-drift, high input impedance, programmable gain amplifier. The amplifier is located following the individual channel multiplexer.

The ADS1299-x analog inputs are fully differential. The differential input voltage ( $ V_{INXP} - V_{INXN} $) can span from  $ -V_{REF} $ / gain to  $ V_{REF} $ / gain. See the Data Format section for an explanation of the correlation between the analog input and digital codes. There are two general methods of driving the ADS1299-x analog inputs: pseudo-differential or fully-differential, as shown in Figure 20, Figure 21, and Figure 22.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//6d956edc-e967-4f7c-8544-ee3cf4e5ced4/markdown_0/imgs/img_in_image_box_171_526_515_700.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A49Z%2F-1%2F%2Fb3ef751b2228e26d446940b90de84aefd9784a30835053b88ff806775bf6f7c6" alt="Image" width="28%" /></div>


<div style="text-align: center;"><div style="text-align: center;">a) Pseudo-Differential Input</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//6d956edc-e967-4f7c-8544-ee3cf4e5ced4/markdown_0/imgs/img_in_image_box_578_542_1051_706.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A49Z%2F-1%2F%2F5fea69fbe1ab3df2819f7f3def593bd4a833d7c3c228e156633093e084d8249e" alt="Image" width="38%" /></div>


<div style="text-align: center;"><div style="text-align: center;">b) Differential Input</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 20. Methods of Driving the ADS1299-x: Pseudo-Differential or Fully Differential</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//6d956edc-e967-4f7c-8544-ee3cf4e5ced4/markdown_0/imgs/img_in_image_box_173_802_541_1018.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A49Z%2F-1%2F%2F52c4b27ba30bd172a2564c88c49a2bc042adb2424dc6787469d62731d3a87ef2" alt="Image" width="30%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 21. Pseudo-Differential Input Mode</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//6d956edc-e967-4f7c-8544-ee3cf4e5ced4/markdown_0/imgs/img_in_image_box_679_803_1044_1000.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A49Z%2F-1%2F%2F82b2dc78822d46377ee032ae2436072565a336818b84e573803e6a71d190072d" alt="Image" width="29%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 22. Fully-Differential Input Mode</div> </div>


Hold the INxN pin at a common voltage, preferably at mid supply, to configure the fully differential input for a pseudo-differential signal. Swing the INxP pin around the common voltage  $ -V_{REF} $ / gain to  $ V_{REF} $ / gain and remain within the absolute maximum specifications. The common-mode voltage ( $ V_{CM} $) changes with varying signal level when the inputs are configured in pseudo-differential mode. Verify that the differential signal at the minimum and maximum points meets the common-mode input specification discussed in the Input Common-Mode Range section.

Configure the signals at INxP and INxN to be  $ 180^\circ $ out-of-phase centered around a common voltage to use a fully differential input method. Both the INxP and INxN inputs swing from the common voltage  $ + \frac{1}{2} V_{REF} $ / gain to the common voltage  $ - \frac{1}{2} V_{REF} $ / gain. The differential voltage at the maximum and minimum points is equal to  $ -V_{REF} $ / gain to  $ V_{REF} $ / gain and centered around a fixed common-mode voltage ( $ V_{CM} $). Use the ADS1299-x in a differential configuration to maximize the dynamic range of the data converter. For optimal performance, the common voltage is recommended to be set at the midpoint of the analog supplies [(AVDD + AVSS) / 2].

##### 9.3.1.3 PGA Settings and Input Range

The low-noise PGA is a differential input and output amplifier, as shown in Figure 23. The PGA has seven gain settings (1, 2, 4, 6, 8, 12, and 24) that can be set by writing to the CHnSET register (see the CHnSET: Individual Channel Settings subsection of the Register Maps section for details). The ADS1299-x has CMOS inputs and therefore has negligible current noise. Table 5 shows the typical bandwidth values for various gain settings. Note that Table 5 shows small-signal bandwidth. For large signals, performance is limited by PGA slew rate.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//6d956edc-e967-4f7c-8544-ee3cf4e5ced4/markdown_1/imgs/img_in_image_box_414_310_806_573.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A50Z%2F-1%2F%2Fb65b94ce8d8fd95d285fa9a4d47e988b9b4a1e24fde1fe8648a7940fbe6775fb" alt="Image" width="32%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 23. PGA Implementation</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Table 5. PGA Gain versus Bandwidth</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>GAIN</td><td style='text-align: center; word-wrap: break-word;'>NOMINAL BANDWIDTH AT ROOM TEMPERATURE (kHz)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>662</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>332</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>165</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>110</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>83</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>12</td><td style='text-align: center; word-wrap: break-word;'>55</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>24</td><td style='text-align: center; word-wrap: break-word;'>27</td></tr></table>

The PGA resistor string that implements the gain has 39.6 kΩ of resistance for a gain of 12. This resistance provides a current path across the PGA outputs in the presence of a differential input signal. This current is in addition to the quiescent current specified for the device in the presence of a differential signal at the input.

###### 9.3.1.3.1 Input Common-Mode Range

To stay within the linear operating range of the PGA, the input signals must meet certain requirements that are discussed in this section.

The outputs of the amplifiers in Figure 23 cannot swing closer to the supplies (AVSS and AVDD) than 200 mV. If the outputs of the amplifiers are driven to within 200 mV of the supply rails, then the amplifiers saturate and consequently become nonlinear. To prevent this nonlinear operating condition, the output voltages must not exceed the common-mode range of the front-end.

The usable input common-mode range of the front-end depends on various parameters, including the maximum differential input signal, supply voltage, PGA gain, and the 200 mV for the amplifier headroom. This range is described in Equation 4:

 $$ AVDD-0.2\ V-\left(\frac{Gain\times V_{MAX\_{D}IFF}}{2}\right)>CM>AVSS+0.2\ V+\left(\frac{Gain\times V_{MAX\_{D}IFF}}{2}\right) $$ 

where:

 $$ V_{MAX\_{D}IFF}=maximum~differential~signal~at~the~PGA~input $$ 

 $$ \mathrm{C M}=\mathrm{c o m m o n-m o d e~r a n g e} $$ 

For example:

If AVDD = 5 V, gain = 12, and  $ V_{MAX\_DIFF} = 350 \, mV $

Then 2.3 V < CM < 2.7 V

###### 9.3.1.3.2 Input Differential Dynamic Range

The differential input voltage range  $ (V_{INXP} - V_{INXN}) $ depends on the analog supply and reference used in the system. This range is shown in Equation 5.

 $$  Full-Scale~Range=\frac{\pm V_{REF}}{Gain}=\frac{2V_{REF}}{Gain} $$ 

###### 9.3.1.3.3 ADC  $ \Delta\Sigma $ Modulator

Each ADS1299-x channel has a 24-bit,  $ \Delta\Sigma $ ADC. This converter uses a second-order modulator optimized for low-noise applications. The modulator samples the input signal at the rate of  $ (f_{\mathrm{MOD}} = f_{\mathrm{CLK}} / 2) $. As in the case of any  $ \Delta\Sigma $ modulator, the device noise is shaped until  $ f_{\mathrm{MOD}} / 2 $, as shown in Figure 24. The on-chip digital decimation filters explained in the next section can be used to filter out the noise at higher frequencies. These on-chip decimation filters also provide antialias filtering. This  $ \Delta\Sigma $ converter feature drastically reduces the complexity of the analog antialiasing filters typically required with nyquist ADCs.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//6d956edc-e967-4f7c-8544-ee3cf4e5ced4/markdown_2/imgs/img_in_chart_box_391_579_854_882.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A51Z%2F-1%2F%2F6b883c58da702f14bb8674ef98320a6b18dd6b1740820bda6e61448bed001e9e" alt="Image" width="37%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 24. Modulator Noise Spectrum Up To  $ 0.5 \times f_{MOD} $</div> </div>


###### 9.3.1.3.4 Reference

Figure 25 shows a simplified block diagram of the ADS1299-x internal reference. The 4.5-V reference voltage is generated with respect to AVSS. When using the internal voltage reference, connect  $ V_{REFN} $ to AVSS.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//6d956edc-e967-4f7c-8544-ee3cf4e5ced4/markdown_2/imgs/img_in_image_box_382_1034_846_1380.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A51Z%2F-1%2F%2F7a796667817ef6547cd314a517d3b05c4c70f7d30f99434c6dc02da1e6a26005" alt="Image" width="37%" /></div>


<div style="text-align: center;"><div style="text-align: center;">(1) For  $ V_{REF} = 4.5\ V $: R1 = 9.8 kΩ, R2 = 13.4 kΩ, and R3 = 36.85 kΩ.</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 25. Internal Reference</div> </div>


The external band-limiting capacitors determine the amount of reference noise contribution. For high-end EEG systems, the capacitor values should be chosen such that the bandwidth is limited to less than 10 Hz so that the reference noise does not dominate system noise.

Alternatively, the internal reference buffer can be powered down and an external reference can be applied to VREFP. Figure 26 shows a typical external reference drive circuitry. Power-down is controlled by the PD_REFBUF bit in the CONFIG3 register. This power-down is also used to share internal references when two devices are cascaded. By default, the device wakes up in external reference mode.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//a388b980-16b9-4e54-b44b-b625aef0511a/markdown_0/imgs/img_in_image_box_199_334_1024_644.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A15Z%2F-1%2F%2Fe2d08a70e576557815cb1d4e25b0afa6a32a5026b19725f79b4620a12fa90bd4" alt="Image" width="67%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 26. External Reference Driver</div> </div>


#### 9.3.2 Digital Functionality

##### 9.3.2.1 Digital Decimation Filter

The digital filter receives the modulator output and decimates the data stream. By adjusting the amount of filtering, tradeoffs can be made between resolution and data rate: filter more for higher resolution, filter less for higher data rates. Higher data rates are typically used in EEG applications for ac lead-off detection.

The digital filter on each channel consists of a third-order sinc filter. The sinc filter decimation ratio can be adjusted by the DR bits in the CONFIG1 register (see the Register Maps section for details). This setting is a global setting that affects all channels and, therefore, all channels operate at the same data rate in a device.

###### 9.3.2.1.1 Sinc Filter Stage (sinx / x)

The sinc filter is a variable decimation rate, third-order, low-pass filter. Data are supplied to this section of the filter from the modulator at the rate of  $ f_{MOD} $. The sinc filter attenuates the modulator high-frequency noise, then decimates the data stream into parallel data. The decimation rate affects the overall converter data rate.

Equation 6 shows the scaled Z-domain transfer function of the sinc filter.

 $$ \left|\mathrm{H}(z)\right|=\left|\frac{1-\mathrm{Z}^{\mathrm{N}}}{1-\mathrm{Z}^{-1}}\right|^{\mathrm{3}} $$ 

The frequency domain transfer function of the sinc filter is shown in Equation 7.

 $$ \mathsf{H(f)}\mid=\left|\frac{\sin\left(\frac{\mathsf{N}\pi\mathsf{f}}{\mathsf{f}_{\mathsf{MOD}}}\right)}{\mathsf{N}\times\sin\left(\frac{\pi\mathsf{f}}{\mathsf{f}_{\mathsf{MOD}}}\right)}\right|^{3} $$ 

where:

 $$ N=decimation~ratio $$ 

The sinc filter has notches (or zeroes) that occur at the output data rate and multiples thereof. At these frequencies, the filter has infinite attenuation. Figure 27 shows the sinc filter frequency response and Figure 28 shows the sinc filter roll-off. With a step change at input, the filter takes  $ 3 \times t_{DR} $ to settle. After a rising edge of the START signal, the filter takes  $ t_{SETTLE} $ time to give the first data output. The settling time of the filters at various data rates are discussed in the Start subsection of the SPI Interface section. Figure 29 and Figure 30 show the filter transfer function until  $ f_{MOD} / 2 $ and  $ f_{MOD} / 16 $, respectively, at different data rates. Figure 31 shows the transfer function extended until  $ 4 \times f_{MOD} $. The ADS1299-x pass band repeats itself at every  $ f_{MOD} $. The input R-C antialasing filters in the system should be chosen such that any interference in frequencies around multiples of  $ f_{MOD} $ are attenuated sufficiently.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//a388b980-16b9-4e54-b44b-b625aef0511a/markdown_1/imgs/img_in_chart_box_175_378_543_635.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A26Z%2F-1%2F%2F58308b679e255d20cfa648c07254e2bc7fd44031d74f1ca632e3e42727590c8e" alt="Image" width="30%" /></div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//a388b980-16b9-4e54-b44b-b625aef0511a/markdown_1/imgs/img_in_chart_box_676_377_1051_633.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A28Z%2F-1%2F%2F9b377a433ccedb168296dd3705d0c43ed802e4b54cd4010af3a8d337d2a36b98" alt="Image" width="30%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 27. Sinc Filter Frequency Response</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 28. Sinc Filter Roll-Off</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//a388b980-16b9-4e54-b44b-b625aef0511a/markdown_1/imgs/img_in_chart_box_181_705_552_949.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A30Z%2F-1%2F%2F1b89a3c814d96b226490a5168895552031096e95bb159810b71c35cb1025c457" alt="Image" width="30%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 29. Transfer Function of On-Chip Decimation Filters Until  $ f_{MOD} / 2 $</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//a388b980-16b9-4e54-b44b-b625aef0511a/markdown_1/imgs/img_in_chart_box_686_706_1053_949.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A32Z%2F-1%2F%2F7701cf4bb52e654d8aba5be584de484f789b55ca931c89ad55869a1c395cb141" alt="Image" width="29%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 30. Transfer Function of On-Chip Decimation Filters Until  $ f_{MOD} $ / 16</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//a388b980-16b9-4e54-b44b-b625aef0511a/markdown_1/imgs/img_in_chart_box_434_1040_804_1284.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A33Z%2F-1%2F%2F108ff98843c1329fda0d065add7bbf85cb3ec264bba4f5756656d7e108b1a35f" alt="Image" width="30%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 31. Transfer Function of On-Chip Decimation Filters Until 4  $ f_{MOD} $ for DR[2:0] = 000 and DR[2:0] = 110</div> </div>


##### 9.3.2.2 Clock

The ADS1299-x provides two methods for device clocking: internal and external. Internal clocking is ideally suited for low-power, battery-powered systems. The internal oscillator is trimmed for accuracy at room temperature. Accuracy varies over the specified temperature range; see the Electrical Characteristics. Clock selection is controlled by the CLKSEL pin and the CLK_EN register bit.

The CLKSEL pin selects either the internal or external clock. The CLK_EN bit in the CONFIG1 register enables and disables the oscillator clock to be output in the CLK pin. A truth table for these two pins is shown in Table 6. The CLK_EN bit is useful when multiple devices are used in a daisy-chain configuration. During power-down, the external clock is recommended be shut down to save power.

<div style="text-align: center;"><div style="text-align: center;">Table 6. CLKSEL Pin and CLK_EN Bit</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>CLKSEL PIN</td><td style='text-align: center; word-wrap: break-word;'>CONFIG1.CLK_EN\nBIT</td><td style='text-align: center; word-wrap: break-word;'>CLOCK SOURCE</td><td style='text-align: center; word-wrap: break-word;'>CLK PIN STATUS</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>X</td><td style='text-align: center; word-wrap: break-word;'>External clock</td><td style='text-align: center; word-wrap: break-word;'>Input: external clock</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>Internal clock oscillator</td><td style='text-align: center; word-wrap: break-word;'>3-state</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>Internal clock oscillator</td><td style='text-align: center; word-wrap: break-word;'>Output: internal clock oscillator</td></tr></table>

##### 9.3.2.3 GPIO

The ADS1299-x has a total of four general-purpose digital I/O (GPIO) pins available in normal mode of operation. The digital I/O pins are individually configurable as either inputs or outputs through the GPIOC bits register. The GPIOD bits in the GPIO register control the pin level. When reading the GPIOD bits, the data returned are the logic level of the pins, whether they are programmed as inputs or outputs. When the GPIO pin is configured as an input, a write to the corresponding GPIOD bit has no effect. When configured as an output, a write to the GPIOD bit sets the output value.

If configured as inputs, these pins must be driven (do not float). The GPIO pins are set as inputs after power-on or after a reset. Figure 32 shows the GPIO port structure. The pins should be shorted to DGND if not used.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//a388b980-16b9-4e54-b44b-b625aef0511a/markdown_2/imgs/img_in_image_box_429_810_793_1019.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A42Z%2F-1%2F%2Fb28e56c287781ef58592a7933bd4160099f068721e044da081ef5f8ba09f72d2" alt="Image" width="29%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 32. GPIO Port Pin</div> </div>


##### 9.3.2.4 ECG and EEG Specific Features

###### 9.3.2.4.1 Input Multiplexer (Rerouting the BIAS Drive Signal)

The input multiplexer has EEG-specific functions for the bias drive signal. The BIAS signal is available at the BIASOUT pin when the appropriate channels are selected for BIAS derivation, feedback elements are installed external to the chip, and the loop is closed. This signal can either be fed after filtering or fed directly into the BIASIN pin, as shown in Figure 33. This BIASIN signal can be multiplexed into any input electrode by setting the MUX bits of the appropriate channel set registers to '110' for P-side or '111' for N-side. Figure 33 shows the BIAS signal generated from channels 1, 2, and 3 and routed to the N-side of channel 8. This feature can be used to dynamically change the electrode that is used as the reference signal to drive the patient body.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//c4369f34-1d0a-4a48-9814-c10af2926da3/markdown_0/imgs/img_in_image_box_276_392_941_1145.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A17Z%2F-1%2F%2F1fd355a94e2a63ac04e8cc3f9b05fc7715f6072df5fa56296f85407751da39f6" alt="Image" width="54%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 33. Example of BIASOUT Signal Configured to be Routed to IN8N</div> </div>


###### 9.3.2.4.2 Input Multiplexer (Measuring the BIAS Drive Signal)

Also, the BIASOUT signal can be routed to a channel (that is not used for the calculation of BIAS) for measurement. Figure 34 shows the register settings to route the BIASIN signal to channel 8. The measurement is done with respect to the voltage on the BIASREF pin. If BIASREF is chosen to be internal, then BIASREF is at  $ [(AVDD + AVSS) / 2] $. This feature is useful for debugging purposes during product development.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//c4369f34-1d0a-4a48-9814-c10af2926da3/markdown_1/imgs/img_in_image_box_173_284_1046_1156.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A27Z%2F-1%2F%2F4e6b6453e802a8175bbe7a3f132e4c19ae9f1c7bf88e80fea3c6eb5fed0cd7b9" alt="Image" width="71%" /></div>


Copyright © 2016, Texas Instruments Incorporated

<div style="text-align: center;"><div style="text-align: center;">(1) Typical values for example only.</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 34. BIASOUT Signal Configured to be Read Back by Channel 8</div> </div>


###### 9.3.2.4.3 Lead-Off Detection

Patient electrode impedances are known to decay over time. These electrode connections must be continuously monitored to verify that a suitable connection is present. The ADS1299-x lead-off detection functional block provides significant flexibility to the user to choose from various lead-off detection strategies. Though called lead-off detection, this is in fact an electrode-off detection.

The basic principle is to inject an excitation current and measure the voltage to determine if the electrode is off. As shown in the lead-off detection functional block diagram in Figure 35, this circuit provides two different methods of determining the state of the patient electrode. The methods differ in the frequency content of the excitation signal. Lead-off can be selectively done on a per channel basis using the LOFF_SENSP and LOFF_SENSN registers. Also, the internal excitation circuitry can be disabled and just the sensing circuitry can be enabled.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//c4369f34-1d0a-4a48-9814-c10af2926da3/markdown_2/imgs/img_in_image_box_138_426_1091_983.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A36Z%2F-1%2F%2Fcf0f5d864760d48e83102545044580f0539b47e54b53fb12022f0ea57486a8ad" alt="Image" width="77%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 35. Lead-Off Detection</div> </div>


####### 9.3.2.4.3.1 DC Lead-Off

In this method, the lead-off excitation is with a dc signal. The dc excitation signal can be chosen from either an external pull-up or pull-down resistor or an internal current source or sink, as shown in Figure 36. One side of the channel is pulled to supply and the other side is pulled to ground. The pull-up and pull-down current can be swapped (as shown in Figure 36b and Figure 36c) by setting the bits in the LOFF_FLIP register. In case of a current source or sink, the magnitude of the current can be set by using the ILEAD_OFF[1:0] bits in the LOFF register. The current source or sink gives larger input impedance compared to the 10-MΩ pull-up or pull-down resistor.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//8cd65ff5-0fa8-44ad-bec0-063c2bcf8855/markdown_0/imgs/img_in_image_box_223_348_478_614.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A17Z%2F-1%2F%2F58520de008df58a2b72f4213bd71bcd6cd2a819e26bfbb29d8595299feeb723b" alt="Image" width="20%" /></div>


<div style="text-align: center;"><div style="text-align: center;">a) External Pull-Up or Pull-Down Resistors</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//8cd65ff5-0fa8-44ad-bec0-063c2bcf8855/markdown_0/imgs/img_in_image_box_511_347_743_605.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A18Z%2F-1%2F%2F06e4e3d4c0b32799c6fec88943509e321a8807df17175c59d3c01343f3bd32f2" alt="Image" width="18%" /></div>


<div style="text-align: center;"><div style="text-align: center;">b) Input Current Source (LOFF_FLIP = 0)</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//8cd65ff5-0fa8-44ad-bec0-063c2bcf8855/markdown_0/imgs/img_in_image_box_778_346_1009_603.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A20Z%2F-1%2F%2Fb087db0d7f55a32615c00d4057f164d3ef6bfc1994a958b6cf1c655a44efd811" alt="Image" width="18%" /></div>


<div style="text-align: center;"><div style="text-align: center;">c) Input Current Source (LOFF_FLIP = 1)</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 36. DC Lead-Off Excitation Options</div> </div>


Sensing of the response can be done either by searching the digital output code from the device or by monitoring the input voltages with an on-chip comparator. If either electrode is off, the pull-up and pull-down resistors saturate the channel. Searching the output code determines if either the P-side or the N-side is off. To pinpoint which one is off, the comparators must be used. The input voltage is also monitored using a comparator and a 3-bit DAC whose levels are set by the COMP_TH[2:0] bits in the LOFF register. The output of the comparators are stored in the LOFF_STATP and LOFF_STATN registers. These registers are available as a part of the output data stream. (See the Data Output (DOUT) subsection of the SPI Interface section.) If dc lead-off is not used, the lead-off comparators can be powered down by setting the PD_LOFF_COMP bit in the CONFIG4 register.

An example procedure to turn on dc lead-off is given in the Lead-Off section.

####### 9.3.2.4.3.2 AC Lead-Off (One Time or Periodic)

In this method, an in-band ac signal is used for excitation. The ac signal is generated by alternatively providing a current source and sink at the input with a fixed frequency. The frequency can be chosen by the FLEAD_OFF[1:0] bits in the LOFF register. The excitation frequency is chosen to be one of the two in-band frequency selections (7.8 Hz or 31.2 Hz). This in-band excitation signal is passed through the channel and measured at the output.

Sensing of the ac signal is done by passing the signal through the channel to be digitized and then measured at the output. The ac excitation signals are introduced at a frequency that is in the band of interest. The signal can be filtered out separately and processed. By measuring the magnitude of the output at the excitation signal frequency, the electrode impedance can be calculated.

For continuous lead-off, an out-of-band ac current source or sink must be externally applied to the inputs. This signal can then be digitally processed to determine the electrode impedance.

###### 9.3.2.4.4 Bias Lead-Off

##### BIAS Lead-Off Detection During Normal Operation

During normal operation, the ADS1299-x BIAS lead-off at power-up function cannot be used because the BIAS amplifier must be powered off.

##### BIAS Lead Off Detection At Power-Up

This feature is included in the ADS1299-x for use in determining whether the bias electrode is suitably connected. At power-up, the ADS1299-x uses a current source and comparator to determine the BIAS electrode connection status, as shown in Figure 37. The reference level of the comparator is set to determine the acceptable BIAS impedance threshold.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//8cd65ff5-0fa8-44ad-bec0-063c2bcf8855/markdown_1/imgs/img_in_image_box_184_404_1041_752.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A30Z%2F-1%2F%2Fb4523bd04d2e43f0611cd3a08cbdf0a099fe497bfe799915f2de4865d7aba78c" alt="Image" width="70%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 37. BIAS Lead-Off Detection at Power-Up</div> </div>


When the BIAS amplifier is powered on, the current source has no function. Only the comparator can be used to sense the voltage at the output of the BIAS amplifier. The comparator thresholds are set by the same LOFF[7:5] bits used to set the thresholds for other negative inputs.

###### 9.3.2.4.5 Bias Drive (DC Bias Circuit)

Use the bias circuitry to counter the common-mode interference in a EEG system as a result of power lines and other sources, including fluorescent lights. The bias circuit senses the common-mode voltage of a selected set of electrodes and creates a negative feedback loop by driving the body with an inverted common-mode signal. The negative feedback loop restricts the common-mode movement to a narrow range, depending on the loop gain. Stabilizing the entire loop is specific to the individual user system based on the various poles in the loop. The ADS1299-x integrates the muxes to select the channel and an operational amplifier. All the amplifier terminals are available at the pins, allowing the user to choose the components for the feedback loop. The circuit in Figure 38 shows the overall functional connectivity for the bias circuit.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//8cd65ff5-0fa8-44ad-bec0-063c2bcf8855/markdown_2/imgs/img_in_image_box_239_374_977_1308.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A39Z%2F-1%2F%2F1f8ad373340175eff7410557b603674ecc25f20be3e005efe3d835f2a40e556e" alt="Image" width="60%" /></div>


<div style="text-align: center;"><div style="text-align: center;">(1) Typical values.</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 38. Bias Drive Amplifier Channel Selection</div> </div>


The reference voltage for the bias drive can be chosen to be internally generated [(AVDD + AVSS) / 2] or provided externally with a resistive divider. The selection of an internal versus external reference voltage for the bias loop is defined by writing the appropriate value to the BIASREF_INT bit in the CONFIG2 register.

If the bias function is not used, the amplifier can be powered down using the PD_BIAS bit (see the CONFIG3: Configuration Register 3 subsection of the Register Maps section for details). Use the PD_BIAS bit to power-down all but one of the bias amplifiers when daisy-chaining multiple ADS1299-x devices.

The BIASIN pin functionality is explained in the Input Multiplexer section. An example procedure to use the bias amplifier is shown in the Bias Drive section.

####### 9.3.2.4.5.1 Bias Configuration with Multiple Devices

Figure 39 shows multiple devices connected to the bias drive.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//11907771-1146-4d3a-874f-a010413f2057/markdown_0/imgs/img_in_chart_box_106_363_1114_565.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A17Z%2F-1%2F%2F3c7e82435f2cd625644f8cb24da433bd8c4d3d7b3dadbcea50b6db7dce4d58eb" alt="Image" width="82%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 39. BIAS Drive Connection for Multiple Devices</div> </div>


### 9.4 Device Functional Modes

#### 9.4.1 Start

Pull the START pin high for at least 2  $ t_{CLK} $ periods, or send the START command to begin conversions. When START is low and the START command has not been sent, the device does not issue a DRDY signal (conversions are halted).

When using the START command to control conversions, hold the START pin low. The ADS1299-x features two modes to control conversions: continuous mode and single-shot mode. The mode is selected by SINGLE_SHOT (bit 3 of the CONFIG4 register). In multiple device configurations, the START pin is used to synchronize devices (see the Multiple Device Configuration subsection of the SPI Interface section for more details).

##### 9.4.1.1 Settling Time

The settling time ($t_{\text{SETTLE}}$) is the time required for the converter to output fully-settled data when the START signal is pulled high. When START is pulled high, DRDY is also pulled high. The next DRDY falling edge indicates that data are ready. Figure 40 shows the timing diagram and Table 7 lists the settling time for different data rates. The settling time depends on $f_{\text{CLK}}$ and the decimation ratio (controlled by the DR[2:0] bits in the CONFIG1 register). When the initial settling time has passed, the DRDY falling edge occurs at the set data rate, $t_{\text{DR}}$. If data is not read back on DOUT and the output shift register needs to update, DRDY goes high for $4 t_{\text{CLK}}$ before returning back low indicating new data is ready. Table 7 lists the settling time as a function of $t_{\text{CLK}}$. Note that when START is held high and there is a step change in the input signal, $3 \times t_{\text{DR}}$ is required for the filter to settle to the new value. Settled data are available on the fourth DRDY pulse.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//11907771-1146-4d3a-874f-a010413f2057/markdown_0/imgs/img_in_image_box_187_1165_1031_1409.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A18Z%2F-1%2F%2Fd577426686ffffda8e12d88c6e93470f219ada11c3d30bbaf098a0ad589b0726" alt="Image" width="68%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 40. Settling Time</div> </div>


### Device Functional Modes (continued)

<div style="text-align: center;"><div style="text-align: center;">Table 7. Settling Time for Different Data Rates</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>DR[2:0]</td><td style='text-align: center; word-wrap: break-word;'>NORMAL MODE</td><td style='text-align: center; word-wrap: break-word;'>UNIT</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>000</td><td style='text-align: center; word-wrap: break-word;'>521</td><td style='text-align: center; word-wrap: break-word;'>$ t_{CLK} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>001</td><td style='text-align: center; word-wrap: break-word;'>1033</td><td style='text-align: center; word-wrap: break-word;'>$ t_{CLK} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>010</td><td style='text-align: center; word-wrap: break-word;'>2057</td><td style='text-align: center; word-wrap: break-word;'>$ t_{CLK} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>011</td><td style='text-align: center; word-wrap: break-word;'>4105</td><td style='text-align: center; word-wrap: break-word;'>$ t_{CLK} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>100</td><td style='text-align: center; word-wrap: break-word;'>8201</td><td style='text-align: center; word-wrap: break-word;'>$ t_{CLK} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>101</td><td style='text-align: center; word-wrap: break-word;'>16393</td><td style='text-align: center; word-wrap: break-word;'>$ t_{CLK} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>110</td><td style='text-align: center; word-wrap: break-word;'>32777</td><td style='text-align: center; word-wrap: break-word;'>$ t_{CLK} $</td></tr></table>

#### 9.4.2 Reset  $ \overline{RESET} $

There are two methods to reset the ADS1299-x: pull the RESET pin low, or send the RESET command. When using the RESET pin, make sure to follow the minimum pulse duration timing specifications before taking the pin back high. The RESET command takes effect on the eighth SCLK falling edge of the command. After a reset, 18  $ t_{CLK} $ cycles are required to complete initialization of the configuration registers to default states and start the conversion cycle. Note that an internal reset is automatically issued to the digital filter whenever the CONFIG1 register is set to a new value with a WREG command.

#### 9.4.3 Power-Down ( $ \overline{PWDN} $)

When  $ \overline{PWDN} $ is pulled low, all on-chip circuitry is powered down. To exit power-down mode, take the  $ \overline{PWDN} $ pin high. Upon exiting from power-down mode, the internal oscillator and the reference require time to wake up. During power-down, the external clock is recommended to be shut down to save power.

#### 9.4.4 Data Retrieval

##### 9.4.4.1 Data Ready (DRDY)

DRDY is an output signal which transitions from high to low indicating new conversion data are ready. The CS signal has no effect on the data ready signal. DRDY behavior is determined by whether the device is in RDATAC mode or the RDATA command is used to read data on demand. (See the RDATAC: Read Data Continuous and RDATA: Read Data subsections of the SPI Command Definitions section for further details).

When reading data with the RDATA command, the read operation can overlap the next  $ \overline{DRDY} $ occurrence without data corruption.

The START pin or the START command places the device either in normal data capture mode or pulse data capture mode.

Figure 41 shows the relationship between  $ \overline{DRDY} $,  $ \overline{DOUT} $, and  $ \overline{SCLK} $ during data retrieval (in case of an ADS1299). DOUT is latched out at the SCLK rising edge.  $ \overline{DRDY} $ is pulled high at the SCLK falling edge. Note that  $ \overline{DRDY} $ goes high on the first SCLK falling edge, regardless of whether data are being retrieved from the device or a command is being sent through the DIN pin.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//11907771-1146-4d3a-874f-a010413f2057/markdown_1/imgs/img_in_image_box_336_1154_885_1336.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A28Z%2F-1%2F%2F26179093bb230bf10e7196a0f7586c132eea40a3491d2e4e8b79cb0526db6a89" alt="Image" width="44%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 41.  $ \overline{DRDY} $ with Data Retrieval  $ (\overline{CS}=0) $</div> </div>


### Device Functional Modes (continued)

##### 9.4.4.2 Reading Back Data

Data retrieval can be accomplished in one of two methods:

1. RDATAC: the read data continuous command sets the device in a mode that reads data continuously without sending commands. See the RDATAC: Read Data Continuous section for more details.

2. RDATA: the read data command requires that a command is sent to the device to load the output shift register with the latest data. See the RDATA: Read Data section for more details.

Conversion data are read by shifting data out on DOUT. The MSB of the data on DOUT is clocked out on the first SCLK rising edge. DRDY returns high on the first SCLK falling edge. DIN should remain low for the entire read operation.

The number of bits in the data output depends on the number of channels and the number of bits per channel. For the 8-channel ADS1299, the number of data outputs is  $ [(24\ \text{status bits} + 24\ \text{bits} \times 8\ \text{channels}) = 216\ \text{bits}] $. The format of the 24 status bits is:  $ (1100 + \text{LOFF\_STATP} + \text{LOFF\_STATN} + \text{bits}[4:7] $ of the GPIO register). The data format for each channel data are twos complement and MSB first. When channels are powered down using the user register setting, the corresponding channel output is set to '0'. However, the channel output sequence remains the same.

The ADS1299-x also provides a multiple readback feature. Data can be read out multiple times by simply giving more SCLKs in RDATAC mode, in which case the MSB data byte repeats after reading the last byte. The DAISY_EN bit in the CONFIG1 register must be set to '1' for multiple readbacks.

#### 9.4.5 Continuous Conversion Mode

Conversions begin when the START pin is taken high or when the START command is sent. As shown in Figure 42, the DRDY output goes high when conversions are started and goes low when data are ready. Conversions continue indefinitely until the START pin is taken low or the STOP command is transmitted. When the START pin is pulled low or the STOP command is issued, the conversion in progress is allowed to complete. Figure 43 and Table 8 illustrate the required DRDY timing to the START pin or the START and STOP commands when controlling conversions in this mode. The  $ t_{SDSU} $ timing indicates when to take the START pin low or when to send the STOP command before the DRDY falling edge to halt further conversions. The  $ t_{DSHD} $ timing indicates when to take the START pin low or send the STOP command after a DRDY falling edge to complete the current conversion and halt further conversions. To keep the converter running continuously, the START pin can be permanently tied high.

When switching from Single-Shot mode to Continuous Conversion mode, bring the START signal low and back high or send a STOP command followed by a START command. This conversion mode is ideal for applications that require a fixed continuous stream of conversions results.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//11907771-1146-4d3a-874f-a010413f2057/markdown_2/imgs/img_in_image_box_322_1009_896_1231.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A37Z%2F-1%2F%2F6f0cb0b4dec76d7ab0db3719ccd917e8667f19cbc886cc2b4a5617e597eafd0a" alt="Image" width="46%" /></div>


<div style="text-align: center;"><div style="text-align: center;">(1) START and STOP commands take effect on the seventh SCLK falling edge.</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 42. Continuous Conversion Mode</div> </div>


Device Functional Modes (continued)

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//66d7d48b-c971-416a-8288-4b7d4df6a8da/markdown_0/imgs/img_in_image_box_419_200_803_353.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A17Z%2F-1%2F%2F4bbb7aa6f9a044b86c6e9664a3577cf0ae14af3a160fc93ca5e188d5259c9311" alt="Image" width="31%" /></div>


<div style="text-align: center;"><div style="text-align: center;">(1) START and STOP commands take effect on the seventh SCLK falling edge at the end of the command.</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 43. START to  $ \overline{DRDY} $ Timing</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Table 8. Timing Characteristics for Figure 43 $ ^{(1)} $</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td colspan="2"></td><td style='text-align: center; word-wrap: break-word;'>MIN</td><td style='text-align: center; word-wrap: break-word;'>UNIT</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ t_{SDSU} $</td><td style='text-align: center; word-wrap: break-word;'>START pin low or STOP command to  $ \overline{DRDY} $ setup time to halt further conversions</td><td style='text-align: center; word-wrap: break-word;'>16</td><td style='text-align: center; word-wrap: break-word;'>$ t_{CLK} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ t_{DSHD} $</td><td style='text-align: center; word-wrap: break-word;'>START pin low or STOP command to complete current conversion</td><td style='text-align: center; word-wrap: break-word;'>16</td><td style='text-align: center; word-wrap: break-word;'>$ t_{CLK} $</td></tr></table>

(1) START and STOP commands take effect on the seventh SCLK falling edge at the end of the command.

#### 9.4.6 Single-Shot Mode

Single-shot mode is enabled by setting the SINGLE_SHOT bit in the CONFIG4 register to '1'. In single-shot mode, the ADS1299-x performs a single conversion when the START pin is taken high or when the START command is sent. As shown in Figure 44, when a conversion is complete, DRDY goes low and further conversions are stopped. Regardless of whether the conversion data are read or not, DRDY remains low. To begin a new conversion, take the START pin low and then back high, or send the START command again. When switching from Continuous Conversion mode to Single-Shot mode, bring the START signal low and back high or send a STOP command followed by a START command.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//66d7d48b-c971-416a-8288-4b7d4df6a8da/markdown_0/imgs/img_in_image_box_161_821_1059_977.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A18Z%2F-1%2F%2Ff23cf5e7f6a86f478c5945bf037e68117fcc6bd26a30629e6cb750ed98cadf7e" alt="Image" width="73%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 44. DRDY with No Data Retrieval in Single-Shot Mode</div> </div>


This conversion mode is ideal for applications that require non-standard or non-continuous data rates. Issuing a START command or toggling the START pin high resets the digital filter, effectively dropping the data rate by a factor of four. This mode leaves the system more susceptible to aliasing effects, requiring more complex analog or digital filtering. Loading on the host processor increases because the processor must toggle the START pin or send a START command to initiate a new conversion cycle.

### 9.5 Programming

#### 9.5.1 Data Format

The device provides 24 bits of data in binary twos complement format. The size of one code (LSB) is calculated using Equation 8.

 $$ \mathrm{1~LSB}=(2\times V_{REF}~/~Gain)~/~2^{24}=+FS~/~2^{23} $$ 

A positive full-scale input produces an output code of 7FFFFFFh and the negative full-scale input produces an output code of 800000h. The output clips at these codes for signals exceeding full-scale. Table 9 summarizes the ideal output codes for different input signals. All 24 bits toggle when the analog input is at positive or negative full-scale.

<div style="text-align: center;"><div style="text-align: center;">Table 9. Ideal Output Code versus Input Signal</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>INPUT SIGNAL,  $ V_{IN} $ (INxP - INxN)</td><td style='text-align: center; word-wrap: break-word;'>IDEAL OUTPUT CODE $ ^{(1)} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>≥ FS</td><td style='text-align: center; word-wrap: break-word;'>7FFFFFh</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>+FS /  $ (2^{23} - 1) $</td><td style='text-align: center; word-wrap: break-word;'>000001h</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>000000h</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>-FS /  $ (2^{23} - 1) $</td><td style='text-align: center; word-wrap: break-word;'>FFFFFh</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>≤ -FS  $ (2^{23} / 2^{23} - 1) $</td><td style='text-align: center; word-wrap: break-word;'>800000h</td></tr></table>

(1) Excludes effects of noise, linearity, offset, and gain error.

#### 9.5.2 SPI Interface

The SPI-compatible serial interface consists of four signals:  $ \overline{CS} $, SCLK, DIN, and DOUT. The interface reads conversion data, reads and writes registers, and controls ADS1299-x operation. The data-ready output,  $ \overline{DRDY} $ (see the Data Ready ( $ \overline{DRDY} $) section), is used as a status signal to indicate when data are ready.  $ \overline{DRDY} $ goes low when new data are available.

##### 9.5.2.1 Chip Select  $ \overline{CS} $

The  $ \overline{CS} $ pin activates SPI communication.  $ \overline{CS} $ must be low before data transactions and must stay low for the entire SPI communication period. When  $ \overline{CS} $ is high, the DOUT pin enters a high-impedance state. Therefore, reading and writing to the serial interface are ignored and the serial interface is reset.  $ \overline{DRDY} $ pin operation is independent of  $ \overline{CS} $.  $ \overline{DRDY} $ still indicates that a new conversion has completed and is forced high as a response to SCLK, even if  $ \overline{CS} $ is high.

Taking CS high deactivates only the SPI communication with the device and the serial interface is reset. Data conversion continues and the  $ \underline{\text{DRDY}} $ signal can be monitored to check if a new conversion result  $ \underline{\text{is}} $ ready. A master device monitoring the  $ \underline{\text{DRDY}} $ signal can select the appropriate slave device by pulling the CS pin low. After the serial communication is finished, always wait four or more  $ t_{CLK} $ cycles before taking CS high.

##### 9.5.2.2 Serial Clock (SCLK)

SCLK provides the clock for serial communication. SCLK is a Schmitt-trigger input, but TI recommends keeping SCLK as free from noise as possible to prevent glitches from inadvertently shifting the data. Data are shifted into DIN on the falling edge of SCLK and shifted out of DOUT on the rising edge of SCLK.

The absolute maximum SCLK limit is specified in Figure 1. When shifting in commands with SCLK, make sure that the entire set of SCLKs is issued to the device. Failure to do so can result in the device serial interface being placed into an unknown state requiring CS to be taken high to recover.

For a single device, the minimum speed required for SCLK depends on the number of channels, number of bits of resolution, and output data rate. (For multiple cascaded devices, see the Cascaded Mode subsection of the Multiple Device Configuration section.)

For example, if the ADS1299 is used in a 500-SPS mode (8 channels, 24-bit resolution), the minimum SCLK speed is 110 kHz.

Data retrieval can be accomplished either by placing the device in RDATAC mode or by issuing an RDATA command for data on demand. The SCLK rate limitation in Equation 9 applies to RDATAC. For the RDATA command, the limitation applies if data must be read in between two consecutive DRDY signals. Equation 9 assumes that there are no other commands issued in between data captures.

 $$ t_{SCLK}<\frac{t_{DR}-4t_{CLK}}{N_{BITS}\times N_{CHANNEL S}+24} $$ 

##### 9.5.2.3 Data Input (DIN)

DIN is used along with SCLK to send data to the device. Data on DIN are shifted into the device on the falling edge of SCLK.

The communication of this device is full-duplex in nature. The device monitors commands shifted in even when data are being shifted out. Data that are present in the output shift register are shifted out when sending in a command. Therefore, make sure that whatever is being sent on the DIN pin is valid when shifting out data. When no command is to be sent to the device when reading out data, send the NOP command on DIN. Make sure that the  $ t_{SDECODE} $ timing is met in the Sending Multi-Byte Commands section when sending multiple byte commands on DIN.

##### 9.5.2.4 Data Output (DOUT)

DOUT is used with SCLK to read conversion and register data from the device. Data are clocked out on the rising edge of SCLK, MSB first. DOUT goes to a high-impedance state when CS is high. Figure 45 shows the ADS1299 data output protocol.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//66d7d48b-c971-416a-8288-4b7d4df6a8da/markdown_2/imgs/img_in_image_box_197_678_1025_913.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A36Z%2F-1%2F%2Ff9c3233ce63b8d148a2cdb27445f520c55a3526c66b4e96fe6670790b84ceed2" alt="Image" width="67%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 45. SPI Bus Data Output</div> </div>


#### 9.5.3 SPI Command Definitions

The ADS1299-x provides flexible configuration control. The commands, summarized in Table 10, control and configure device operation. The commands are  $ \underline{\text{stand-alone}} $, except for the register read and write operations that require a second command byte plus data.  $ \underline{\text{CS}} $ can be taken high or held low between commands but must stay low for the entire command operation (especially for multi-byte commands). System commands and the RDATA command are decoded by the device on the seventh SCLK falling edge. The register read and write  $ \underline{\text{commands}} $ are decoded on the eighth SCLK falling edge. Be sure to follow SPI timing requirements when pulling  $ \underline{\text{CS}} $ high after issuing a command.

<div style="text-align: center;"><div style="text-align: center;">Table 10. Command Definitions</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>COMMAND</td><td style='text-align: center; word-wrap: break-word;'>DESCRIPTION</td><td style='text-align: center; word-wrap: break-word;'>FIRST BYTE</td><td style='text-align: center; word-wrap: break-word;'>SECOND BYTE</td></tr><tr><td colspan="4">System Commands</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>WAKEUP</td><td style='text-align: center; word-wrap: break-word;'>Wake-up from standby mode</td><td style='text-align: center; word-wrap: break-word;'>0000 0010 (02h)</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>STANDBY</td><td style='text-align: center; word-wrap: break-word;'>Enter standby mode</td><td style='text-align: center; word-wrap: break-word;'>0000 0100 (04h)</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>RESET</td><td style='text-align: center; word-wrap: break-word;'>Reset the device</td><td style='text-align: center; word-wrap: break-word;'>0000 0110 (06h)</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>START</td><td style='text-align: center; word-wrap: break-word;'>Start and restart (synchronize) conversions</td><td style='text-align: center; word-wrap: break-word;'>0000 1000 (08h)</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>STOP</td><td style='text-align: center; word-wrap: break-word;'>Stop conversion</td><td style='text-align: center; word-wrap: break-word;'>0000 1010 (0Ah)</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td colspan="4">Data Read Commands</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>RDATAC</td><td style='text-align: center; word-wrap: break-word;'>Enable Read Data Continuous mode.\nThis mode is the default mode at power-up. $ ^{(1)} $</td><td style='text-align: center; word-wrap: break-word;'>0001 0000 (10h)</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>SDATAC</td><td style='text-align: center; word-wrap: break-word;'>Stop Read Data Continuously mode</td><td style='text-align: center; word-wrap: break-word;'>0001 0001 (11h)</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>RDATA</td><td style='text-align: center; word-wrap: break-word;'>Read data by command; supports multiple read back.</td><td style='text-align: center; word-wrap: break-word;'>0001 0010 (12h)</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td colspan="4">Register Read Commands</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>RREG</td><td style='text-align: center; word-wrap: break-word;'>Read n nnnn registers starting at address r rrrr</td><td style='text-align: center; word-wrap: break-word;'>001r rrrr (2xh) $ ^{(2)} $</td><td style='text-align: center; word-wrap: break-word;'>000n nnnn $ ^{(2)} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>WREG</td><td style='text-align: center; word-wrap: break-word;'>Write n nnnn registers starting at address r rrrr</td><td style='text-align: center; word-wrap: break-word;'>010r rrrr (4xh) $ ^{(2)} $</td><td style='text-align: center; word-wrap: break-word;'>000n nnnn $ ^{(2)} $</td></tr></table>

(1) When in RDATAC mode, the RREG command is ignored.

(2)  $ n_{nnnn} = \text{number of registers to be read or written} - 1 $. For example, to read or write three registers, set  $ n_{nnnn} = 0 $ (0010).  $ r_{rrrr} = \text{starting register address for read or write commands} $.

##### 9.5.3.1 Sending Multi-Byte Commands

The ADS1299-x serial interface decodes commands in bytes and requires  $ 4 \, t_{CLK} $ cycles to decode and execute. Therefore, when sending multi-byte commands (such as RREG or WREG), a  $ 4 \, t_{CLK} $ period must separate the end of one byte (or command) and the next.

Assuming CLK is 2.048 MHz, then  $ t_{SDECODE} $ (4  $ t_{CLK} $) is 1.96  $ \mu $s. When SCLK is 16 MHz, one byte can be transferred in 500 ns. This byte transfer time does not meet the  $ t_{SDECODE} $ specification; therefore, a delay must be inserted so the end of the second byte arrives 1.46  $ \mu $s later. If SCLK is 4 MHz, one byte is transferred in 2  $ \mu $s. Because this transfer time exceeds the  $ t_{SDECODE} $ specification, the processor can send subsequent bytes without delay. In this later scenario, the serial port can be programmed to move from single-byte transfers per cycle to multiple bytes.

##### 9.5.3.2 WAKEUP: Exit STANDBY Mode

The WAKEUP command exits low-power standby mode; see the STANDBY: Enter STANDBY Mode subsection of the SPI Command Definitions section. Time is required when exiting standby mode (see the Electrical Characteristics for details). There are no SCLK rate restrictions for this command and can be issued at any time. Any following commands must be sent after a delay of 4  $ t_{CLK} $ cycles.

##### 9.5.3.3 STANDBY: Enter STANDBY Mode

The STANDBY command enters low-power standby mode. All parts of the circuit are shut down except for the reference section. The standby mode power consumption is specified in the Electrical Characteristics. There are no SCLK rate restrictions for this command and can be issued at any time. Do not send any other commands other than the wakeup command after the device enters standby mode.

##### 9.5.3.4 RESET: Reset Registers to Default Values

The RESET command resets the digital filter cycle and returns all register settings to default values. See the Reset (RESET) subsection of the SPI Interface section for more details. There are no SCLK rate restrictions for this command and can be issued at any time. 18  $ t_{CLK} $ cycles are required to execute the RESET command. Avoid sending any commands during this time.

##### 9.5.3.5 START: Start Conversions

The START command starts data conversions. Tie the START pin low to control conversions by command. If conversions are in progress, this command has no effect. The STOP command stops conversions. If the START command is immediately followed by a STOP command, then there must be a  $ 4-t_{CLK} $ cycle delay between them. When the START command is sent to the device, keep the START pin low until the STOP command is issued. (See the Start subsection of the SPI Interface section for more details.) There are no SCLK rate restrictions for this command and can be issued at any time.

##### 9.5.3.6 STOP: Stop Conversions

The STOP command stops conversions. Tie the START pin low to control conversions by command. When the STOP command is sent, the conversion in progress completes and further conversions are stopped. If conversions are already stopped, this command has no effect. There are no SCLK rate restrictions for this command and can be issued at any time.

##### 9.5.3.7 RDATAC: Read Data Continuous

The RDATAC command enables conversion data output on each  $ \overline{\text{DRDY}} $ without the need to issue subsequent read data commands. This mode places the conversion data in the output register and may be shifted out directly. The read data continuous mode is the device default mode; the device defaults to this mode on power-up.

RDATAC mode is cancelled by the Stop Read Data Continuous command. If the device is in RDATAC mode, a SDATAC command must be issued before any other commands can be sent to the device. There are no SCLK rate restrictions for this command. However, subsequent data retrieval SCLKs or the SDATAC command should wait at least 4  $ t_{CLK} $ cycles before completion (see the Sending Multi-Byte Commands section). RDATAC timing is illustrated in Figure 46. As depicted in Figure 46, there is a keep out zone of 4  $ t_{CLK} $ cycles around the DRDY pulse where this command cannot be issued in. If no data are retrieved from the device, DOUT and DRDY behave similarly in this mode. To retrieve data from the device after the RDATAC command is issued, make sure either the START pin is high or the START command is issued. Figure 46 shows the recommended way to use the RDATAC command. RDATAC is ideally-suited for applications such as data loggers or recorders, where registers are set one time and do not need to be reconfigured.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//bcb6cbae-10dd-4cb7-97a7-f890afc2c4a0/markdown_1/imgs/img_in_image_box_106_1007_1117_1303.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A25Z%2F-1%2F%2F1e8500ba95980bc3a8150e96e234989411e9ecc5863d3089c6d66b5880dba927" alt="Image" width="82%" /></div>


<div style="text-align: center;"><div style="text-align: center;">(1)  $ t_{UPDATE} = 4 / f_{CLK} $. Do not read data during this time.</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 46. RDATAC Usage</div> </div>


##### 9.5.3.8 SDATAC: Stop Read Data Continuous

The SDATAC command cancels the Read Data Continuous mode. There are no SCLK rate restrictions for this command, but the next command must wait for  $ 4 \, t_{CLK} $ cycles before completion.

##### 9.5.3.9 RDATA: Read Data

The RDATA command loads the output shift register with the latest data when not in Read Data Continuous mode. Issue this command after DRDY goes low to read the conversion result. There are no SCLK rate restrictions for this command, and there is no wait time needed for the subsequent commands or data retrieval SCLKs. To retrieve data from the device after the RDATA command is issued, make sure either the START pin is high or the START command is issued. When reading data with the RDATA command, the read operation can overlap the next DRDY occurrence without data corruption. Figure 47 shows the recommended way to use the RDATA command. RDATA is best suited for ECG- and EEG-type systems, where register settings must be read or changed often between conversion cycles.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//bcb6cbae-10dd-4cb7-97a7-f890afc2c4a0/markdown_2/imgs/img_in_image_box_105_476_1117_761.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A34Z%2F-1%2F%2F2af8041ea105106a82fa3d93ca922e11b844f2d3229d89d38044b2a68f7b347f" alt="Image" width="82%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 47. RDATA Usage</div> </div>


##### 9.5.3.10 RREG: Read From Register

This command reads register data. The Register Read command is a two-byte command followed by the register data output. The first byte contains the command and register address. The second command byte specifies the number of registers to read - 1.

First command byte: 001rrrrr, where rrrr is the starting register address.

Second command byte: 000n nnnn, where n nnnn is the number of registers to read - 1.

The 17th SCLK rising edge of the operation clocks out the MSB of the first register, as shown in Figure 48. When the device is in read data continuous mode, an SDATAC command must be issued before the RREG command can be issued. The RREG command can be issued any time. However, because this command is a multi-byte command, there are SCLK rate restrictions depending on how the SCLKs are issued to meet the  $ t_{SDECODE} $ timing. See the Serial Clock (SCLK) subsection of the SPI Interface section for more details. Note that CS must be low for the entire command.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ed4d3acd-420e-48db-ad8d-2d994df88624/markdown_0/imgs/img_in_image_box_270_474_951_670.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A17Z%2F-1%2F%2Fe0979805bfd7e62935409f5a5d6f0ecd00d37788ff4e5f3b9a68dab0d88cee39" alt="Image" width="55%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 48. RREG Command Example: Read Two Registers Starting from Register 00h (ID Register) (BYTE 1 = 0010 0000, BYTE 2 = 0000 0001)</div> </div>


##### 9.5.3.11 WREG: Write to Register

This command writes register data. The Register Write command is a two-byte command followed by the register data input. The first byte contains the command and register address. The second command byte specifies the number of registers to write - 1.

First command byte: 010r rrrr, where r rrrr is the starting register address.

Second command byte: 000n nnnn, where n nnnn is the number of registers to write -1.

After the command bytes, the register data follows (in MSB-first format), as shown in Figure 49. The WREG command can be issued any time. However, because this command is a multi-byte command, there are SCLK rate restrictions depending on how the SCLKs are issued to meet the  $ t_{SDECODE} $ timing. See the Serial Clock (SCLK) subsection of the SPI Interface section for more details. Note that CS must be low for the entire command.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ed4d3acd-420e-48db-ad8d-2d994df88624/markdown_0/imgs/img_in_image_box_267_1062_956_1266.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A19Z%2F-1%2F%2F7c6244fcce375f5b985739628f10dd46f706cb1613d907fdbf1e3871af6a065f" alt="Image" width="56%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 49. WREG Command Example: Write Two Registers Starting from 00h (ID Register) (BYTE 1 = 0100 0000, BYTE 2 = 0000 0001)</div> </div>


### 9.6 Register Maps

Table 11 describes the various ADS1299-x registers.

<div style="text-align: center;"><div style="text-align: center;">Table 11. Register Assignments</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td rowspan="2">ADDRESS</td><td rowspan="2">REGISTER</td><td rowspan="2">DEFAULT SETTING</td><td colspan="8">REGISTER BITS</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td colspan="11">Read Only ID Registers</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>00h</td><td style='text-align: center; word-wrap: break-word;'>ID</td><td style='text-align: center; word-wrap: break-word;'>xxh</td><td colspan="3">REV_ID[2:0]</td><td style='text-align: center; word-wrap: break-word;'>1</td><td colspan="2">DEV_ID[1:0]</td><td colspan="2">NU_CH[1:0]</td></tr><tr><td colspan="11">Global Settings Across Channels</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>01h</td><td style='text-align: center; word-wrap: break-word;'>CONFIG1</td><td style='text-align: center; word-wrap: break-word;'>96h</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>DAISY_EN</td><td style='text-align: center; word-wrap: break-word;'>CLK_EN</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td><td colspan="3">DR[2:0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>02h</td><td style='text-align: center; word-wrap: break-word;'>CONFIG2</td><td style='text-align: center; word-wrap: break-word;'>C0h</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>INT_CAL</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>CAL_AMPO</td><td colspan="2">CAL_FREQ[1:0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>03h</td><td style='text-align: center; word-wrap: break-word;'>CONFIG3</td><td style='text-align: center; word-wrap: break-word;'>60h</td><td style='text-align: center; word-wrap: break-word;'>PD_REFBUF</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>BIAS_MEAS</td><td style='text-align: center; word-wrap: break-word;'>BIASREF_INT</td><td style='text-align: center; word-wrap: break-word;'>PD_BIAS</td><td style='text-align: center; word-wrap: break-word;'>BIAS_LOFF_SENS</td><td style='text-align: center; word-wrap: break-word;'>BIAS_STAT</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>04h</td><td style='text-align: center; word-wrap: break-word;'>LOFF</td><td style='text-align: center; word-wrap: break-word;'>00h</td><td colspan="3">COMP_TH[2:0]</td><td style='text-align: center; word-wrap: break-word;'>0</td><td colspan="2">ILEAD_OFF[1:0]</td><td colspan="2">FLEAD_OFF[1:0]</td></tr><tr><td colspan="11">Channel-Specific Settings</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>05h</td><td style='text-align: center; word-wrap: break-word;'>CH1SET</td><td style='text-align: center; word-wrap: break-word;'>61h</td><td style='text-align: center; word-wrap: break-word;'>PD1</td><td colspan="3">GAIN1[2:0]</td><td style='text-align: center; word-wrap: break-word;'>SRB2</td><td colspan="3">MUX[2:0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>06h</td><td style='text-align: center; word-wrap: break-word;'>CH2SET</td><td style='text-align: center; word-wrap: break-word;'>61h</td><td style='text-align: center; word-wrap: break-word;'>PD2</td><td colspan="3">GAIN2[2:0]</td><td style='text-align: center; word-wrap: break-word;'>SRB2</td><td colspan="3">MUX2[2:0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>07h</td><td style='text-align: center; word-wrap: break-word;'>CH3SET</td><td style='text-align: center; word-wrap: break-word;'>61h</td><td style='text-align: center; word-wrap: break-word;'>PD3</td><td colspan="3">GAIN3[2:0]</td><td style='text-align: center; word-wrap: break-word;'>SRB2</td><td colspan="3">MUX3[2:0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>08h</td><td style='text-align: center; word-wrap: break-word;'>CH4SET</td><td style='text-align: center; word-wrap: break-word;'>61h</td><td style='text-align: center; word-wrap: break-word;'>PD4</td><td colspan="3">GAIN4[2:0]</td><td style='text-align: center; word-wrap: break-word;'>SRB2</td><td colspan="3">MUX4[2:0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>09h</td><td style='text-align: center; word-wrap: break-word;'>CH5SET $ ^{(1)} $</td><td style='text-align: center; word-wrap: break-word;'>61h</td><td style='text-align: center; word-wrap: break-word;'>PD5</td><td colspan="3">GAIN5[2:0]</td><td style='text-align: center; word-wrap: break-word;'>SRB2</td><td colspan="3">MUX5[2:0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0Ah</td><td style='text-align: center; word-wrap: break-word;'>CH6SET $ ^{(1)} $</td><td style='text-align: center; word-wrap: break-word;'>61h</td><td style='text-align: center; word-wrap: break-word;'>PD6</td><td colspan="3">GAIN6[2:0]</td><td style='text-align: center; word-wrap: break-word;'>SRB2</td><td colspan="3">MUX6[2:0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0Bh</td><td style='text-align: center; word-wrap: break-word;'>CH7SET $ ^{(2)} $</td><td style='text-align: center; word-wrap: break-word;'>61h</td><td style='text-align: center; word-wrap: break-word;'>PD7</td><td colspan="3">GAIN7[2:0]</td><td style='text-align: center; word-wrap: break-word;'>SRB2</td><td colspan="3">MUX7[2:0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0Ch</td><td style='text-align: center; word-wrap: break-word;'>CH8SET $ ^{(2)} $</td><td style='text-align: center; word-wrap: break-word;'>61h</td><td style='text-align: center; word-wrap: break-word;'>PD8</td><td colspan="3">GAIN8[2:0]</td><td style='text-align: center; word-wrap: break-word;'>SRB2</td><td colspan="3">MUX8[2:0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0Dh</td><td style='text-align: center; word-wrap: break-word;'>BIAS_SENSP</td><td style='text-align: center; word-wrap: break-word;'>00h</td><td style='text-align: center; word-wrap: break-word;'>BIASP8 $ ^{(2)} $</td><td style='text-align: center; word-wrap: break-word;'>BIASP7 $ ^{(2)} $</td><td style='text-align: center; word-wrap: break-word;'>BIASP6 $ ^{(1)} $</td><td style='text-align: center; word-wrap: break-word;'>BIASP5 $ ^{(1)} $</td><td style='text-align: center; word-wrap: break-word;'>BIASP4</td><td style='text-align: center; word-wrap: break-word;'>BIASP3</td><td style='text-align: center; word-wrap: break-word;'>BIASP2</td><td style='text-align: center; word-wrap: break-word;'>BIASP1</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0Eh</td><td style='text-align: center; word-wrap: break-word;'>BIAS_SENSN</td><td style='text-align: center; word-wrap: break-word;'>00h</td><td style='text-align: center; word-wrap: break-word;'>BIASP8 $ ^{(2)} $</td><td style='text-align: center; word-wrap: break-word;'>BIASP7 $ ^{(2)} $</td><td style='text-align: center; word-wrap: break-word;'>BIASP6 $ ^{(1)} $</td><td style='text-align: center; word-wrap: break-word;'>BIASP5 $ ^{(1)} $</td><td style='text-align: center; word-wrap: break-word;'>BIASP4</td><td style='text-align: center; word-wrap: break-word;'>BIASP3</td><td style='text-align: center; word-wrap: break-word;'>BIASP2</td><td style='text-align: center; word-wrap: break-word;'>BIASP1</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0Fh</td><td style='text-align: center; word-wrap: break-word;'>LOFF_SENSP</td><td style='text-align: center; word-wrap: break-word;'>00h</td><td style='text-align: center; word-wrap: break-word;'>LOFFP8 $ ^{(2)} $</td><td style='text-align: center; word-wrap: break-word;'>LOFFP7 $ ^{(2)} $</td><td style='text-align: center; word-wrap: break-word;'>LOFFP6 $ ^{(1)} $</td><td style='text-align: center; word-wrap: break-word;'>LOFFP5 $ ^{(1)} $</td><td style='text-align: center; word-wrap: break-word;'>LOFFP4</td><td style='text-align: center; word-wrap: break-word;'>LOFFP3</td><td style='text-align: center; word-wrap: break-word;'>LOFFP2</td><td style='text-align: center; word-wrap: break-word;'>LOFFP1</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>10h</td><td style='text-align: center; word-wrap: break-word;'>LOFF_SENSN</td><td style='text-align: center; word-wrap: break-word;'>00h</td><td style='text-align: center; word-wrap: break-word;'>LOFFP8 $ ^{(2)} $</td><td style='text-align: center; word-wrap: break-word;'>LOFFP7 $ ^{(2)} $</td><td style='text-align: center; word-wrap: break-word;'>LOFFP6 $ ^{(1)} $</td><td style='text-align: center; word-wrap: break-word;'>LOFFP5 $ ^{(1)} $</td><td style='text-align: center; word-wrap: break-word;'>LOFFP4</td><td style='text-align: center; word-wrap: break-word;'>LOFFP3</td><td style='text-align: center; word-wrap: break-word;'>LOFFP2</td><td style='text-align: center; word-wrap: break-word;'>LOFFM1</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>11h</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP</td><td style='text-align: center; word-wrap: break-word;'>00h</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP8 $ ^{(2)} $</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP7 $ ^{(2)} $</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP6 $ ^{(1)} $</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP5 $ ^{(1)} $</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP4</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP3</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP2</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP1</td></tr><tr><td colspan="11">Lead-Off Status Registers (Read-Only Registers)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>12h</td><td style='text-align: center; word-wrap: break-word;'>LOFF_STATP</td><td style='text-align: center; word-wrap: break-word;'>00h</td><td style='text-align: center; word-wrap: break-word;'>IN8P_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN7P_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN6P_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN5P_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN4P_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN3P_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN2P_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN1P_OFF</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>13h</td><td style='text-align: center; word-wrap: break-word;'>LOFF_STATN</td><td style='text-align: center; word-wrap: break-word;'>00h</td><td style='text-align: center; word-wrap: break-word;'>IN8M_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN7M_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN6M_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN5M_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN4M_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN3M_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN2M_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN1M_OFF</td></tr><tr><td colspan="11">GPIO and OTHER Registers</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>14h</td><td style='text-align: center; word-wrap: break-word;'>GPIO</td><td style='text-align: center; word-wrap: break-word;'>0Fh</td><td colspan="4">GPIOD[4:1]</td><td colspan="4">GPIOC[4:1]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>15h</td><td style='text-align: center; word-wrap: break-word;'>MISC1</td><td style='text-align: center; word-wrap: break-word;'>00h</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>SRB1</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>16h</td><td style='text-align: center; word-wrap: break-word;'>MISC2</td><td style='text-align: center; word-wrap: break-word;'>00h</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>17h</td><td style='text-align: center; word-wrap: break-word;'>CONFIG4</td><td style='text-align: center; word-wrap: break-word;'>00h</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>SINGLE_SHOT</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>PD_LOFF_COMP</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr></table>

(1) Register or bit only available in the ADS1299-6 and ADS1299. Register bits set to 0h or 00h in the ADS1299-4.

(2) Register or bit only available in the ADS1299. Register bits set to 0h or 00h in the ADS1299-4 and ADS1299-6.

#### 9.6.1 User Register Description

The read-only ID control register is programmed during device manufacture to indicate device characteristics.

##### 9.6.1.1 ID: ID Control Register (address = 00h) (reset = xxh)

<div style="text-align: center;"><div style="text-align: center;">Figure 50. ID Control Register</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td colspan="3">REV_ID[2:0]</td><td style='text-align: center; word-wrap: break-word;'>1</td><td colspan="2">DEV_ID[1:0]</td><td colspan="2">NU_CH[1:0]</td></tr><tr><td colspan="2">R-xh</td><td colspan="2">R-1h</td><td colspan="2">R-3h</td><td colspan="2">R-xh</td></tr></table>

LEGEND: R/W = Read/Write; R = Read only; -n = value after reset

<div style="text-align: center;"><div style="text-align: center;">Table 12. ID Control Register Field Descriptions</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Bit</td><td style='text-align: center; word-wrap: break-word;'>Field</td><td style='text-align: center; word-wrap: break-word;'>Type</td><td style='text-align: center; word-wrap: break-word;'>Reset</td><td style='text-align: center; word-wrap: break-word;'>Description</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7:5</td><td style='text-align: center; word-wrap: break-word;'>REV_ID[2:0]</td><td style='text-align: center; word-wrap: break-word;'>R</td><td style='text-align: center; word-wrap: break-word;'>xh</td><td style='text-align: center; word-wrap: break-word;'>Reserved.\nThese bits indicate the revision of the device and are subject to change without notice.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>Reserved</td><td style='text-align: center; word-wrap: break-word;'>R</td><td style='text-align: center; word-wrap: break-word;'>1h</td><td style='text-align: center; word-wrap: break-word;'>Reserved.\nAlways read 1.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3:2</td><td style='text-align: center; word-wrap: break-word;'>DEV_ID[1:0]</td><td style='text-align: center; word-wrap: break-word;'>R</td><td style='text-align: center; word-wrap: break-word;'>3h</td><td style='text-align: center; word-wrap: break-word;'>Device Identification.\nThese bits indicate the device.\n11 : ADS1299-x</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1:0</td><td style='text-align: center; word-wrap: break-word;'>NU_CH[1:0]</td><td style='text-align: center; word-wrap: break-word;'>R</td><td style='text-align: center; word-wrap: break-word;'>xh</td><td style='text-align: center; word-wrap: break-word;'>Number of Channels.\nThese bits indicate number of channels.\n00 : 4-channel ADS1299-4\n01 : 6-channel ADS1299-6\n10 : 8-channel ADS1299</td></tr></table>

##### 9.6.1.2 CONFIG1: Configuration Register 1 (address = 01h) (reset = 96h)

This register configures the  $ \overline{DAISY\_EN} $ bit, clock, and data rate.

<div style="text-align: center;"><div style="text-align: center;">Figure 51. CONFIG1: Configuration Register 1</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>DAISY_EN</td><td style='text-align: center; word-wrap: break-word;'>CLK_EN</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>DR[2:0]</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>R/W-1h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-1h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>R/W-6h</td><td style='text-align: center; word-wrap: break-word;'></td></tr></table>

LEGEND: R/W = Read/Write; R = Read only; -n = value after reset

<div style="text-align: center;"><div style="text-align: center;">Table 13. Configuration Register 1 Field Descriptions</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Bit</td><td style='text-align: center; word-wrap: break-word;'>Field</td><td style='text-align: center; word-wrap: break-word;'>Type</td><td style='text-align: center; word-wrap: break-word;'>Reset</td><td style='text-align: center; word-wrap: break-word;'>Description</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>Reserved</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>1h</td><td style='text-align: center; word-wrap: break-word;'>Reserved\nAlways write 1h</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>DAISY_EN</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Daisy-chain or multiple readback mode\nThis bit determines which mode is enabled.\n0 : Daisy-chain mode\n1 : Multiple readback mode</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>CLK_EN</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>CLK connection $ ^{(1)} $\nThis bit determines if the internal oscillator signal is connected to the CLK pin when the CLKSEL pin = 1.\n0 : Oscillator clock output disabled\n1 : Oscillator clock output enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>4:3</td><td style='text-align: center; word-wrap: break-word;'>Reserved</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>2h</td><td style='text-align: center; word-wrap: break-word;'>Reserved\nAlways write 2h</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2:0</td><td style='text-align: center; word-wrap: break-word;'>DR[2:0]</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>6h</td><td style='text-align: center; word-wrap: break-word;'>Output data rate\nThese bits determine the output data rate of the device.  $ f_{MOD} = f_{CLK} / 2 $.\n000 :  $ f_{MOD} / 64 $ (16 kSPS)\n001 :  $ f_{MOD} / 128 $ (8 kSPS)\n010 :  $ f_{MOD} / 256 $ (4 kSPS)\n011 :  $ f_{MOD} / 512 $ (2 kSPS)\n100 :  $ f_{MOD} / 1024 $ (1 kSPS)\n101 :  $ f_{MOD} / 2048 $ (500 SPS)\n110 :  $ f_{MOD} / 4096 $ (250 SPS)\n111 : Reserved (do not use)</td></tr></table>

(1) Additional power is consumed when driving external devices.

##### 9.6.1.3 CONFIG2: Configuration Register 2 (address = 02h) (reset = C0h)

This register configures the test signal generation. See the Input Multiplexer section for more details.

<div style="text-align: center;"><div style="text-align: center;">Figure 52. CONFIG2: Configuration Register 2</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>INT_CAL</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>CAL_AMP</td><td colspan="2">CAL_FREQ[1:0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>R/W-1h</td><td style='text-align: center; word-wrap: break-word;'>R/W-1h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td colspan="2">R/W-0h</td></tr></table>

LEGEND: R/W = Read/Write; R = Read only; -n = value after reset

<div style="text-align: center;"><div style="text-align: center;">Table 14. Configuration Register 2 Field Descriptions</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Bit</td><td style='text-align: center; word-wrap: break-word;'>Field</td><td style='text-align: center; word-wrap: break-word;'>Type</td><td style='text-align: center; word-wrap: break-word;'>Reset</td><td style='text-align: center; word-wrap: break-word;'>Description</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7:5</td><td style='text-align: center; word-wrap: break-word;'>Reserved</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>6h</td><td style='text-align: center; word-wrap: break-word;'>Reserved\nAlways write 6h</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>INT_CAL</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>TEST source\nThis bit determines the source for the test signal.\n0 : Test signals are driven externally\n1 : Test signals are generated internally</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>Reserved</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Reserved\nAlways write 0h</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>CAL_AMP</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Test signal amplitude\nThese bits determine the calibration signal amplitude.\n0 : 1  $ \times $ -(VREFP - VREFN) / 2400\n1 : 2  $ \times $ -(VREFP - VREFN) / 2400</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1:0</td><td style='text-align: center; word-wrap: break-word;'>CAL_FREQ[1:0]</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Test signal frequency\nThese bits determine the calibration signal frequency.\n00 : Pulsed at  $ f_{CLK} / 2^{21} $\n01 : Pulsed at  $ f_{CLK} / 2^{20} $\n10 : Do not use\n11 : At dc</td></tr></table>

##### 9.6.1.4 CONFIG3: Configuration Register 3 (address = 03h) (reset = 60h)

Configuration register 3 configures either an internal or external reference and BIAS operation.

<div style="text-align: center;"><div style="text-align: center;">Figure 53. CONFIG3: Configuration Register 3</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>PD_REFBUF</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>BIAS_MEAS</td><td style='text-align: center; word-wrap: break-word;'>BIASREF_INT</td><td style='text-align: center; word-wrap: break-word;'>PD_BIAS</td><td style='text-align: center; word-wrap: break-word;'>BIAS_LOFF_SENS</td><td style='text-align: center; word-wrap: break-word;'>BIAS_STAT</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-1h</td><td style='text-align: center; word-wrap: break-word;'>R/W-1h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R-0h</td></tr></table>

LEGEND: R/W = Read/Write; R = Read only; -n = value after reset

<div style="text-align: center;"><div style="text-align: center;">Table 15. Configuration Register 3 Field Descriptions</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Bit</td><td style='text-align: center; word-wrap: break-word;'>Field</td><td style='text-align: center; word-wrap: break-word;'>Type</td><td style='text-align: center; word-wrap: break-word;'>Reset</td><td style='text-align: center; word-wrap: break-word;'>Description</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>PD_REFBUF</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Power-down reference buffer\nThis bit determines the power-down reference buffer state.\n0 : Power-down internal reference buffer\n1 : Enable internal reference buffer</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>6:5</td><td style='text-align: center; word-wrap: break-word;'>Reserved</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>3h</td><td style='text-align: center; word-wrap: break-word;'>Reserved\nAlways write 3h.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>BIAS_MEAS</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>BIAS measurement\nThis bit enables BIAS measurement. The BIAS signal may be measured with any channel.\n0 : Open\n1 : BIAS_IN signal is routed to the channel that has the MUX_Setting 010 ( $ V_{REF} $)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>BIASREF_INT</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>BIASREF signal\nThis bit determines the BIASREF signal source.\n0 : BIASREF signal fed externally\n1 : BIASREF signal (AVDD + AVSS) / 2 generated internally</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>PD_BIAS</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>BIAS buffer power\nThis bit determines the BIAS buffer power state.\n0 : BIAS buffer is powered down\n1 : BIAS buffer is enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>BIAS_LOFF_SENS</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>BIAS sense function\nThis bit enables the BIAS sense function.\n0 : BIAS sense is disabled\n1 : BIAS sense is enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>BIAS_STAT</td><td style='text-align: center; word-wrap: break-word;'>R</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>BIAS lead-off status\nThis bit determines the BIAS status.\n0 : BIAS is connected\n1 : BIAS is not connected</td></tr></table>

##### 9.6.1.5 LOFF: Lead-Off Control Register (address = 04h) (reset = 00h)

The lead-off control register configures the lead-off detection operation.

<div style="text-align: center;"><div style="text-align: center;">Figure 54. LOFF: Lead-Off Control Register</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td colspan="3">COMP_TH2[2:0]</td><td style='text-align: center; word-wrap: break-word;'>0</td><td colspan="2">ILEAD_OFF[1:0]</td><td colspan="2">FLEAD_OFF[1:0]</td></tr><tr><td colspan="2">R/W-0h</td><td colspan="2">R/W-0h</td><td colspan="2">R/W-0h</td><td colspan="2">R/W-0h</td></tr></table>

LEGEND: R/W = Read/Write; R = Read only; -n = value after reset

<div style="text-align: center;"><div style="text-align: center;">Table 16. Lead-Off Control Register Field Descriptions</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Bit</td><td style='text-align: center; word-wrap: break-word;'>Field</td><td style='text-align: center; word-wrap: break-word;'>Type</td><td style='text-align: center; word-wrap: break-word;'>Reset</td><td style='text-align: center; word-wrap: break-word;'>Description</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7:5</td><td style='text-align: center; word-wrap: break-word;'>COMP_TH[2:0]</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Lead-off comparator threshold\nComparator positive side\n000 : 95%\n001 : 92.5%\n010 : 90%\n011 : 87.5%\n100 : 85%\n101 : 80%\n110 : 75%\n111 : 70%\nComparator negative side\n000 : 5%\n001 : 7.5%\n010 : 10%\n011 : 12.5%\n100 : 15%\n101 : 20%\n110 : 25%\n111 : 30%</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>Reserved</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Reserved\nAlways write 0h.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3:2</td><td style='text-align: center; word-wrap: break-word;'>ILEAD_OFF[1:0]</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Lead-off current magnitude\nThese bits determine the magnitude of current for the current lead-off mode.\n00 : 6 nA\n01 : 24 nA\n10 : 6  $ \mu $A\n11 : 24  $ \mu $A</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1:0</td><td style='text-align: center; word-wrap: break-word;'>FLEAD_OFF[1:0]</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Lead-off frequency\nThese bits determine the frequency of lead-off detect for each channel.\n00 : DC lead-off detection\n01 : AC lead-off detection at 7.8 Hz ( $ f_{CLK} / 2^{{18}} $)\n10 : AC lead-off detection at 31.2 Hz ( $ f_{CLK} / 2^{{16}} $)\n11 : AC lead-off detection at  $ f_{DR} / 4 $</td></tr></table>

##### 9.6.1.6 CHnSET: Individual Channel Settings (n = 1 to 8) (address = 05h to 0Ch) (reset = 61h)

The CH[1:8]SET control register configures the power mode, PGA gain, and multiplexer settings channels. See the Input Multiplexer section for details. CH[2:8]SET are similar to CH1SET, corresponding to the respective channels.

<div style="text-align: center;"><div style="text-align: center;">Figure 55. CHnSET: Individual Channel Settings Register</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>PDn</td><td colspan="3">GAINn[2:0]</td><td style='text-align: center; word-wrap: break-word;'>SRB2</td><td colspan="3">MUXn[2:0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td colspan="3">R/W-6h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td colspan="3">R/W-0h</td></tr></table>

LEGEND: R/W = Read/Write; R = Read only; -n = value after reset

<div style="text-align: center;"><div style="text-align: center;">Table 17. Individual Channel Settings (n = 1 to 8) Field Descriptions</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Bit</td><td style='text-align: center; word-wrap: break-word;'>Field</td><td style='text-align: center; word-wrap: break-word;'>Type</td><td style='text-align: center; word-wrap: break-word;'>Reset</td><td style='text-align: center; word-wrap: break-word;'>Description</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>PDn</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Power-down\nThis bit determines the channel power mode for the corresponding channel.\n0 : Normal operation\n1 : Channel power-down.\nWhen powering down a channel, TI recommends that the channel be set to input short by setting the appropriate MUXn[2:0] = 001 of the CHnSET register.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>6:4</td><td style='text-align: center; word-wrap: break-word;'>GAINn[2:0]</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>6h</td><td style='text-align: center; word-wrap: break-word;'>PGA gain\nThese bits determine the PGA gain setting.\n000 : 1\n001 : 2\n010 : 4\n011 : 6\n100 : 8\n101 : 12\n110 : 24\n111 : Do not use</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>SRB2</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>SRB2 connection\nThis bit determines the SRB2 connection for the corresponding channel.\n0 : Open\n1 : Closed</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2:0</td><td style='text-align: center; word-wrap: break-word;'>MUXn[2:0]</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>1h</td><td style='text-align: center; word-wrap: break-word;'>Channel input\nThese bits determine the channel input selection.\n000 : Normal electrode input\n001 : Input shorted (for offset or noise measurements)\n010 : Used in conjunction with BIAS_MEAS bit for BIAS measurements.\n011 : MVDD for supply measurement\n100 : Temperature sensor\n101 : Test signal\n110 : BIAS_DRP (positive electrode is the driver)\n111 : BIAS_DRN (negative electrode is the driver)</td></tr></table>

##### 9.6.1.7 BIAS_SENSP: Bias Drive Positive Derivation Register (address = 0Dh) (reset = 00h)

This register controls the selection of the positive signals from each channel for bias voltage (BIAS) derivation. See the Bias Drive (DC Bias Circuit) section for details.

Registers bits[5:4] are not available for the ADS1299-4. Register bits[7:6] are not available for the ADS1299-4, or ADS1299-6. Set unavailable bits for the associated device to 0 when writing to the register.

<div style="text-align: center;"><div style="text-align: center;">Figure 56. BIAS_SENSP: BIAS Positive Signal Derivation Register</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>BIASP8</td><td style='text-align: center; word-wrap: break-word;'>BIASP7</td><td style='text-align: center; word-wrap: break-word;'>BIASP6</td><td style='text-align: center; word-wrap: break-word;'>BIASP5</td><td style='text-align: center; word-wrap: break-word;'>BIASP4</td><td style='text-align: center; word-wrap: break-word;'>BIASP3</td><td style='text-align: center; word-wrap: break-word;'>BIASP2</td><td style='text-align: center; word-wrap: break-word;'>BIASP1</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td></tr></table>

LEGEND: R/W = Read/Write; R = Read only; -n = value after reset

<div style="text-align: center;"><div style="text-align: center;">Table 18. BIAS Positive Signal Derivation Field Descriptions</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Bit</td><td style='text-align: center; word-wrap: break-word;'>Field</td><td style='text-align: center; word-wrap: break-word;'>Type</td><td style='text-align: center; word-wrap: break-word;'>Reset</td><td style='text-align: center; word-wrap: break-word;'>Description</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>BIASP8</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN8P to BIAS\nRoute channel 8 positive signal into BIAS derivation\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>BIASP7</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN7P to BIAS\nRoute channel 7 positive signal into BIAS derivation\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>BIASP6</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN6P to BIAS\nRoute channel 6 positive signal into BIAS derivation\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>BIASP5</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN5P to BIAS\nRoute channel 5 positive signal into BIAS derivation\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>BIASP4</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN4P to BIAS\nRoute channel 4 positive signal into BIAS derivation\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>BIASP3</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN3P to BIAS\nRoute channel 3 positive signal into BIAS derivation\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>BIASP2</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN2P to BIAS\nRoute channel 2 positive signal into BIAS channel\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>BIASP1</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN1P to BIAS\nRoute channel 1 positive signal into BIAS channel\n0 : Disabled\n1 : Enabled</td></tr></table>

##### 9.6.1.8 BIAS_SENSN: Bias Drive Negative Derivation Register (address = 0Eh) (reset = 00h)

This register controls the selection of the negative signals from each channel for bias voltage (BIAS) derivation. See the Bias Drive (DC Bias Circuit) section for details.

Registers bits[5:4] are not available for the ADS1299-4. Register bits[7:6] are not available for the ADS1299-4, or ADS1299-6. Set unavailable bits for the associated device to 0 when writing to the register.

<div style="text-align: center;"><div style="text-align: center;">Figure 57. BIAS_SENSN: BIAS Negative Signal Derivation Register</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>BIASN8</td><td style='text-align: center; word-wrap: break-word;'>BIASN7</td><td style='text-align: center; word-wrap: break-word;'>BIASN6</td><td style='text-align: center; word-wrap: break-word;'>BIASN5</td><td style='text-align: center; word-wrap: break-word;'>BIASN4</td><td style='text-align: center; word-wrap: break-word;'>BIASN3</td><td style='text-align: center; word-wrap: break-word;'>BIASN2</td><td style='text-align: center; word-wrap: break-word;'>BIASN1</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td></tr></table>

LEGEND: R/W = Read/Write; R = Read only; -n = value after reset

<div style="text-align: center;"><div style="text-align: center;">Table 19. BIAS Negative Signal Derivation Field Descriptions</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Bit</td><td style='text-align: center; word-wrap: break-word;'>Field</td><td style='text-align: center; word-wrap: break-word;'>Type</td><td style='text-align: center; word-wrap: break-word;'>Reset</td><td style='text-align: center; word-wrap: break-word;'>Description</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>BIASN8</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN8N to BIAS\nRoute channel 8 negative signal into BIAS derivation\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>BIASN7</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN7N to BIAS\nRoute channel 7 negative signal into BIAS derivation\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>BIASN6</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN6N to BIAS\nRoute channel 6 negative signal into BIAS derivation\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>BIASN5</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN5N to BIAS\nRoute channel 5 negative signal into BIAS derivation\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>BIASN4</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN4N to BIAS\nRoute channel 4 negative signal into BIAS derivation\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>BIASN3</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN3N to BIAS\nRoute channel 3 negative signal into BIAS derivation\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>BIASN2</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN2N to BIAS\nRoute channel 2 negative signal into BIAS derivation\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>BIASN1</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN1N to BIAS\nRoute channel 1 negative signal into BIAS derivation\n0 : Disabled\n1 : Enabled</td></tr></table>

##### 9.6.1.9 LOFF_SENSP: Positive Signal Lead-Off Detection Register (address = 0Fh) (reset = 00h)

This register selects the positive side from each channel for lead-off detection. See the Lead-Off Detection section for details. The LOFF_STATP register bits are only valid if the corresponding LOFF_SENSP bits are set to 1.

Registers bits[5:4] are not available for the ADS1299-4. Register bits[7:6] are not available for the ADS1299-4, or ADS1299-6. Set unavailable bits for the associated device to 0 when writing to the register.

<div style="text-align: center;"><div style="text-align: center;">Figure 58. LOFF_SENSP: Positive Signal Lead-Off Detection Register</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>LOFFP8</td><td style='text-align: center; word-wrap: break-word;'>LOFFP7</td><td style='text-align: center; word-wrap: break-word;'>LOFFP6</td><td style='text-align: center; word-wrap: break-word;'>LOFFP5</td><td style='text-align: center; word-wrap: break-word;'>LOFFP4</td><td style='text-align: center; word-wrap: break-word;'>LOFFP3</td><td style='text-align: center; word-wrap: break-word;'>LOFFP2</td><td style='text-align: center; word-wrap: break-word;'>LOFFP1</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td></tr></table>

LEGEND: R/W = Read/Write; R = Read only; -n = value after reset

<div style="text-align: center;"><div style="text-align: center;">Table 20. Positive Signal Lead-Off Detection Field Descriptions</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Bit</td><td style='text-align: center; word-wrap: break-word;'>Field</td><td style='text-align: center; word-wrap: break-word;'>Type</td><td style='text-align: center; word-wrap: break-word;'>Reset</td><td style='text-align: center; word-wrap: break-word;'>Description</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>LOFFP8</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN8P lead off\nEnable lead-off detection on IN8P\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>LOFFP7</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN7P lead off\nEnable lead-off detection on IN7P\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>LOFFP6</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN6P lead off\nEnable lead-off detection on IN6P\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>LOFFP5</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN5P lead off\nEnable lead-off detection on IN5P\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>LOFFP4</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN4P lead off\nEnable lead-off detection on IN4P\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>LOFFP3</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN3P lead off\nEnable lead-off detection on IN3P\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>LOFFP2</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN2P lead off\nEnable lead-off detection on IN2P\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>LOFFP1</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN1P lead off\nEnable lead-off detection on IN1P\n0 : Disabled\n1 : Enabled</td></tr></table>

##### 9.6.1.10 LOFF_SENS: Negative Signal Lead-Off Detection Register (address = 10h) (reset = 00h)

This register selects the negative side from each channel for lead-off detection. See the Lead-Off Detection section for details. The LOFF_STATN register bits are only valid if the corresponding LOFF_SENS ON bits are set to 1.

Registers bits[5:4] are not available for the ADS1299-4. Register bits[7:6] are not available for the ADS1299-4, or ADS1299-6. Set unavailable bits for the associated device to 0 when writing to the register.

<div style="text-align: center;"><div style="text-align: center;">Figure 59. LOFF_SENS: Negative Signal Lead-Off Detection Register</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>LOFFM8</td><td style='text-align: center; word-wrap: break-word;'>LOFFM7</td><td style='text-align: center; word-wrap: break-word;'>LOFFM6</td><td style='text-align: center; word-wrap: break-word;'>LOFFM5</td><td style='text-align: center; word-wrap: break-word;'>LOFFM4</td><td style='text-align: center; word-wrap: break-word;'>LOFFM3</td><td style='text-align: center; word-wrap: break-word;'>LOFFM2</td><td style='text-align: center; word-wrap: break-word;'>LOFFM1</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td></tr></table>

LEGEND: R/W = Read/Write; R = Read only; -n = value after reset

<div style="text-align: center;"><div style="text-align: center;">Table 21. Negative Signal Lead-Off Detection Field Descriptions</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Bit</td><td style='text-align: center; word-wrap: break-word;'>Field</td><td style='text-align: center; word-wrap: break-word;'>Type</td><td style='text-align: center; word-wrap: break-word;'>Reset</td><td style='text-align: center; word-wrap: break-word;'>Description</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>LOFFM8</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN8N lead off\nEnable lead-off detection on IN8N\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>LOFFM7</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN7N lead off\nEnable lead-off detection on IN7N\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>LOFFM6</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN6N lead off\nEnable lead-off detection on IN6N\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>LOFFM5</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN5N lead off\nEnable lead-off detection on IN5N\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>LOFFM4</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN4N lead off\nEnable lead-off detection on IN4N\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>LOFFM3</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN3N lead off\nEnable lead-off detection on IN3N\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>LOFFM2</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN2N lead off\nEnable lead-off detection on IN2N\n0 : Disabled\n1 : Enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>LOFFM1</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>IN1N lead off\nEnable lead-off detection on IN1N\n0 : Disabled\n1 : Enabled</td></tr></table>

##### 9.6.1.11 LOFF_FLIP: Lead-Off Flip Register (address = 11h) (reset = 00h)

This register controls the direction of the current used for lead-off derivation. See the Lead-Off Detection section for details.

<div style="text-align: center;"><div style="text-align: center;">Figure 60. LOFF_FLIP: Lead-Off Flip Register</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP8</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP7</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP6</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP5</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP4</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP3</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP2</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP1</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td></tr></table>

LEGEND: R/W = Read/Write; R = Read only; -n = value after reset

<div style="text-align: center;"><div style="text-align: center;">Table 22. Lead-Off Flip Register Field Descriptions</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Bit</td><td style='text-align: center; word-wrap: break-word;'>Field</td><td style='text-align: center; word-wrap: break-word;'>Type</td><td style='text-align: center; word-wrap: break-word;'>Reset</td><td style='text-align: center; word-wrap: break-word;'>Description</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP8</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 8 LOFF polarity flip\nFlip the pull-up or pull-down polarity of the current source on channel 8 for lead-off detection.\n0 : No flip = IN8P is pulled to AVDD and IN8N pulled to AVSS\n1 : Flipped = IN8P is pulled to AVSS and IN8N pulled to AVDD</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP7</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 7 LOFF polarity flip\nFlip the pull-up or pull-down polarity of the current source on channel 7 for lead-off detection.\n0 : No flip = IN7P is pulled to AVDD and IN7N pulled to AVSS\n1 : Flipped = IN7P is pulled to AVSS and IN7N pulled to AVDD</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP6</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 6 LOFF polarity flip\nFlip the pull-up or pull-down polarity of the current source on channel 6 for lead-off detection.\n0 : No flip = IN6P is pulled to AVDD and IN6N pulled to AVSS\n1 : Flipped = IN6P is pulled to AVSS and IN6N pulled to AVDD</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP5</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 5 LOFF polarity flip\nFlip the pull-up or pull-down polarity of the current source on channel 5 for lead-off detection.\n0 : No flip = IN5P is pulled to AVDD and IN5N pulled to AVSS\n1 : Flipped = IN5P is pulled to AVSS and IN5N pulled to AVDD</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP4</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 4 LOFF polarity flip\nFlip the pull-up or pull-down polarity of the current source on channel 4 for lead-off detection.\n0 : No flip = IN4P is pulled to AVDD and IN4N pulled to AVSS\n1 : Flipped = IN4P is pulled to AVSS and IN4N pulled to AVDD</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP3</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 3 LOFF polarity flip\nFlip the pull-up or pull-down polarity of the current source on channel 3 for lead-off detection.\n0 : No flip = IN3P is pulled to AVDD and IN3N pulled to AVSS\n1 : Flipped = IN3P is pulled to AVSS and IN3N pulled to AVDD</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP2</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 2 LOFF Polarity Flip\nFlip the pull-up or pull-down polarity of the current source on channel 2 for lead-off detection.\n0 : No flip = IN2P is pulled to AVDD and IN2N pulled to AVSS\n1 : Flipped = IN2P is pulled to AVSS and IN2N pulled to AVDD</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>LOFF_FLIP1</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 1 LOFF Polarity Flip\nFlip the pull-up or pull-down polarity of the current source on channel 1 for lead-off detection.\n0 : No flip = IN1P is pulled to AVDD and IN1N pulled to AVSS\n1 : Flipped = IN1P is pulled to AVSS and IN1N pulled to AVDD</td></tr></table>

##### 9.6.1.12 LOFF_STATP: Lead-Off Positive Signal Status Register (address = 12h) (reset = 00h)

This register stores the status of whether the positive electrode on each channel is on or off. See the Lead-Off Detection section for details. Ignore the LOFF_STATP values if the corresponding LOFF_SENSP bits are not set to 1.

When the LOFF_SENSEP bits are 0, the LOFF_STATP bits should be ignored.

<div style="text-align: center;"><div style="text-align: center;">Figure 61. LOFF_STATP: Lead-Off Positive Signal Status Register (Read-Only)</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>IN8P_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN7P_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN6P_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN5P_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN4P_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN3P_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN2P_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN1P_OFF</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>R-0h</td><td style='text-align: center; word-wrap: break-word;'>R-0h</td><td style='text-align: center; word-wrap: break-word;'>R-0h</td><td style='text-align: center; word-wrap: break-word;'>R-0h</td><td style='text-align: center; word-wrap: break-word;'>R-0h</td><td style='text-align: center; word-wrap: break-word;'>R-0h</td><td style='text-align: center; word-wrap: break-word;'>R-0h</td><td style='text-align: center; word-wrap: break-word;'>R-0h</td></tr></table>

LEGEND: R/W = Read/Write; R = Read only; -n = value after reset

<div style="text-align: center;"><div style="text-align: center;">Table 23. Lead-Off Positive Signal Status Field Descriptions</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Bit</td><td style='text-align: center; word-wrap: break-word;'>Field</td><td style='text-align: center; word-wrap: break-word;'>Type</td><td style='text-align: center; word-wrap: break-word;'>Reset</td><td style='text-align: center; word-wrap: break-word;'>Description</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>IN8P_OFF</td><td style='text-align: center; word-wrap: break-word;'>R</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 8 positive channel lead-off status\nStatus of whether IN8P electrode is on or off\n0 : Electrode is on\n1 : Electrode is off</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>IN7P_OFF</td><td style='text-align: center; word-wrap: break-word;'>R</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 7 positive channel lead-off status\nStatus of whether IN7P electrode is on or off\n0 : Electrode is on\n1 : Electrode is off</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>IN6P_OFF</td><td style='text-align: center; word-wrap: break-word;'>R</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 6 positive channel lead-off status\nStatus of whether IN6P electrode is on or off\n0 : Electrode is on\n1 : Electrode is off</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>IN5P_OFF</td><td style='text-align: center; word-wrap: break-word;'>R</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 5 positive channel lead-off status\nStatus of whether IN5P electrode is on or off\n0 : Electrode is on\n1 : Electrode is off</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>IN4P_OFF</td><td style='text-align: center; word-wrap: break-word;'>R</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 4 positive channel lead-off status\nStatus of whether IN4P electrode is on or off\n0 : Electrode is on\n1 : Electrode is off</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>IN3P_OFF</td><td style='text-align: center; word-wrap: break-word;'>R</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 3 positive channel lead-off status\nStatus of whether IN3P electrode is on or off\n0 : Electrode is on\n1 : Electrode is off</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>IN2P_OFF</td><td style='text-align: center; word-wrap: break-word;'>R</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 2 positive channel lead-off status\nStatus of whether IN2P electrode is on or off\n0 : Electrode is on\n1 : Electrode is off</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>IN1P_OFF</td><td style='text-align: center; word-wrap: break-word;'>R</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 1 positive channel lead-off status\nStatus of whether IN1P electrode is on or off\n0 : Electrode is on\n1 : Electrode is off</td></tr></table>

##### 9.6.1.13 LOFF_STATN: Lead-Off Negative Signal Status Register (address = 13h) (reset = 00h)

This register stores the status of whether the negative electrode on each channel is on or off. See the Lead-Off Detection section for details. Ignore the LOFF_STATN values if the corresponding LOFF_SENS $ N $ bits are not set to 1.

When the LOFF_SENSEN bits are 0, the LOFF_STATP bits should be ignored.

<div style="text-align: center;"><div style="text-align: center;">Figure 62. LOFF_STATN: Lead-Off Negative Signal Status Register (Read-Only)</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>IN8N_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN7N_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN6N_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN5N_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN4N_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN3N_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN2N_OFF</td><td style='text-align: center; word-wrap: break-word;'>IN1N_OFF</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>R-0h</td><td style='text-align: center; word-wrap: break-word;'>R-0h</td><td style='text-align: center; word-wrap: break-word;'>R-0h</td><td style='text-align: center; word-wrap: break-word;'>R-0h</td><td style='text-align: center; word-wrap: break-word;'>R-0h</td><td style='text-align: center; word-wrap: break-word;'>R-0h</td><td style='text-align: center; word-wrap: break-word;'>R-0h</td><td style='text-align: center; word-wrap: break-word;'>R-0h</td></tr></table>

LEGEND: R/W = Read/Write; R = Read only; -n = value after reset

<div style="text-align: center;"><div style="text-align: center;">Table 24. Lead-Off Negative Signal Status Field Descriptions</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Bit</td><td style='text-align: center; word-wrap: break-word;'>Field</td><td style='text-align: center; word-wrap: break-word;'>Type</td><td style='text-align: center; word-wrap: break-word;'>Reset</td><td style='text-align: center; word-wrap: break-word;'>Description</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>IN8N_OFF</td><td style='text-align: center; word-wrap: break-word;'>R</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 8 negative channel lead-off status\nStatus of whether IN8N electrode is on or off\n0 : Electrode is on\n1 : Electrode is off</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>IN7N_OFF</td><td style='text-align: center; word-wrap: break-word;'>R</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 7 negative channel lead-off status\nStatus of whether IN7N electrode is on or off\n0 : Electrode is on\n1 : Electrode is off</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>IN6N_OFF</td><td style='text-align: center; word-wrap: break-word;'>R</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 6 negative channel lead-off status\nStatus of whether IN6N electrode is on or off\n0 : Electrode is on\n1 : Electrode is off</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>IN5N_OFF</td><td style='text-align: center; word-wrap: break-word;'>R</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 5 negative channel lead-off status\nStatus of whether IN5N electrode is on or off\n0 : Electrode is on\n1 : Electrode is off</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>IN4N_OFF</td><td style='text-align: center; word-wrap: break-word;'>R</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 4 negative channel lead-off status\nStatus of whether IN4N electrode is on or off\n0 : Electrode is on\n1 : Electrode is off</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>IN3N_OFF</td><td style='text-align: center; word-wrap: break-word;'>R</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 3 negative channel lead-off status\nStatus of whether IN3N electrode is on or off\n0 : Electrode is on\n1 : Electrode is off</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>IN2N_OFF</td><td style='text-align: center; word-wrap: break-word;'>R</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 2 negative channel lead-off status\nStatus of whether IN2N electrode is on or off\n0 : Electrode is on\n1 : Electrode is off</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>IN1N_OFF</td><td style='text-align: center; word-wrap: break-word;'>R</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Channel 1 negative channel lead-off status\nStatus of whether IN1N electrode is on or off\n0 : Electrode is on\n1 : Electrode is off</td></tr></table>

##### 9.6.1.14 GPIO: General-Purpose I/O Register (address = 14h) (reset = 0Fh)

The general-purpose I/O register controls the action of the three GPIO pins. When RESP_CTRL[1:0] is in mode 01 and 11, the GPIO2, GPIO3, and GPIO4 pins are not available for use.

<div style="text-align: center;"><div style="text-align: center;">Figure 63. GPIO: General-Purpose I/O Register</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td colspan="4">GPIOD[4:1]</td><td colspan="4">GPIOC[4:1]</td></tr><tr><td colspan="4">R/W-0h</td><td colspan="4">R/W-Fh</td></tr></table>

LEGEND: R/W = Read/Write; R = Read only; -n = value after reset

<div style="text-align: center;"><div style="text-align: center;">Table 25. General-Purpose I/O Field Descriptions</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Bit</td><td style='text-align: center; word-wrap: break-word;'>Field</td><td style='text-align: center; word-wrap: break-word;'>Type</td><td style='text-align: center; word-wrap: break-word;'>Reset</td><td style='text-align: center; word-wrap: break-word;'>Description</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7:4</td><td style='text-align: center; word-wrap: break-word;'>GPIOD[4:1]</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>GPIO data\nThese bits are used to read and write data to the GPIO ports.\nWhen reading the register, the data returned correspond to the state of the GPIO external pins, whether they are programmed as inputs or as outputs. As outputs, a write to the GPIOD sets the output value. As inputs, a write to the GPIOD has no effect.\nGPIO is not available in certain respiration modes.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3:0</td><td style='text-align: center; word-wrap: break-word;'>GPIOC[4:1]</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>Fh</td><td style='text-align: center; word-wrap: break-word;'>GPIO control (corresponding GPIOD)\nThese bits determine if the corresponding GPIOD pin is an input or output.\n0 : Output\n1 : Input</td></tr></table>

##### 9.6.1.15 MISC1: Miscellaneous 1 Register (address = 15h) (reset = 00h)

This register provides the control to route the SRB1 pin to all inverting inputs of the four, six, or eight channels (ADS1299-4, ADS1299-6, or ADS1299).

<div style="text-align: center;"><div style="text-align: center;">Figure 64. MISC1: Miscellaneous 1 Register</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>SRB1</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td></tr></table>

LEGEND: R/W = Read/Write; R = Read only; -n = value after reset

<div style="text-align: center;"><div style="text-align: center;">Table 26. Miscellaneous 1 Register Field Descriptions</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Bit</td><td style='text-align: center; word-wrap: break-word;'>Field</td><td style='text-align: center; word-wrap: break-word;'>Type</td><td style='text-align: center; word-wrap: break-word;'>Reset</td><td style='text-align: center; word-wrap: break-word;'>Description</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7:6</td><td style='text-align: center; word-wrap: break-word;'>Reserved</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Reserved\nAlways write 0h</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>SRB1</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Stimulus, reference, and bias 1\nThis bit connects the SRB1 to all 4, 6, or 8 channels inverting inputs\n0 : Switches open\n1 : Switches closed</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>4:0</td><td style='text-align: center; word-wrap: break-word;'>Reserved</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Reserved\nAlways write 0h</td></tr></table>

##### 9.6.1.16 MISC2: Miscellaneous 2 (address = 16h) (reset = 00h)

This register is reserved for future use.

<div style="text-align: center;"><div style="text-align: center;">Figure 65. MISC1: Miscellaneous 1 Register</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td></tr></table>

LEGEND: R/W = Read/Write; R = Read only; -n = value after reset

<div style="text-align: center;"><div style="text-align: center;">Table 27. Miscellaneous 1 Register Field Descriptions</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Bit</td><td style='text-align: center; word-wrap: break-word;'>Field</td><td style='text-align: center; word-wrap: break-word;'>Type</td><td style='text-align: center; word-wrap: break-word;'>Reset</td><td style='text-align: center; word-wrap: break-word;'>Description</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7:0</td><td style='text-align: center; word-wrap: break-word;'>Reserved</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Reserved\nAlways write 0h</td></tr></table>

##### 9.6.1.17 CONFIG4: Configuration Register 4 (address = 17h) (reset = 00h)

This register configures the conversion mode and enables the lead-off comparators.

<div style="text-align: center;"><div style="text-align: center;">Figure 66. CONFIG4: Configuration Register 4</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>SINGLE_SHOT</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>$ \overline{PD\_LOFF\_COMP} $</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td><td style='text-align: center; word-wrap: break-word;'>R/W-0h</td></tr></table>

LEGEND: R/W = Read/Write; R = Read only; -n = value after reset

<div style="text-align: center;"><div style="text-align: center;">Table 28. Configuration Register 4 Field Descriptions</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Bit</td><td style='text-align: center; word-wrap: break-word;'>Field</td><td style='text-align: center; word-wrap: break-word;'>Type</td><td style='text-align: center; word-wrap: break-word;'>Reset</td><td style='text-align: center; word-wrap: break-word;'>Description</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7:4</td><td style='text-align: center; word-wrap: break-word;'>Reserved</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Reserved\nAlways write 0h</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>SINGLE_SHOT</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Single-shot conversion\nThis bit sets the conversion mode.\n0 : Continuous conversion mode\n1 : Single-shot mode</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>Reserved</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Reserved\nAlways write 0h</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>PD_LOFF_COMP</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Lead-off comparator power-down\nThis bit powers down the lead-off comparators.\n0 : Lead-off comparators disabled\n1 : Lead-off comparators enabled</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>Reserved</td><td style='text-align: center; word-wrap: break-word;'>R/W</td><td style='text-align: center; word-wrap: break-word;'>0h</td><td style='text-align: center; word-wrap: break-word;'>Reserved\nAlways write 0h</td></tr></table>

## 10 Applications and Implementation



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>NOTE</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Information in the following applications sections is not part of the TI component specification, and TI does not warrant its accuracy or completeness. TI&#x27;s customers are responsible for determining suitability of components for their purposes. Customers should validate and test their design implementation to confirm system functionality.</td></tr></table>

### 10.1 Application Information

#### 10.1.1 Unused Inputs and Outputs

Power down unused analog inputs and connect them directly to AVDD.

Power down the Bias amplifier if unused and float BIASOUT and BIASINV. BIASIN can also float or can be tied directly to AVSS if unused.

Tie BIASREF directly to AVSS or leave floating if unused.

Tie SRB1 and SRB2 directly to AVSS or leave them floating if unused.

Do not float unused digital inputs because excessive power-supply leakage current might result. Set the two-state mode setting pins high to DVDD or low to DGND through  $ \geq 10\text{-k}\Omega $ resistors.

Pull  $ \underline{\text{DRDY}} $ to supply using weak pullup resistor if unused.

If not daisy-chaining devices, tie DAISYIN directly to DGND.

#### 10.1.2 Setting the Device for Basic Data Capture

Figure 67 outlines the procedure to configure the device in a basic state and capture data. This procedure puts the device into a configuration that matches the parameters listed in the specifications section, in order to check if the device is working properly in the user system. Follow this procedure initially until familiar with the device settings. After this procedure has been verified, the device can be configured as needed. For details on the timings for commands, see the appropriate sections in the data sheet. Sample programming codes are added for the ECG and EEG-specific functions.

### Application Information (continued)

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//12ed6ed4-14d2-447e-932b-23f98f8244cf/markdown_1/imgs/img_in_image_box_249_194_964_1242.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A51Z%2F-1%2F%2Fbd84c4b5a32e43834fcfad201556122d3540aa094e9caed1b998500a6d5ae38e" alt="Image" width="58%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 67. Initial Flow at Power-Up</div> </div>


### Application Information (continued)

##### 10.1.2.1 Lead-Off

Sample code to set dc lead-off with pull-up and pull-down resistors on all channels.

WREG LOFF 0x13 // Comparator threshold at 95% and 5%, pullup or pulldown resistor
// dc lead-off
WREG CONFIG4 0x02 // Turn on dc lead-off comparators
WREG LOFF_SENSP 0xFF // Turn on the P-side of all channels for lead-off sensing
WREG LOFF_SENS0xFF // Turn on the N-side of all channels for lead-off sensing

Observe the status bits of the output data stream to monitor lead-off status.

##### 10.1.2.2 Bias Drive

Sample code to choose bias as an average of the first three channels.

WREG RLD_SENSP 0x07 // Select channel 1-3 P-side for RLD sensing
WREG RLD_SENSN 0x07 // Select channel 1-3 N-side for RLD sensing
WREG CONFIG3 b'x1xx 1100 // Turn on BIAS amplifier, set internal BIASREF voltage

Sample code to route the BIASOUT signal through channel 4 N-side and measure bias with channel 5. Make sure the external side to the chip BIASOUT is connected to BIASIN.

WREG CONFIG3 b'xxx1 1100 // Turn on BIAS amp, set internal BIASREF voltage, set BIAS measurement bit
WREG CH4SET b'xxxx 0111 // Route BIASIN to channel 4 N-side
WREG CH5SET b'xxxx 0010 // Route BIASIN to be measured at channel 5 w.r.t BIASREF

#### 10.1.3 Establishing the Input Common-Mode

The ADS1299-x measures fully-differential signals where the common-mode voltage point is the midpoint of the positive and negative analog input. The internal PGA restricts the common-mode input range because of the headroom required for operation. The human body is prone to common-mode drifts because noise easily couples onto the human body, similar to an antenna. These common-mode drifts may push the ADS1299-x input common-mode voltage out of the measurable range of the ADC.

If a patient-drive electrode is used by the system, the ADS1299-x includes an on-chip bias drive (BIAS) amplifier that connects to the patient drive electrode. The BIAS amplifier function is to bias the patient to maintain the other electrode common-mode voltages within the valid range. When powered on, the amplifier uses either the analog midsupply voltage, or the voltage present at the BIASREF pin, as a reference input to drive the patient to that voltage.

The ADS1299-x provides the option to use input electrode voltages as feedback to the amplifier to more effectively stabilize the output to the amplifier reference voltage by setting corresponding bits in the BIAS_SENSP and BIAS_SENSN registers. Figure 68 shows an example of a three-electrode system that leverages this technique.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//12ed6ed4-14d2-447e-932b-23f98f8244cf/markdown_2/imgs/img_in_image_box_314_1064_903_1382.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A52Z%2F-1%2F%2Fa461a29503b7b26b7c29ca69fc339a16e6af46cbf4846daa17ca8994c19d2a81" alt="Image" width="48%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 68. Setting Common-Mode Using BIAS Electrode</div> </div>


### Application Information (continued)

#### 10.1.4 Multiple Device Configuration

The ADS1299-x is designed to provide configuration flexibility when  $ \underline{\text{multiple}} $ devices are used in a system. The serial interface typically needs four signals: DIN, DOUT, SCLK, and  $ \underline{\text{CS}} $. With one additional chip select signal per device, multiple devices can be connected together. The number of signals needed to interface n devices is  $ 3 + n $.

The BIAS drive amplifiers can be daisy-chained, as explained in the Bias Configuration with Multiple Devices section. To use the internal oscillator in a daisy-chain configuration, one device must be set as the master for the clock source with the internal oscillator enabled (CLKSEL pin = 1) and the internal oscillator clock brought out of the device by setting the CLK_EN register bit to '1'. This master device clock is used as the external clock source for other devices.

When using multiple devices, the devices can be synchronized with the START signal. The delay from START to the DRDY signal is fixed for a given data rate (see the Start subsection of the SPI Interface section for more details on the settling times). Figure 69 shows the behavior of two devices when synchronized with the START signal.

There are two ways to connect multiple devices with a optimal number of interface pins: cascade mode and daisy-chain mode.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//14caeb8e-9496-485f-91db-98ea4fa18f37/markdown_0/imgs/img_in_image_box_446_600_782_826.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A51Z%2F-1%2F%2Ffcaf6379a6eb34d383d6ea6c571dd5150c81258e36f90b9cd80d8e7042e49a84" alt="Image" width="27%" /></div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//14caeb8e-9496-485f-91db-98ea4fa18f37/markdown_0/imgs/img_in_image_box_301_882_919_1089.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A51Z%2F-1%2F%2F3d5c5fae68ffeef0fb21758436f3c48162687c6a52f59473f715a534d0a3533d" alt="Image" width="50%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 69. Synchronizing Multiple Converters</div> </div>


##### 10.1.4.1 Cascaded Mode

Figure 70a illustrates a configuration with two devices cascaded together. Together, the devices create a system with 16 channels. DOUT, SCLK, and DIN are shared. Each device has its own chip select. When a device is not selected by the corresponding CS being driven to logic 1, the DOUT of this device is high-impedance. This structure allows the other device to take control of the DOUT bus. This configuration method is suitable for the majority of applications.

### Application Information (continued)

##### 10.1.4.2 Daisy-Chain Mode

Daisy-chain mode is enabled by setting the DAISY_EN bit in the CONFIG1 register. Figure 70b shows the daisy-chain configuration. In this mode SCLK, DIN, and CS are shared across multiple devices. The DOUT of the second device is connected to the DAISY_IN of the first device, thereby creating a chain. When using daisy-chain mode, the multiple readback feature is not available. Short the DAISY_IN pin to digital ground if not used. Figure 2 describes the required timing for the device shown in the configurations of Figure 70. Status and data from device 1 appear first on DOUT, followed by the status and data from device 2. The ADS1299 can be daisy-chained with a second ADS1299, an ADS1299-6, or an ADS1299-4.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//14caeb8e-9496-485f-91db-98ea4fa18f37/markdown_1/imgs/img_in_image_box_105_390_1116_775.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A52Z%2F-1%2F%2F47e5018e072f1aeaa32277996d5c9fb7fc4316cb1e3db052fc032f34a05fc18c" alt="Image" width="82%" /></div>


<div style="text-align: center;"><div style="text-align: center;">b) Daisy-Chain Configuration</div> </div>


<div style="text-align: center;"><div style="text-align: center;">(1) To reduce pin count, set the START pin low and use the START serial command to synchronize and start conversions.</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 70. Multiple Device Configurations</div> </div>


When all devices in the chain operate in the same register setting, DIN can be shared as well. This configuration reduces the SPI communication signals to four, regardless of the number of devices. The BIAS driver cannot be shared among the multiple devices and an external clock must be used because the individual devices cannot be programmed when sharing a common DIN.

Note that from Figure 2, the SCLK rising edge shifts data out of the device on DOUT. The SCLK negative edge is used to latch data into the device DAISY_IN pin down the chain. This architecture allows for a faster SCLK rate speed, but also makes the interface sensitive to board-level signal delays. The more devices in the chain, the more challenging adhering to setup and hold times becomes. A star-pattern connection of SCLK to all devices, minimizing DOUT length, and other printed circuit board (PCB) layout techniques helps. Placing delay circuits (such as buffers) between DOUT and DAISY_IN are ways to mitigate this challenge. One other option is to insert a D flip-flop between DOUT and DAISY_IN clocked on an inverted SCLK. Note also that daisy-chain mode requires some software overhead to recombine data bits spread across byte boundaries. Figure 71 shows a timing diagram for this mode.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//14caeb8e-9496-485f-91db-98ea4fa18f37/markdown_1/imgs/img_in_image_box_173_1212_1050_1399.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A52Z%2F-1%2F%2F7ed614cf5e23e3a262a59b4417ab388ce81d99de914af775fc2c1793267700a8" alt="Image" width="71%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 71. Daisy-Chain Timing</div> </div>


### Application Information (continued)

The maximum number of devices that can be daisy-chained depends on the data rate at which the device is operated at. The maximum number of devices can be approximately calculated with Equation 10.

 $$ \mathsf{N}_{\mathrm{DEVICES}}=\frac{\mathsf{f}_{\mathrm{SCLK}}}{\mathsf{f}_{\mathrm{DR}}(\mathsf{N}_{\mathrm{BITS}})(\mathsf{N}_{\mathrm{CHANNEL S}})+24} $$ 

where:

 $ N_{BITS} $ = device resolution (depending on data rate), and

 $ N_{channels} $ = number of channels in the device.

For example, when the 8-channel ADS1299 is operated at a 2-kSPS data rate with a 4-MHz  $ f_{SCLK} $, 10 devices can be daisy-chained.

### 10.2 Typical Application

The biopotential signals that are measured in electroencephalography (EEG) are small when compared to other types of biopotential signals. The ADS1299 is equipped to measure such small signals due to its extremely low input-referred noise from its high performance internal PGA. Figure 72 and Figure 73 are examples of how the ADS1299 may be configured in typical EEG measurement setups. Figure 72 shows how to measure electrode potentials in a sequential montage, whereas Figure 73 illustrates referential montage measurement connections.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//14caeb8e-9496-485f-91db-98ea4fa18f37/markdown_2/imgs/img_in_image_box_206_625_1015_1222.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A53Z%2F-1%2F%2F6fc3c7d1790275712f38c449aca516517817db58f634b6ad70883f2369a0e8ea" alt="Image" width="66%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 72. Example Schematic Using the ADS1299 in an EEG Data Acquisition Application, Sequential Montage</div> </div>


Typical Application (continued)

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ecbff5d4-504e-49cc-9cf6-f7b7fb97b506/markdown_0/imgs/img_in_image_box_104_192_1117_813.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A52Z%2F-1%2F%2F8c2fb6c5a79f3affd46e471bcf47f0c53b4884f9dc9f2c57e1781f444d5496ea" alt="Image" width="82%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 73. Example Schematic Using the ADS1299 in an EEG Data Acquisition Application, Referential Montage</div> </div>


#### 10.2.1 Design Requirements

Table 29 shows the design requirements for a typical EEG measurement system.

<div style="text-align: center;"><div style="text-align: center;">Table 29. EEG Data Acquisition Design Requirements</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>DESIGN PARAMETER</td><td style='text-align: center; word-wrap: break-word;'>VALUE</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Bandwidth</td><td style='text-align: center; word-wrap: break-word;'>1 Hz - 50 Hz</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Minimum signal bandwidth</td><td style='text-align: center; word-wrap: break-word;'>10  $ \mu V_{{pk}} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Input Impedance</td><td style='text-align: center; word-wrap: break-word;'>&gt; 10 M $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Coupling</td><td style='text-align: center; word-wrap: break-word;'>dc</td></tr></table>

#### 10.2.2 Detailed Design Procedure

Each channel on the ADS1299 is optimized to measure a separate EEG waveform. The specific connections depend on the EEG montage. The sequential montage is a configuration where each channel represents the voltage between two adjacent electrodes. For example, to measure the potential between electrode Fp1 and F7 on channel 1 of the ADS1299, route the Fp1 electrode to IN1P and the F7 electrode to IN1N. The connections for a sequential montage are illustrated in Figure 72.

Alternatively, EEG electrodes can be measured in a referential montage in which each of the electrodes is measured with respect to a single reference electrode. This montage also allows calculation of the waveforms that would have been measured in a sequential montage by finding the difference between two electrode waveforms which were measured with respect to the same electrode. The ADS1299 allows for such a configuration through the use of the SRB1 pin. The SRB1 pin on the ADS1299 may be internally routed to each channel negative input by setting the SRB1 bit in the MISC1 register. When the reference electrode is connected to the SRB1 pin and all other electrodes are connected to the respective positive channel inputs, the electrode voltages can be measured with a referential montage. The referential montage is illustrated in Figure 73. See Figure 18 for a diagram of the channel input multiplexer options.

The ADS1299 is designed to be an EEG front end such that no additional amplification or buffer stage is needed between the electrodes and ADS1299. The ADS1299 has a low-noise PGA with excellent input-referred noise performance. For certain data rate and gain settings, the ADS1299 introduces significantly less than  $ 1\ \mu V_{RMS} $ of input-referred noise to the signal chain making the device more than capable of handling the  $ 10-\mu V_{pk} $ minimum signal amplitude. ADS1299 noise performance for different PGA gains and data rate settings is listed in Table 1, Table 2, Table 3, and Table 4.

Traditional EEG data acquisition systems high-pass filter the signals in the front-end to remove dc signal content. This topology allows the signal to be amplified by a large gain so the signal can be digitized by a 12- to 16-bit ADC. The ADS1299 24-bit resolution allows the signal to be dc-coupled to the ADC because small EEG signal information can be measured in addition to a significant dc offset.

The ADS1299 channel inputs have very low input bias current allowing electrodes to be connected to the inputs of the ADS1299 with very little leakage current flowing on the patient cables. The ADS1299 has a minimum dc input impedance of 1 GΩ when the lead-off current sources are disabled and 500 MΩ typically when the lead-off current sources are enabled.

The passive components  $ R_{Filt} $ and  $ C_{Filt} $ form low-pass filters. In general, the filter is advised to be formed by using a differential capacitor  $ C_{Filt} $ that shunts the inputs rather than individual RC filters whose capacitors shunt to ground. The differential capacitor configuration significantly improves common-mode rejection because this approach removes dependence on component mismatch.

The cutoff frequency for the filter can be placed well past the data rate of the ADC because of the delta-sigma ADC filter-then-decimate topology. Take care to prevent aliasing around the first repetition of the digital decimation filter response at  $ f_{MOD} $. Assuming a 2.048-MHz  $ f_{CLK} $,  $ f_{MOD} = 1.024 $ MHz. The value of  $ R_{Fill} $ has a minimum set by technical standards for medical electronics. The capacitor value must be set to arrange the proper cutoff frequency.

If the system is likely to be exposed to high-frequency EMI, adding very small-value, common-mode capacitors to the inputs is advisable to filter high-frequency common-mode signals. If these capacitors are added, then the capacitors should be 10 or 20 times smaller than the differential capacitor to ensure their effect on CMRR is minimized.

The integrated bias amplifier serves two purposes in an EEG data acquisition system with the ADS1299. The bias amplifier provides a bias voltage that, when applied to the patient, keeps the measurement electrode common-mode voltage within the rails of the ADS1299. This scenario allows for dc coupling. In addition, the bias amplifier can be configured to provide negative common-mode feedback to the patient to cancel unwanted common-mode signals appearing on the electrodes. This feature is especially helpful because biopotential acquisition systems are notoriously prone to mains-frequency common-mode interference.

The bias amplifier is powered on by setting the PD_BIAS bit in the CONFIG3 register. Set the BIASREF_INT bit in the CONFIG3 register to input the internally generated analog mid-supply voltage the noninverting input of the bias amplifier. To enable an electrode as an input to the bias amplifier, set the corresponding bit in the BIAS_SENSP or BIAS_SENSN register.

The dc gain of the bias amplifier is determined by  $ R_{Bias} $ and the number of channel inputs enabled as inputs to the bias amplifier. The bias amplifier circuit only passes common-mode signals. Therefore, the 330-kΩ resistors at each PGA output are in parallel for common-mode signals. The bias amplifier is configured in an inverting gain scheme. The formula for determining dc gain for common-mode signals input to the bias amplifier is shown in Equation 11. The capacitor  $ C_t $ sets the bandwidth for the bias amplifier. Ensure that the amplifier has enough bandwidth to output all the intended common-mode signals.

 $$ \mathrm{\frac{V_{out}}{V_{in}}}=-\frac{R_{f}\times N}{330 k\Omega} $$ 

Another advantage to a dc-coupled EEG data acquisition system is the ability to detect when an electrode no longer makes good contact with the patient. The ADS1299 features integrated lead-off detection electronics. The Lead-Off Detection section explains how to use the lead-off feature on the ADS1299. Note that when configured in a referential montage, only use one lead-off current source with the reference electrode.

#### 10.2.3 Application Curves

Testing the capability of the ADS1299 to measure signals in the band and near the amplitude of typical EEG signals can be done with a precision signal generator. The ADS1299 was tested in a configuration like the one shown in Figure 74.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ecbff5d4-504e-49cc-9cf6-f7b7fb97b506/markdown_2/imgs/img_in_image_box_315_377_905_730.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A54Z%2F-1%2F%2F519106739ad202be59426ad1eeeb5f134e06a1a44d4055fe5c84d2190fdab35b" alt="Image" width="48%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 74. Example Schematic Using the ADS1299 in an EEG Data Acquisition Application, Referential Montage</div> </div>


The 952-kΩ and 10.3-kΩ resistors were used to attenuate the voltage from the signal source because the source could not reach the desired magnitude directly. With the voltage divider, the signal appearing at the inputs was a 3.5-μV<sub>RMS</sub>, 10-Hz sine wave. Figure 75 shows the input-referred conversion results from the ADS1299 following calibration for offset. The signal that is measured is similar to some of the smallest extracranial EEG signals that can be measured with typical EEG acquisition systems. The signal can be clearly identified. Given this measurement setup was a single-ended configuration without shielding, the measurement setup was subject to significant mains interference. A digital low-pass filter was applied to remove the interference.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ecbff5d4-504e-49cc-9cf6-f7b7fb97b506/markdown_2/imgs/img_in_chart_box_379_990_846_1314.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A54Z%2F-1%2F%2F9ef4a03f1822412c15911d96557a1b682bdbc345ec42ab4e02513a256184d981" alt="Image" width="38%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 75. ADS1299 10-Hz Input Signal Results</div> </div>


## 11 Power Supply Recommendations

The ADS1299-x has three power supplies: AVDD, AVDD1, and DVDD. For best performance, both AVDD and AVDD1 must be as quiet as possible. AVDD1 provides the supply to the charge pump block and has transients at  $ f_{CLK} $. Therefore, star connect AVDD1 to the AVDD pins and AVSS1 to the AVSS pins. AVDD and AVDD1 noise that is nonsynchronous with the ADS1299-x operation must be eliminated. Bypass each device supply with 10- $ \mu $F and 0.1- $ \mu $F solid ceramic capacitors. For best performance, place the digital circuits (DSP, microcontrollers, FPGAs, and so forth) in the system so that the return currents on those devices do not cross the analog return path of the device. Power the ADS1299-x from unipolar or bipolar supplies.

Use surface-mount, low-cost, low-profile, multilayer ceramic-type capacitors for decoupling. In most cases, the VCAP1 capacitor is also a multilayer ceramic; however, in systems where the board is subjected to high- or low-frequency vibration, install a nonferroelectric capacitor, such as a tantalum or class 1 capacitor (C0G or NPO). EIA class 2 and class 3 dielectrics such as (X7R, X5R, X8R, and so forth) are ferroelectric. The piezoelectric property of these capacitors can appear as electrical noise coming from the capacitor. When using internal reference, noise on the VCAP1 node results in performance degradation.

### 11.1 Power-Up Sequencing

Before device power up, all digital and analog inputs must be low. At the time of power up, keep all of these signals low until the power supplies have stabilized, as shown in Figure 76.

Allow time for the supply voltages to reach their final value, and then begin  $ \underline{\text{supplying}} $ the master clock signal to the CLK pin. Wait for time  $ t_{POR} $, then transmit a reset pulse using either the RESET pin or RESET command to initialize the digital portion of the chip. Issue the reset after  $ t_{POR} $ or after the VCAP1 voltage is greater than 1.1 V, whichever time is longer. Note that:

•  $ t_{POR} $ is described in Table 30.

- The VCAP1 pin charge time is set by the RC time constant set by the capacitor value on VCAP1; see Figure 25.

After releasing the RESET pin, program the configuration registers. The power-up sequence timing is shown in Table 30.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//d3f619ea-c9f5-4f25-bbf9-99360c7b3ea4/markdown_0/imgs/img_in_image_box_350_839_872_1078.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A54Z%2F-1%2F%2F87523c2aeefb43f86b60adcd0f39ae6748bbb8a9109955b67dd05527e2583750" alt="Image" width="42%" /></div>


(1) Timing to reset pulse is  $ t_{POR} $ or after  $ t_{BG} $, whichever is longer.

(2) When using an external clock,  $ t_{POR} $ timing does not start until CLK is present and valid.

<div style="text-align: center;"><div style="text-align: center;">Figure 76. Power-Up Timing Diagram</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Table 30. Timing Requirements for Figure 76</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td colspan="2"></td><td style='text-align: center; word-wrap: break-word;'>MIN</td><td style='text-align: center; word-wrap: break-word;'>MAX</td><td style='text-align: center; word-wrap: break-word;'>UNIT</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ t_{POR} $</td><td style='text-align: center; word-wrap: break-word;'>Wait after power up until reset</td><td style='text-align: center; word-wrap: break-word;'>$ 2^{18} $</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>$ t_{CLK} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>$ t_{RST} $</td><td style='text-align: center; word-wrap: break-word;'>Reset low duration</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>$ t_{CLK} $</td></tr></table>

### 11.2 Connecting the Device to Unipolar (5 V and 3.3 V) Supplies

Figure 77 illustrates the ADS1299-x connected to a unipolar supply. In this example, analog supply (AVDD) is referenced to analog ground (AVSS) and digital supply (DVDD) is referenced to digital ground (DGND).

Connecting the Device to Unipolar (5 V and 3.3 V) Supplies (continued)

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//d3f619ea-c9f5-4f25-bbf9-99360c7b3ea4/markdown_1/imgs/img_in_image_box_262_198_956_614.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A55Z%2F-1%2F%2F76e0d046760346b7a86735715a2457fdb3d2544540ac77edb148d3f754af8734" alt="Image" width="56%" /></div>


<div style="text-align: center;"><div style="text-align: center;">NOTE: Place the capacitors for supply, reference, and VCAP1 to VCAP4 as close to the package as possible.</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 77. Single-Supply Operation</div> </div>


### 11.3 Connecting the Device to Bipolar ( $ \pm2.5 $ V and 3.3 V) Supplies

Figure 78 shows the ADS1299-x connected to a bipolar supply. In this example, the analog supplies connect to the device analog supply (AVDD). This supply is referenced to the device analog return (AVSS), and the digital supply (DVDD) is referenced to the device digital ground return (DGND).

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//d3f619ea-c9f5-4f25-bbf9-99360c7b3ea4/markdown_1/imgs/img_in_image_box_265_835_958_1360.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A55Z%2F-1%2F%2Fec88983a2645180e6bbaaf6865ae944d956f9243b0d759e6658c8fd075ec0b6a" alt="Image" width="56%" /></div>


<div style="text-align: center;"><div style="text-align: center;">NOTE: Place the capacitors for supply, reference, and VCAP1 to VCAP4 as close to the package as possible.</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 78. Bipolar Supply Operation</div> </div>


## 12 Layout

### 12.1 Layout Guidelines

TI recommends employing best design practices when laying out a printed-circuit board (PCB) for both analog and digital components. This recommendation generally means that the layout separates analog components [such as ADCs, amplifiers, references, digital-to-analog converters (DACs), and analog MUXs] from digital components [such as microcontrollers, complex programmable logic devices (CPLDs), field-programmable gate arrays (FPGAs), radio frequency (RF) transceivers, universal serial bus (USB) transceivers, and switching regulators]. An example of good component placement is shown in Figure 79. Although Figure 79 provides a good example of component placement, the best placement for each application is unique to the geometries, components, and PCB fabrication capabilities employed. That is, there is no single layout that is perfect for every design and careful consideration must always be used when designing with any analog component.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//d3f619ea-c9f5-4f25-bbf9-99360c7b3ea4/markdown_2/imgs/img_in_image_box_239_456_981_667.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A56Z%2F-1%2F%2Ff0f58c8b61c3760b40547fa42c3b8ffc1bece8f35a9f2bef4fdf2cdcceb2314b" alt="Image" width="60%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 79. System Component Placement</div> </div>


The following outlines some basic recommendations for the layout of the ADS1299-x to get the best possible performance of the ADC. A good design can be ruined with a bad circuit layout.

- Separate analog and digital signals. To start, partition the board into analog and digital sections where the layout permits. Route digital lines away from analog lines. This configuration prevents digital noise from coupling back into analog signals.

• Fill void areas on signal layers with ground fill.

- The ground plane can be split into an analog plane (AGND) and digital plane (DGND), but is not necessary. Place digital signals over the digital plane, and analog signals over the analog plane. As a final step in the layout, the split between the analog and digital grounds must be connected together at the ADC.

- Provide good ground return paths. Signal return currents flow on the path of least impedance. If the ground plane is cut or has other traces that block the current from flowing right next to the signal trace, then the current must find another path to return to the source and complete the circuit. If current is forced into a longer path, the chances that the signal radiates increases. Sensitive signals are more susceptible to EMI interference.

- Use bypass capacitors on supplies to reduce high-frequency noise. Do not place vias between bypass capacitors and the active device. Placing the bypass capacitors on the same layer as close to the active device yields the best results.

- Analog inputs with differential connections must have a capacitor placed differentially across the inputs. The differential capacitors must be of high quality. The best ceramic chip capacitors are C0G (NPO), which have stable properties and low noise characteristics.

### 12.2 Layout Example

Figure 80 is an example layout of the ADS1299 requiring a minimum of two PCB layers. The example circuit is shown for either a single analog supply or a bipolar-supply connection. In this example, polygon pours are used as supply connections around the device. If a three- or four-layer PCB is used, the additional inner layers can be dedicated to route power traces. The PCB is partitioned with analog signals routed from the left, digital signals routed to the right, and power routed above and below the device.

Layout Example (continued)

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//357aceab-fb31-4886-a231-82f8ce553a6a/markdown_0/imgs/img_in_image_box_106_202_1116_834.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A54Z%2F-1%2F%2F8f7e449ecc5384174cd007c3e0f33392d9f20373d9b2412e74322edb2efc0575" alt="Image" width="82%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 80. ADS1299 Example Layout</div> </div>


## 13 器件和文档支持

### 13.1 文档支持

#### 13.1.1 相关文档

相关文档如下：

· ADS129x 用于生理信号测量的低功耗、8通道、24位模拟前端

《REF50xx 低噪声、极低漂移、高精度电压基准》

使用右腿驱动放大器改进共模抑制

《ADS1299EEG-FE EEG 前端性能演示套件》

### 13.2 相关链接

以下表格列出了快速访问链接。范围包括技术文档、支持与社区资源、工具和软件，并且可通过快速访问立刻订购。

<div style="text-align: center;"><div style="text-align: center;">表 31. 相关链接</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>器件</td><td style='text-align: center; word-wrap: break-word;'>产品文件夹</td><td style='text-align: center; word-wrap: break-word;'>立即订购</td><td style='text-align: center; word-wrap: break-word;'>技术文档</td><td style='text-align: center; word-wrap: break-word;'>工具与软件</td><td style='text-align: center; word-wrap: break-word;'>支持与社区</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299</td><td style='text-align: center; word-wrap: break-word;'>请单击此处</td><td style='text-align: center; word-wrap: break-word;'>请单击此处</td><td style='text-align: center; word-wrap: break-word;'>请单击此处</td><td style='text-align: center; word-wrap: break-word;'>请单击此处</td><td style='text-align: center; word-wrap: break-word;'>请单击此处</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-4</td><td style='text-align: center; word-wrap: break-word;'>请单击此处</td><td style='text-align: center; word-wrap: break-word;'>请单击此处</td><td style='text-align: center; word-wrap: break-word;'>请单击此处</td><td style='text-align: center; word-wrap: break-word;'>请单击此处</td><td style='text-align: center; word-wrap: break-word;'>请单击此处</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-6</td><td style='text-align: center; word-wrap: break-word;'>请单击此处</td><td style='text-align: center; word-wrap: break-word;'>请单击此处</td><td style='text-align: center; word-wrap: break-word;'>请单击此处</td><td style='text-align: center; word-wrap: break-word;'>请单击此处</td><td style='text-align: center; word-wrap: break-word;'>请单击此处</td></tr></table>

### 13.3 接收文档更新通知

如需接收文档更新通知，请访问 www.ti.com.cn 网站上的器件产品文件夹。点击右上角的提醒我（Alert me）注册后，即可每周定期收到已更改的产品信息。有关更改的详细信息，请查阅已修订文档中包含的修订历史记录。

### 13.4 社区资源

The following links connect to TI community resources. Linked contents are provided "AS IS" by the respective contributors. They do not constitute TI specifications and do not necessarily reflect TI's views; see TI's Terms of Use.

TI E2E $ ^{™} $ Online Community TI's Engineer-to-Engineer (E2E) Community. Created to foster collaboration among engineers. At e2e.ti.com, you can ask questions, share knowledge, explore ideas and help solve problems with fellow engineers.

Design Support TI's Design Support Quickly find helpful E2E forums along with design support tools and contact information for technical support.

### 13.5 商标

E2E is a trademark of Texas Instruments.

All other trademarks are the property of their respective owners.

### 13.6 静电放电警告

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//357aceab-fb31-4886-a231-82f8ce553a6a/markdown_1/imgs/img_in_image_box_107_1174_164_1232.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A55Z%2F-1%2F%2Fcbf54e438c3666b1a6ae014711fda8ca93b2c4caf9d1fddf085dba47a7c278a7" alt="Image" width="4%" /></div>


ESD 可能会损坏该集成电路。德州仪器 (TI) 建议通过适当的预防措施处理所有集成电路。如果不遵守正确的处理措施和安装程序，可能会损坏集成电路。

ESD 的损坏小至导致微小的性能降级，大至整个器件故障。精密的集成电路可能更容易受到损坏，这是因为非常细微的参数更改都可能会导致器件与其发布的规格不相符。

### 13.7 Glossary

SLYZ022 — TI Glossary.

This glossary lists and explains terms, acronyms, and definitions.

## 14 机械、封装和可订购信息

以下页中包括机械、封装和可订购信息。这些信息是针对指定器件可提供的最新数据。这些数据会在无通知且不对本文档进行修订的情况下发生改变。欲获得该数据表的浏览器版本，请查阅左侧的导航栏。

### PACKAGING INFORMATION



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Orderable part number</td><td style='text-align: center; word-wrap: break-word;'>Status (1)</td><td style='text-align: center; word-wrap: break-word;'>Material type (2)</td><td style='text-align: center; word-wrap: break-word;'>Package | Pins</td><td style='text-align: center; word-wrap: break-word;'>Package qty | Carrier</td><td style='text-align: center; word-wrap: break-word;'>RoHS (3)</td><td style='text-align: center; word-wrap: break-word;'>Lead finish/ Ball material (4)</td><td style='text-align: center; word-wrap: break-word;'>MSL rating/ Peak reflow (5)</td><td style='text-align: center; word-wrap: break-word;'>Op temp (°C)</td><td style='text-align: center; word-wrap: break-word;'>Part marking (6)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-4PAG</td><td style='text-align: center; word-wrap: break-word;'>Active</td><td style='text-align: center; word-wrap: break-word;'>Production</td><td style='text-align: center; word-wrap: break-word;'>TQFP (PAG) | 64</td><td style='text-align: center; word-wrap: break-word;'>160 | JEDEC TRAY (10+1)</td><td style='text-align: center; word-wrap: break-word;'>Yes</td><td style='text-align: center; word-wrap: break-word;'>NIPDAU</td><td style='text-align: center; word-wrap: break-word;'>Level-3-260C-168 HR</td><td style='text-align: center; word-wrap: break-word;'>-40 to 85</td><td style='text-align: center; word-wrap: break-word;'>ADS1299-4</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-4PAG.A</td><td style='text-align: center; word-wrap: break-word;'>Active</td><td style='text-align: center; word-wrap: break-word;'>Production</td><td style='text-align: center; word-wrap: break-word;'>TQFP (PAG) | 64</td><td style='text-align: center; word-wrap: break-word;'>160 | JEDEC TRAY (10+1)</td><td style='text-align: center; word-wrap: break-word;'>Yes</td><td style='text-align: center; word-wrap: break-word;'>NIPDAU</td><td style='text-align: center; word-wrap: break-word;'>Level-3-260C-168 HR</td><td style='text-align: center; word-wrap: break-word;'>-40 to 85</td><td style='text-align: center; word-wrap: break-word;'>ADS1299-4</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-4PAGR</td><td style='text-align: center; word-wrap: break-word;'>Active</td><td style='text-align: center; word-wrap: break-word;'>Production</td><td style='text-align: center; word-wrap: break-word;'>TQFP (PAG) | 64</td><td style='text-align: center; word-wrap: break-word;'>1500 | LARGE T&amp;R</td><td style='text-align: center; word-wrap: break-word;'>Yes</td><td style='text-align: center; word-wrap: break-word;'>NIPDAU</td><td style='text-align: center; word-wrap: break-word;'>Level-3-260C-168 HR</td><td style='text-align: center; word-wrap: break-word;'>-40 to 85</td><td style='text-align: center; word-wrap: break-word;'>ADS1299-4</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-4PAGR.A</td><td style='text-align: center; word-wrap: break-word;'>Active</td><td style='text-align: center; word-wrap: break-word;'>Production</td><td style='text-align: center; word-wrap: break-word;'>TQFP (PAG) | 64</td><td style='text-align: center; word-wrap: break-word;'>1500 | LARGE T&amp;R</td><td style='text-align: center; word-wrap: break-word;'>Yes</td><td style='text-align: center; word-wrap: break-word;'>NIPDAU</td><td style='text-align: center; word-wrap: break-word;'>Level-3-260C-168 HR</td><td style='text-align: center; word-wrap: break-word;'>-40 to 85</td><td style='text-align: center; word-wrap: break-word;'>ADS1299-4</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-6PAG</td><td style='text-align: center; word-wrap: break-word;'>Active</td><td style='text-align: center; word-wrap: break-word;'>Production</td><td style='text-align: center; word-wrap: break-word;'>TQFP (PAG) | 64</td><td style='text-align: center; word-wrap: break-word;'>160 | JEDEC TRAY (10+1)</td><td style='text-align: center; word-wrap: break-word;'>Yes</td><td style='text-align: center; word-wrap: break-word;'>NIPDAU</td><td style='text-align: center; word-wrap: break-word;'>Level-3-260C-168 HR</td><td style='text-align: center; word-wrap: break-word;'>-40 to 85</td><td style='text-align: center; word-wrap: break-word;'>ADS1299-6</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-6PAG.A</td><td style='text-align: center; word-wrap: break-word;'>Active</td><td style='text-align: center; word-wrap: break-word;'>Production</td><td style='text-align: center; word-wrap: break-word;'>TQFP (PAG) | 64</td><td style='text-align: center; word-wrap: break-word;'>160 | JEDEC TRAY (10+1)</td><td style='text-align: center; word-wrap: break-word;'>Yes</td><td style='text-align: center; word-wrap: break-word;'>NIPDAU</td><td style='text-align: center; word-wrap: break-word;'>Level-3-260C-168 HR</td><td style='text-align: center; word-wrap: break-word;'>-40 to 85</td><td style='text-align: center; word-wrap: break-word;'>ADS1299-6</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-6PAGR</td><td style='text-align: center; word-wrap: break-word;'>Active</td><td style='text-align: center; word-wrap: break-word;'>Production</td><td style='text-align: center; word-wrap: break-word;'>TQFP (PAG) | 64</td><td style='text-align: center; word-wrap: break-word;'>1500 | LARGE T&amp;R</td><td style='text-align: center; word-wrap: break-word;'>Yes</td><td style='text-align: center; word-wrap: break-word;'>NIPDAU</td><td style='text-align: center; word-wrap: break-word;'>Level-3-260C-168 HR</td><td style='text-align: center; word-wrap: break-word;'>-40 to 85</td><td style='text-align: center; word-wrap: break-word;'>ADS1299-6</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-6PAGR.A</td><td style='text-align: center; word-wrap: break-word;'>Active</td><td style='text-align: center; word-wrap: break-word;'>Production</td><td style='text-align: center; word-wrap: break-word;'>TQFP (PAG) | 64</td><td style='text-align: center; word-wrap: break-word;'>1500 | LARGE T&amp;R</td><td style='text-align: center; word-wrap: break-word;'>Yes</td><td style='text-align: center; word-wrap: break-word;'>NIPDAU</td><td style='text-align: center; word-wrap: break-word;'>Level-3-260C-168 HR</td><td style='text-align: center; word-wrap: break-word;'>-40 to 85</td><td style='text-align: center; word-wrap: break-word;'>ADS1299-6</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299IPAG</td><td style='text-align: center; word-wrap: break-word;'>Active</td><td style='text-align: center; word-wrap: break-word;'>Production</td><td style='text-align: center; word-wrap: break-word;'>TQFP (PAG) | 64</td><td style='text-align: center; word-wrap: break-word;'>160 | JEDEC TRAY (5+1)</td><td style='text-align: center; word-wrap: break-word;'>Yes</td><td style='text-align: center; word-wrap: break-word;'>NIPDAU</td><td style='text-align: center; word-wrap: break-word;'>Level-3-260C-168 HR</td><td style='text-align: center; word-wrap: break-word;'>-40 to 85</td><td style='text-align: center; word-wrap: break-word;'>ADS1299</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299IPAG.A</td><td style='text-align: center; word-wrap: break-word;'>Active</td><td style='text-align: center; word-wrap: break-word;'>Production</td><td style='text-align: center; word-wrap: break-word;'>TQFP (PAG) | 64</td><td style='text-align: center; word-wrap: break-word;'>160 | JEDEC TRAY (5+1)</td><td style='text-align: center; word-wrap: break-word;'>Yes</td><td style='text-align: center; word-wrap: break-word;'>NIPDAU</td><td style='text-align: center; word-wrap: break-word;'>Level-3-260C-168 HR</td><td style='text-align: center; word-wrap: break-word;'>-40 to 85</td><td style='text-align: center; word-wrap: break-word;'>ADS1299</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299IPAGR</td><td style='text-align: center; word-wrap: break-word;'>Active</td><td style='text-align: center; word-wrap: break-word;'>Production</td><td style='text-align: center; word-wrap: break-word;'>TQFP (PAG) | 64</td><td style='text-align: center; word-wrap: break-word;'>1500 | LARGE T&amp;R</td><td style='text-align: center; word-wrap: break-word;'>Yes</td><td style='text-align: center; word-wrap: break-word;'>NIPDAU</td><td style='text-align: center; word-wrap: break-word;'>Level-3-260C-168 HR</td><td style='text-align: center; word-wrap: break-word;'>-40 to 85</td><td style='text-align: center; word-wrap: break-word;'>ADS1299</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299IPAGR.A</td><td style='text-align: center; word-wrap: break-word;'>Active</td><td style='text-align: center; word-wrap: break-word;'>Production</td><td style='text-align: center; word-wrap: break-word;'>TQFP (PAG) | 64</td><td style='text-align: center; word-wrap: break-word;'>1500 | LARGE T&amp;R</td><td style='text-align: center; word-wrap: break-word;'>Yes</td><td style='text-align: center; word-wrap: break-word;'>NIPDAU</td><td style='text-align: center; word-wrap: break-word;'>Level-3-260C-168 HR</td><td style='text-align: center; word-wrap: break-word;'>-40 to 85</td><td style='text-align: center; word-wrap: break-word;'>ADS1299</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299IPAGR4</td><td style='text-align: center; word-wrap: break-word;'>Active</td><td style='text-align: center; word-wrap: break-word;'>Production</td><td style='text-align: center; word-wrap: break-word;'>TQFP (PAG) | 64</td><td style='text-align: center; word-wrap: break-word;'>1500 | LARGE T&amp;R</td><td style='text-align: center; word-wrap: break-word;'>Yes</td><td style='text-align: center; word-wrap: break-word;'>NIPDAU</td><td style='text-align: center; word-wrap: break-word;'>Level-3-260C-168 HR</td><td style='text-align: center; word-wrap: break-word;'>-40 to 85</td><td style='text-align: center; word-wrap: break-word;'>ADS1299</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299IPAGR4.A</td><td style='text-align: center; word-wrap: break-word;'>Active</td><td style='text-align: center; word-wrap: break-word;'>Production</td><td style='text-align: center; word-wrap: break-word;'>TQFP (PAG) | 64</td><td style='text-align: center; word-wrap: break-word;'>1500 | LARGE T&amp;R</td><td style='text-align: center; word-wrap: break-word;'>Yes</td><td style='text-align: center; word-wrap: break-word;'>NIPDAU</td><td style='text-align: center; word-wrap: break-word;'>Level-3-260C-168 HR</td><td style='text-align: center; word-wrap: break-word;'>-40 to 85</td><td style='text-align: center; word-wrap: break-word;'>ADS1299</td></tr></table>

(1) Status: For more details on status, see our product life cycle.

(2) Material type: When designated, preproduction parts are prototypes/experimental devices, and are not yet approved or released for full production. Testing and final process, including without limitation quality assurance, reliability performance testing, and/or process qualification, may not yet be complete, and this item is subject to further changes or possible discontinuation. If available for ordering, purchases will be subject to an additional waiver at checkout, and are intended for early internal evaluation purposes only. These items are sold without warranties of any kind.

(3) RoHS values: Yes, No, RoHS Exempt. See the TI RoHS Statement for additional information and value definition.

(4) Lead finish/Ball material: Parts may have multiple material finish options. Finish options are separated by a vertical ruled line. Lead finish/Ball material values may wrap to two lines if the finish value exceeds the maximum column width.

(5) MSL rating/Peak reflow: The moisture sensitivity level ratings and peak solder (reflow) temperatures. In the event that a part has multiple moisture sensitivity ratings, only the lowest level per JEDEC standards is shown. Refer to the shipping label for the actual reflow temperature that will be used to mount the part to the printed circuit board.

 $ ^{(6)} $ Part marking: There may be an additional marking, which relates to the logo, the lot trace code information, or the environmental category of the part.

Multiple part markings will be inside parentheses. Only one part marking contained in parentheses and separated by a "-" will appear on a part. If a line is indented then it is a continuation of the previous line and the two combined represent the entire part marking for that device.

Important Information and Disclaimer: The information provided on this page represents its knowledge and belief as of the date that it is provided. It has taken and continues to take reasonable steps to provide representative and accurate information but may not have conducted destructive testing or chemical analysis on incoming materials and chemicals. The information may not be available for release.

In no event shall TI's liability arising out of such information exceed the total purchase price of the TI part(s) at issue in this document sold by TI to Customer on an annual basis.

<div style="text-align: center;"><div style="text-align: center;">TAPE AND REEL INFORMATION</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//086c4d46-9893-448d-a16c-9d3392ec091e/markdown_2/imgs/img_in_image_box_126_235_461_568.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A02Z%2F-1%2F%2Fe480571cdd6eaeab9eca357532769c1b97cb3f4d4041145ec37f5aa80c3b260c" alt="Image" width="27%" /></div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//086c4d46-9893-448d-a16c-9d3392ec091e/markdown_2/imgs/img_in_image_box_614_238_911_417.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A02Z%2F-1%2F%2Fd7b87a96f9af4eab9591b57cbe4c7a338f64769ab50a8db6474fdf6d2d7584a0" alt="Image" width="24%" /></div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>A0</td><td style='text-align: center; word-wrap: break-word;'>Dimension designed to accommodate the component width</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>B0</td><td style='text-align: center; word-wrap: break-word;'>Dimension designed to accommodate the component length</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>K0</td><td style='text-align: center; word-wrap: break-word;'>Dimension designed to accommodate the component thickness</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>W</td><td style='text-align: center; word-wrap: break-word;'>Overall width of the carrier tape</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>P1</td><td style='text-align: center; word-wrap: break-word;'>Pitch between successive cavity centers</td></tr></table>

Reel Width (W1)

<div style="text-align: center;"><div style="text-align: center;">QUADRANT ASSIGNMENTS FOR PIN 1 ORIENTATION IN TAPE</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//086c4d46-9893-448d-a16c-9d3392ec091e/markdown_2/imgs/img_in_image_box_416_617_881_815.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A02Z%2F-1%2F%2Fc95bcf049cdd35e8e85ea9c07b29927c84901b95d1376c1c470450850982e4b3" alt="Image" width="37%" /></div>


<div style="text-align: center;"><div style="text-align: center;"> $ ^{*} $All dimensions are nominal</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Device</td><td style='text-align: center; word-wrap: break-word;'>Package Type</td><td style='text-align: center; word-wrap: break-word;'>Package Drawing</td><td style='text-align: center; word-wrap: break-word;'>Pins</td><td style='text-align: center; word-wrap: break-word;'>SPQ</td><td style='text-align: center; word-wrap: break-word;'>Reel Diameter (mm)</td><td style='text-align: center; word-wrap: break-word;'>Reel Width W1 (mm)</td><td style='text-align: center; word-wrap: break-word;'>A0 (mm)</td><td style='text-align: center; word-wrap: break-word;'>B0 (mm)</td><td style='text-align: center; word-wrap: break-word;'>K0 (mm)</td><td style='text-align: center; word-wrap: break-word;'>P1 (mm)</td><td style='text-align: center; word-wrap: break-word;'>W (mm)</td><td style='text-align: center; word-wrap: break-word;'>Pin1 Quadrant</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-4PAGR</td><td style='text-align: center; word-wrap: break-word;'>TQFP</td><td style='text-align: center; word-wrap: break-word;'>PAG</td><td style='text-align: center; word-wrap: break-word;'>64</td><td style='text-align: center; word-wrap: break-word;'>1500</td><td style='text-align: center; word-wrap: break-word;'>330.0</td><td style='text-align: center; word-wrap: break-word;'>24.4</td><td style='text-align: center; word-wrap: break-word;'>13.0</td><td style='text-align: center; word-wrap: break-word;'>13.0</td><td style='text-align: center; word-wrap: break-word;'>1.5</td><td style='text-align: center; word-wrap: break-word;'>16.0</td><td style='text-align: center; word-wrap: break-word;'>24.0</td><td style='text-align: center; word-wrap: break-word;'>Q2</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-6PAGR</td><td style='text-align: center; word-wrap: break-word;'>TQFP</td><td style='text-align: center; word-wrap: break-word;'>PAG</td><td style='text-align: center; word-wrap: break-word;'>64</td><td style='text-align: center; word-wrap: break-word;'>1500</td><td style='text-align: center; word-wrap: break-word;'>330.0</td><td style='text-align: center; word-wrap: break-word;'>24.4</td><td style='text-align: center; word-wrap: break-word;'>13.0</td><td style='text-align: center; word-wrap: break-word;'>13.0</td><td style='text-align: center; word-wrap: break-word;'>1.5</td><td style='text-align: center; word-wrap: break-word;'>16.0</td><td style='text-align: center; word-wrap: break-word;'>24.0</td><td style='text-align: center; word-wrap: break-word;'>Q2</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299IPAGR</td><td style='text-align: center; word-wrap: break-word;'>TQFP</td><td style='text-align: center; word-wrap: break-word;'>PAG</td><td style='text-align: center; word-wrap: break-word;'>64</td><td style='text-align: center; word-wrap: break-word;'>1500</td><td style='text-align: center; word-wrap: break-word;'>330.0</td><td style='text-align: center; word-wrap: break-word;'>24.4</td><td style='text-align: center; word-wrap: break-word;'>13.0</td><td style='text-align: center; word-wrap: break-word;'>13.0</td><td style='text-align: center; word-wrap: break-word;'>1.5</td><td style='text-align: center; word-wrap: break-word;'>16.0</td><td style='text-align: center; word-wrap: break-word;'>24.0</td><td style='text-align: center; word-wrap: break-word;'>Q2</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299IPAGR G4</td><td style='text-align: center; word-wrap: break-word;'>TQFP</td><td style='text-align: center; word-wrap: break-word;'>PAG</td><td style='text-align: center; word-wrap: break-word;'>64</td><td style='text-align: center; word-wrap: break-word;'>1500</td><td style='text-align: center; word-wrap: break-word;'>330.0</td><td style='text-align: center; word-wrap: break-word;'>24.4</td><td style='text-align: center; word-wrap: break-word;'>13.0</td><td style='text-align: center; word-wrap: break-word;'>13.0</td><td style='text-align: center; word-wrap: break-word;'>1.5</td><td style='text-align: center; word-wrap: break-word;'>16.0</td><td style='text-align: center; word-wrap: break-word;'>24.0</td><td style='text-align: center; word-wrap: break-word;'>Q2</td></tr></table>

TAPE AND REEL BOX DIMENSIONS

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//155d4301-3c0a-4357-b209-ef311591c982/markdown_0/imgs/img_in_image_box_125_195_737_813.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A57Z%2F-1%2F%2Fdd76736d8914e2e25af28cc90abcb862ded651af6b6728677ede390c57c2d558" alt="Image" width="50%" /></div>


<div style="text-align: center;"><div style="text-align: center;"> $ ^{*} $All dimensions are nominal</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Device</td><td style='text-align: center; word-wrap: break-word;'>Package Type</td><td style='text-align: center; word-wrap: break-word;'>Package Drawing</td><td style='text-align: center; word-wrap: break-word;'>Pins</td><td style='text-align: center; word-wrap: break-word;'>SPQ</td><td style='text-align: center; word-wrap: break-word;'>Length (mm)</td><td style='text-align: center; word-wrap: break-word;'>Width (mm)</td><td style='text-align: center; word-wrap: break-word;'>Height (mm)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-4PAGR</td><td style='text-align: center; word-wrap: break-word;'>TQFP</td><td style='text-align: center; word-wrap: break-word;'>PAG</td><td style='text-align: center; word-wrap: break-word;'>64</td><td style='text-align: center; word-wrap: break-word;'>1500</td><td style='text-align: center; word-wrap: break-word;'>350.0</td><td style='text-align: center; word-wrap: break-word;'>350.0</td><td style='text-align: center; word-wrap: break-word;'>43.0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-6PAGR</td><td style='text-align: center; word-wrap: break-word;'>TQFP</td><td style='text-align: center; word-wrap: break-word;'>PAG</td><td style='text-align: center; word-wrap: break-word;'>64</td><td style='text-align: center; word-wrap: break-word;'>1500</td><td style='text-align: center; word-wrap: break-word;'>350.0</td><td style='text-align: center; word-wrap: break-word;'>350.0</td><td style='text-align: center; word-wrap: break-word;'>43.0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299IPAGR</td><td style='text-align: center; word-wrap: break-word;'>TQFP</td><td style='text-align: center; word-wrap: break-word;'>PAG</td><td style='text-align: center; word-wrap: break-word;'>64</td><td style='text-align: center; word-wrap: break-word;'>1500</td><td style='text-align: center; word-wrap: break-word;'>350.0</td><td style='text-align: center; word-wrap: break-word;'>350.0</td><td style='text-align: center; word-wrap: break-word;'>43.0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299IPAGR64</td><td style='text-align: center; word-wrap: break-word;'>TQFP</td><td style='text-align: center; word-wrap: break-word;'>PAG</td><td style='text-align: center; word-wrap: break-word;'>64</td><td style='text-align: center; word-wrap: break-word;'>1500</td><td style='text-align: center; word-wrap: break-word;'>350.0</td><td style='text-align: center; word-wrap: break-word;'>350.0</td><td style='text-align: center; word-wrap: break-word;'>43.0</td></tr></table>

##### TRAY

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//155d4301-3c0a-4357-b209-ef311591c982/markdown_1/imgs/img_in_image_box_161_250_1092_674.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A58Z%2F-1%2F%2Fe0b0368a557577d04cf943693a919f534458514ec9506ddce5838c255eda119f" alt="Image" width="76%" /></div>


<div style="text-align: center;"><div style="text-align: center;">CW - Measurement for tray edge (Y direction) to corner pocket center - CL - Measurement for tray edge (X direction) to corner pocket center</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Chamfer on Tray corner indicates Pin 1 orientation of packed units.</div> </div>


<div style="text-align: center;"><div style="text-align: center;"> $ ^{*} $All dimensions are nominal</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Device</td><td style='text-align: center; word-wrap: break-word;'>Package Name</td><td style='text-align: center; word-wrap: break-word;'>Package Type</td><td style='text-align: center; word-wrap: break-word;'>Pins</td><td style='text-align: center; word-wrap: break-word;'>SPQ</td><td style='text-align: center; word-wrap: break-word;'>Unit array matrix</td><td style='text-align: center; word-wrap: break-word;'>Max temperature (°C)</td><td style='text-align: center; word-wrap: break-word;'>L (mm)</td><td style='text-align: center; word-wrap: break-word;'>W (mm)</td><td style='text-align: center; word-wrap: break-word;'>K0 (μm)</td><td style='text-align: center; word-wrap: break-word;'>P1 (mm)</td><td style='text-align: center; word-wrap: break-word;'>CL (mm)</td><td style='text-align: center; word-wrap: break-word;'>CW (mm)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-4PAG</td><td style='text-align: center; word-wrap: break-word;'>PAG</td><td style='text-align: center; word-wrap: break-word;'>TQFP</td><td style='text-align: center; word-wrap: break-word;'>64</td><td style='text-align: center; word-wrap: break-word;'>160</td><td style='text-align: center; word-wrap: break-word;'>$ 8 \times 20 $</td><td style='text-align: center; word-wrap: break-word;'>150</td><td style='text-align: center; word-wrap: break-word;'>315</td><td style='text-align: center; word-wrap: break-word;'>135.9</td><td style='text-align: center; word-wrap: break-word;'>7620</td><td style='text-align: center; word-wrap: break-word;'>15.2</td><td style='text-align: center; word-wrap: break-word;'>13.1</td><td style='text-align: center; word-wrap: break-word;'>13</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-4PAG.A</td><td style='text-align: center; word-wrap: break-word;'>PAG</td><td style='text-align: center; word-wrap: break-word;'>TQFP</td><td style='text-align: center; word-wrap: break-word;'>64</td><td style='text-align: center; word-wrap: break-word;'>160</td><td style='text-align: center; word-wrap: break-word;'>$ 8 \times 20 $</td><td style='text-align: center; word-wrap: break-word;'>150</td><td style='text-align: center; word-wrap: break-word;'>315</td><td style='text-align: center; word-wrap: break-word;'>135.9</td><td style='text-align: center; word-wrap: break-word;'>7620</td><td style='text-align: center; word-wrap: break-word;'>15.2</td><td style='text-align: center; word-wrap: break-word;'>13.1</td><td style='text-align: center; word-wrap: break-word;'>13</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-6PAG</td><td style='text-align: center; word-wrap: break-word;'>PAG</td><td style='text-align: center; word-wrap: break-word;'>TQFP</td><td style='text-align: center; word-wrap: break-word;'>64</td><td style='text-align: center; word-wrap: break-word;'>160</td><td style='text-align: center; word-wrap: break-word;'>$ 8 \times 20 $</td><td style='text-align: center; word-wrap: break-word;'>150</td><td style='text-align: center; word-wrap: break-word;'>315</td><td style='text-align: center; word-wrap: break-word;'>135.9</td><td style='text-align: center; word-wrap: break-word;'>7620</td><td style='text-align: center; word-wrap: break-word;'>15.2</td><td style='text-align: center; word-wrap: break-word;'>13.1</td><td style='text-align: center; word-wrap: break-word;'>13</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299-6PAG.A</td><td style='text-align: center; word-wrap: break-word;'>PAG</td><td style='text-align: center; word-wrap: break-word;'>TQFP</td><td style='text-align: center; word-wrap: break-word;'>64</td><td style='text-align: center; word-wrap: break-word;'>160</td><td style='text-align: center; word-wrap: break-word;'>$ 8 \times 20 $</td><td style='text-align: center; word-wrap: break-word;'>150</td><td style='text-align: center; word-wrap: break-word;'>315</td><td style='text-align: center; word-wrap: break-word;'>135.9</td><td style='text-align: center; word-wrap: break-word;'>7620</td><td style='text-align: center; word-wrap: break-word;'>15.2</td><td style='text-align: center; word-wrap: break-word;'>13.1</td><td style='text-align: center; word-wrap: break-word;'>13</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299IPAG</td><td style='text-align: center; word-wrap: break-word;'>PAG</td><td style='text-align: center; word-wrap: break-word;'>TQFP</td><td style='text-align: center; word-wrap: break-word;'>64</td><td style='text-align: center; word-wrap: break-word;'>160</td><td style='text-align: center; word-wrap: break-word;'>$ 8 \times 20 $</td><td style='text-align: center; word-wrap: break-word;'>150</td><td style='text-align: center; word-wrap: break-word;'>315</td><td style='text-align: center; word-wrap: break-word;'>135.9</td><td style='text-align: center; word-wrap: break-word;'>7620</td><td style='text-align: center; word-wrap: break-word;'>15.2</td><td style='text-align: center; word-wrap: break-word;'>13.1</td><td style='text-align: center; word-wrap: break-word;'>13</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299IPAG.A</td><td style='text-align: center; word-wrap: break-word;'>PAG</td><td style='text-align: center; word-wrap: break-word;'>TQFP</td><td style='text-align: center; word-wrap: break-word;'>64</td><td style='text-align: center; word-wrap: break-word;'>160</td><td style='text-align: center; word-wrap: break-word;'>$ 8 \times 20 $</td><td style='text-align: center; word-wrap: break-word;'>150</td><td style='text-align: center; word-wrap: break-word;'>315</td><td style='text-align: center; word-wrap: break-word;'>135.9</td><td style='text-align: center; word-wrap: break-word;'>7620</td><td style='text-align: center; word-wrap: break-word;'>15.2</td><td style='text-align: center; word-wrap: break-word;'>13.1</td><td style='text-align: center; word-wrap: break-word;'>13</td></tr></table>

#### PAG (S-PQFP-G64)

PLASTIC QUAD FLATPACK

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//155d4301-3c0a-4357-b209-ef311591c982/markdown_2/imgs/img_in_image_box_132_190_1126_969.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A58Z%2F-1%2F%2Fe8c7833dbafcf6b79b3e9b328fdaa91cb17357e15753005e00a286b8364bfd95" alt="Image" width="81%" /></div>


NOTES: A. All linear dimensions are in millimeters.

B. This drawing is subject to change without notice.

C. Falls within JEDEC MS-026

<div style="text-align: center;"><div style="text-align: center;">PAG (S-PQFP-G64)</div> </div>


## PLASTIC QUAD FLATPACK

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//4f358069-f718-403d-b899-1eb81d917403/markdown_0/imgs/img_in_image_box_119_232_1114_1148.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A54Z%2F-1%2F%2F37eb7bc16790a01e6465c6b73f62b72f457cae03b8470db8215f3b591d0bc645" alt="Image" width="81%" /></div>


Stencil Openings

Based on a stencil thickness

of .127mm (.005inch).

NOTES: A. All linear dimensions are in millimeters.

B. This drawing is subject to change without notice.

C. Laser cutting apertures with trapezoidal walls and also rounding corners will offer better paste release. Customers should contact their board assembly site for stencil design recommendations. Example stencil design based on a 50% volumetric metal load solder paste. Refer to IPC-7525 for other stencil recommendations.

D. Customers should contact their board fabrication site for solder mask tolerances between and around signal pads.

<div style="text-align: center;"><div style="text-align: center;">PAG (S-PQFP-G64)</div> </div>


## PLASTIC QUAD FLATPACK

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//4f358069-f718-403d-b899-1eb81d917403/markdown_1/imgs/img_in_image_box_119_232_1114_1148.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A55Z%2F-1%2F%2Fc82ce9539405344ffe865d59c624030da1734c6f04888ae6bba2d840f208b3a7" alt="Image" width="81%" /></div>


Stencil Openings

Based on a stencil thickness

of .127mm (.005inch).

NOTES: A. All linear dimensions are in millimeters.

B. This drawing is subject to change without notice.

C. Laser cutting apertures with trapezoidal walls and also rounding corners will offer better paste release. Customers should contact their board assembly site for stencil design recommendations. Example stencil design based on a 50% volumetric metal load solder paste. Refer to IPC-7525 for other stencil recommendations.

D. Customers should contact their board fabrication site for solder mask tolerances between and around signal pads.

### 重要通知和免责声明

TI“按原样”提供技术和可靠性数据（包括数据表）、设计资源（包括参考设计）、应用或其他设计建议、网络工具、安全信息和其他资源，不保证没有瑕疵且不做出任何明示或暗示的担保，包括但不限于对适销性、与某特定用途的适用性或不侵犯任何第三方知识产权的暗示担保。

这些资源可供使用 TI 产品进行设计的熟练开发人员使用。您将自行承担以下全部责任：(1) 针对您的应用选择合适的 TI 产品，(2) 设计、验证并测试您的应用，(3) 确保您的应用满足相应标准以及任何其他安全、安保法规或其他要求。

这些资源如有变更，恕不另行通知。TI 授权您仅可将这些资源用于研发本资源所述的 TI 产品的相关应用。严禁以其他方式对这些资源进行复制或展示。您无权使用任何其他 TI 知识产权或任何第三方知识产权。对于因您对这些资源的使用而对 TI 及其代表造成的任何索赔、损害、成本、损失和债务，您将全额赔偿，TI 对此概不负责。

TI 提供的产品受 TI 销售条款)、TI 通用质量指南 或 ti.com 上其他适用条款或 TI 产品随附的其他适用条款的约束。TI 提供这些资源并不会扩展或以其他方式更改 TI 针对 TI 产品发布的适用的担保或担保免责声明。除非德州仪器 (TI) 明确将某产品指定为定制产品或客户特定产品，否则其产品均为按确定价格收入目录的标准通用器件。

TI 反对并拒绝您可能提出的任何其他或不同的条款。

版权所有©2026，德州仪器（TI）公司

最后更新日期：2025年10月


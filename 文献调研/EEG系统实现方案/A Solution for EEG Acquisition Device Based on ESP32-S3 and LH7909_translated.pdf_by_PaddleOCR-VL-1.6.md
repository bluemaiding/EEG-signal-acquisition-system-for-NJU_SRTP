# 基于 ESP32-S3 与 LH7909 的脑电图采集设备解决方案

孟星宇

南京大学电子科学与工程学院，中国江苏省南京市KrotoNJU@smail.nju

edu.cn

史奇·黄

南京大学电子科学与工程学院；中国江苏省南京市522022230034@smail.nju.edu.cn

## 摘要

近年来，各类应用场景对便携式脑电图（EEG）信号采集设备的需求持续增长。这类设备可应用于临床诊断，或用于监测特定职业人群的健康状况。本文介绍了一款便携式EEG采集设备的设计方案，该设备可将采集到的信号传输至上位计算机以进行波形可视化，从而支持临床诊断与科研应用。本研究的主要亮点包括：首先，采用ESP32-S3作为主控芯片，该芯片集成了WiFi模块，从而无需外接WiFi模块，减少了I/O资源的浪费；其次，选用中国Legendsemi公司生产的LH7909芯片替代德州仪器的ADS1299芯片。在不改变原有通信协议且不影响现有功能的前提下，我们将LH7909适配至本EEG采集设备，并提升了其性能——例如将最大采样率从16,000 sps提高至32,000 sps，并优化了共模抑制比。实验结果表明，我们针对LH7909扩展功能所做的适配改进，有效提升了原有的ADS1299解决方案的性能。

### CCS 概念

·硬件→通信硬件、接口与存储；传感器应用与部署。

脑电图仪，采集设备，LH7909

关键词

通讯作者

袁希祖

南京大学电子科学与工程学院；中国江苏省南京市522022230178@smail.nju.edu.cn

赵军·何 $ ^{*} $

南京大学电子科学与工程学院，中国江苏

省南京市haj@nju.edu.cn

##### ACM参考格式：

Xingyu Meng, Yuanxi Zhu, Shiqi Huang, 和 Aijun He. 2024. 基于 ESP 32-S3 与 LH7909 的脑电图采集设备解决方案. 载于第八届国际电子信息与计算机工程大会 (EITCE 2024), 2024 年 10 月 18–20 日, 中国海口. ACM, 美国纽约州纽约市, 7 页. https://doi.org/10.1145/3711129.3711206

## 1 引言

脑电图（EEG）具有多种应用场景。其常见用途是监测疑似患有癫痫或其他脑部疾病的患者的脑电图信号 $ ^{[1]} $；这些监测结果可用于临床诊断及疾病机制研究 $ ^{[2]} $。在某些特定场景下，该技术还可用于监测处于特殊环境中的特定职业人员的脑电活动，例如长期脱离自然环境的宇航员或地铁司机 $ ^{[3]} $。EEG信号监测的主要难点如下：首先，与人体其他部位的电信号相比，EEG信号的振幅要弱得多，其幅值处于微伏级，因此需要采用高精度的模拟前端设备；其次，由于EEG信号极其微弱，在数据采样过程中如何有效抑制环境干扰并在此前提下最大化设备的采样率，是一个具有挑战性的难题 $ ^{[4]} $。基于原始脑电图（EEG）采集需求，还需实现最佳性能，例如实时性、高精度及便携性 $ ^{[5]} $。本方案采用中国苏州Legendsemi公司生产的LH7909芯片作为模拟前端，并基于SPI通信协议进行信号采集。该芯片为一款24位高精度模数转换器；其共模抑制比约为-120 dB，相较于旧款Texas Instruments ADS1299提升了-10 dB；在正常工况下，采用差分输入方式以抑制背景噪声，且可通过上位机上的软件滤波进一步实现噪声抑制；在采样率方面，其范围也从250-16000sps扩展至250-32000sps。

此外，针对便携式设备，我们希望将佩戴者在不同体位下的位置信息也能直观地反馈至上位机的波形信息中。为此，我们为该设备配备了三维加速度传感器LIS3DHTR：该传感器

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//bb66ff8e-8d2f-48a2-b758-2d7cc820692d/markdown_1/imgs/img_in_image_box_343_168_880_436.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A13%3A10Z%2F-1%2F%2Fcd3549d22d28a0c21e368914f63e667d1ce49a95e071d53b31f477ca688a60e1" alt="Image" width="43%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图1：EEG采集设备系统设计图。</div> </div>


通过 I2C 协议与 MCU 通信，以避免在高速采样过程中因 SPI 模式频繁切换而引发的某些问题。实验结果表明，该设备在串口与 WiFi 两种传输场景下均能保持原有功能；而在小信号背景噪声抑制及采样率提升方面，其模拟前端芯片 LH7909 的性能优于 ADS1299。

## 2 主要设计理念

首先，我们介绍整个采集设备的系统设计。我们采用 ESP32-S3 作为微控制器，分别通过 SPI 和 I2C 协议与 LH7909、LIS3DH 及 SDXC 卡进行数据通信：LH7909 从脑电图（EEG）头戴式设备采集数据并通过 SPI 协议传回 ESP32-S3 进行处理；LIS3DH 采集三维加速度数据并通过 I2C 协议传回 ESP32-S3；此外，我们还在 ESP32-S3 中集成了一条额外的 SPI 总线，用于将数据写入 SDXC 卡。所有采集到的数据均经过采集、转换并组装成数据帧，随后通过我们自定义的通信协议发送至上位机软件 FreeBCI，用于波形显示。上位机还可通过基于 HTML 实现的 Web 控制界面 Wifimanager，在采集设备上切换 AP 和 STA WiFi 模式。整个系统设计如图1所示。

### 2.1 状态机

设备启动后，软件状态机随即激活，并在多个状态之间进行切换——这些状态包括串口与 WiFi 的运行状态及待机状态，以及 Holter 按钮对应的状态。如状态转移图所示，共存在五次状态转移。当下位机启动后，首先会检测其是否处于 Holter 模式；该模式由我们配置的板载按钮所产生的中断信号所指示。若设备处于 Holter 模式，则其将以离线方式运行，即在不连接上位机的情况下对数据进行采样，且不会进入流式查询循环。采集到的数据将存储于 SDXC 卡中，该存储卡采用 exFAT 文件系统进行文件管理。相较于原 SDHC 卡所使用的 FAT32 文件系统，此类存储卡在最大存储容量及读写速度方面均具有更优的性能表现。若未激活 Holter 模式，系统将正常查询当前的连接方式以及是否正在执行流式数据传输操作。至此，状态机完成一个循环后，将返回初始状态，再次检查是否产生了按钮中断信号，如此循环往复。

设备启动时，默认采用 AP 模式进行 WiFi 连接，并尝试读取存储在其 EEPROM 中的 WiFi 认证凭据；若认证凭据读取成功，则设备将切换至 STA 模式并连接到指定的 WiFi 热点；若连接失败，则设备将返回至 AP 模式。若在启动过程中检测到 USB 连接，则 `linkMethod` 将被设置为 USB 模式；在此情况下，ESP32-S3 仍会启用 AP 信号，但状态机将处于 USB 模式；当 USB 连接断开时，设备将恢复至 WiFi 模式。该状态机的状态转换图如图2所示。

### 2.2 环形缓冲区

我们采用环形缓冲区来管理所采集的原始数据。这些原始数据由 LH7909 的模拟前端采集，并通过 ADC 转换为字节型数据。这些数据通过一个数组进行管理，我们为该数组分配一个读指针和一个写指针。通过每次移动这些指针，我们可确保缓冲区不会发生溢出。指针移动的计算公式如公式1所示，其中 $ P_{1} $为写指针的新位置， $ P_{2} $为写指针的先前位置。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//bb66ff8e-8d2f-48a2-b758-2d7cc820692d/markdown_1/imgs/img_in_image_box_676_1088_1121_1117.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A13%3A10Z%2F-1%2F%2Fa98b768d826a70e95367f39b675e6c0a93d83e0d4985292ec91d1429f1e191f1" alt="Image" width="36%" /></div>


每当模数前端读取字节数据时，均将该数据存储于该数组中，并移动写入指针；待数据通过串口或 WiFi 发送完毕后，再移动读取指针。通过这一机制，可复用同一块内存空间，从而确保内存空间得到最大利用。

### 2.3 Wifimanager

在 WiFi 通信环境下，AP 模式与 STA 模式之间的切换是通过 Wi-Fi 管理器实现的，如图3所示。该页面为一个基于 HTML 编写的网页，通过 GET 请求返回其内容，并通过 POST 及其他请求对采集设备进行命令控制。请注意，该设备的 IP 地址为 192.168.1.179，这是因为该设备处于

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//bb66ff8e-8d2f-48a2-b758-2d7cc820692d/markdown_2/imgs/img_in_image_box_317_165_939_583.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A13%3A11Z%2F-1%2F%2Fe1dacaaa89b66f8745e393e5c9fe5dc8da4ff1b854d4e730f8abe69e5c4ecd47" alt="Image" width="50%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图2：状态机示意图。</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//bb66ff8e-8d2f-48a2-b758-2d7cc820692d/markdown_2/imgs/img_in_image_box_248_666_973_1050.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A13%3A11Z%2F-1%2F%2F27044d8922dfb392137ee06a59ad8e5409cad6fb1ed34352dc088277204e2f2e" alt="Image" width="59%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图3：Wifimanager主页。</div> </div>


在 STA 模式下，设备已连接到路由器，该 IP 地址由路由器分配。整个页面包含四个按钮和两个文本框。用户可将希望设备连接到的热点凭证输入到文本框中，然后点击“连接并保存”按钮。此时，设备将尝试连接到根据该凭证指定的 WiFi 热点；若连接成功，STA 模式将保持不变，且相关凭证将存储在 EEPROM 中。下次设备重启时，将自动尝试连接到该热点；若连接失败，则设备将切换回 AP 模式。

“Scan WiFi”功能可列出附近WiFi热点的可用信号，显示其序列号、名称及信号强度；信号强度值越小，表明设备距离该热点越近。“Read EEPROM”功能允许用户查看设备中当前存储的WiFi凭据，从而验证这些凭据是否与用户常用的WiFi路由器相匹配；“Erase EEPROM”功能通常用作重置手段，可清除存储的凭据而不影响EEPROM中的其他数据，使用户能够输入新的WiFi凭据。需注意的是，无论用户在点击“Connect and Save”按钮前是否清除了EEPROM中的内容，当连接成功建立后，EEPROM中的内容都将被覆盖。

### 2.4 模拟前端

模拟前端芯片 LH7909 提供 P 和 N 两个差分输入端子，其连接至可编程增益放大器和 24 位模数转换器（ADC），如图4所

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//93e4c53d-6b5f-4b8d-9fc1-7cd8051e6f90/markdown_0/imgs/img_in_image_box_282_164_940_544.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A13%3A11Z%2F-1%2F%2Fd8da740ed00bbe01b6b1b38a8b9dfc76ee13bce467a67abe500c20e26db985d2" alt="Image" width="53%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图4：上位计算机上的正弦波形。</div> </div>


示。请注意，图4中所示的电路图仅适用于通道7和通道8。LH7909集成了8个通道，各通道的电路结构完全相同。采样后的数据经过一系列转换后将发送至SPI总线，等待主机的通信信号传输。当一帧数据采集完成后，LH7909的数据准备引脚DRDY将发出低电平信号；我们将该信号设为中断标志，用于通知ESP32-S3更新数据。至此，一帧数据的采集过程完成。

该低噪声PGA提供从X1到X24共6个增益等级，可通过寄存器进行控制，以调节放大倍数并降低背景噪声的影响。LH7909芯片包含8个通道，每个通道的PGA均连接至一个24位模数转换器（ADC），如图4所示。LH7909的模拟输入为全差分输入，其差分输入电压需保持在正负VREF/GAIN之间，如以下公式(2)所示。

 $$ \mathrm{Full\_{S}cale\_{R}ange~=~\frac{\pm VREF}{Gain}~=~\frac{2VREF}{Gain}} $$ 

通过公式(2)，上位机可计算出由采集设备传输的原始字节型数据所表示的实际有效值。

## 3 对照实验

### 3.1 信号完整性测试

在本章中，我们对采集设备进行了多项控制实验，以验证由该设备数据生成的波形精度。我们使用单通道信号发生器生成一个频率为 13 Hz、峰值为 50 μV 的单点正弦波信号作为采集设备的输入信号；数据通过该设备的 WiFi 模式进行传输。采样率设置为 250 sps，采样结果发送至上位机。在上位机上关闭陷波滤波器与带通滤波器，并采用 LH7909 的默认设置进行差分输入采样。经过一段传输时间后，暂停数据传输，并捕获所绘制的波形，如图5所示。

图像左侧的第1通道显示了通过数据计算得到的波形图，该波形图形态完整且特征清晰。在1秒的时间尺度下，第1通道的波形框内显示了13个完整的正弦波峰，而右侧的FFT图则展示了相应的频域分量。其余通道因缺乏信号输入而处于浮动输入状态，通常不显示数值，如图5所示。

### 3.2 噪声控制测试

我们对 LH7909 与 ADS1299 的共模抑制比进行了对比测试。根据数据手册，LH7909 的共模抑制比为 -120 dB，优于 ADS1299 的 -110 dB。我们通过观察背景噪声对小信号输入的影响来验证这一结果。首先，采用一个 5 μV、10 Hz 的单点正弦信号，并使用 LH7909 型号设备的 WiFi 模式进行传输；采样率设置为 250 sps，通过降低 PGA 增益将 LH7909 的输入增益从 X24 调整至 X2——这样可以更直观地观察噪声对信号的影响。采样结果被传输至上位机，其波形如图6所示。

在图6的左图中，存在10个正弦波峰值，且每个峰值均存在不同程度的失真。这是由于该小信号的振幅与背景噪声相近，随着PGA增益的降低，导致了波形形态失真。随后，在相同的测试条件下对ADS1299版本器件进行测试，得到了图6右图所示的波形。在图6中，我们发现ADS1299版本器件的波形中存在更多锯齿状边缘和尖峰。综上所述，在采用相同参数处理波形的过程中，ADS1299对背景噪声的抑制效果较差。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//93e4c53d-6b5f-4b8d-9fc1-7cd8051e6f90/markdown_1/imgs/img_in_image_box_174_166_1049_430.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A13%3A12Z%2F-1%2F%2Fbdad21d74ab1bbb30330e1e150903973f9a1a120ccfbb13e17302f69855725fa" alt="Image" width="71%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图5：上位机上的正弦波波形。</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//93e4c53d-6b5f-4b8d-9fc1-7cd8051e6f90/markdown_1/imgs/img_in_image_box_177_500_1046_618.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A13%3A12Z%2F-1%2F%2F28b78b7e000cbda613bbea982b7bcfcbe96e67bbf150c8426c7166cc85eb49e5" alt="Image" width="70%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图 6：双芯片对照实验。</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//93e4c53d-6b5f-4b8d-9fc1-7cd8051e6f90/markdown_1/imgs/img_in_image_box_171_685_1049_934.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A13%3A12Z%2F-1%2F%2F4e669adffe1bc13a7aa7661e89acdb047da207ffb55191a62978348aba01bd66" alt="Image" width="71%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图7：采样率为4000 sps时的波形。</div> </div>


其信号强度高于 LH7909，且波形失真更为严重。这证明了 LH7909 在共模抑制比性能方面具有优势。

### 3.3 最大采样率测试

在第三部分中，我们对 LH7909 在高采样率条件下的性能进行了测试。通过从上位机发送指令，我们将 LH7909 版本设备的采样率调整为 32000 sps。我们使用峰值为 50 μV 的 13 Hz 单点正弦波信号作为来自信号发生器的输入信号，并采用 WiFi 模式对其进行采样。然而，由于采样率较高且数据量较大，在所有数据均完成传输之前，环形缓冲区发生了溢出现象。这迫使我们降低采样率，以确保完整波形的采集及实现 0% 的数据包丢失率。最终，我们在 4000 Hz 的采样率下实现了 0% 的数据包丢失率。该波形如图7所示。

在相对较高的采样率下，由于采样点密度增加且背景噪声增大，波形会变得较为粗糙；若开启上位机中的BP滤波器，则可获得更为精细的波形。这引出了两个结论：首先，在提高采样率的同时，必须考虑数据包丢失率，否则会导致波形失真，从而使检测结果甚至比较低采样率下的结果更差——这并非预期中的情况；因此，若要进一步提升采样率，需采用更全面的数据采样与传输算法。其次，LH7909不仅具备ADS1299本身所支持的250-16000 sps采样率范围，其采样率还可提升至32000 sps，这在临床应用中对脑电图（EEG）波形显示的精度具有更好的理想适配性。

### 3.4 三维加速度测试

ESP32-S3 需在完成 EEG 采样的同时，通过 LIS3DH 实时采样三维加速度数据并将其存入环形缓冲区，随后将这些数据与 EEG 数据一并发送至上位机进行显示。此举可实时反映人体运动状态。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//93e4c53d-6b5f-4b8d-9fc1-7cd8051e6f90/markdown_2/imgs/img_in_image_box_268_166_952_278.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A13%3A14Z%2F-1%2F%2F1f29fc969d4276e64c6bbcc43ad63d826fb66191078ced9b020a7d3a1c5016e2" alt="Image" width="55%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图8：设备在直立、倒置及侧放三种位置下的加速度变化规律。</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//93e4c53d-6b5f-4b8d-9fc1-7cd8051e6f90/markdown_2/imgs/img_in_image_box_225_346_997_544.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A13%3A14Z%2F-1%2F%2Fc3b8291fd86456d6b77ffab537c05e0c4494ebbc14e657eb120db620a91342e6" alt="Image" width="63%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图 9：根据从 BDF 文件中读取的数据生成的波形。</div> </div>


用户佩戴该设备时的体位信息，可为医务人员进行临床诊断与科研工作提供更多数据支持。图8展示了由LIS3DHTR传感器在三种不同体位下采集的三维加速度数据，并将这些数据实时显示于上位计算机上。

X、Y、Z分别表示采集设备在三个方向上所受重力加速度与平坦地面上重力加速度之比；正负号则表示该时刻设备自身重力加速度的方向。由于三种姿态下正负方向的区分，加速度数据的取值范围在-1至+1之间；若设备发生跌落或其他异常情况，加速度值可能超过1。

### 3.5 SDXC 存储测试

在本节中，我们对设备的 SDXC 存储功能进行测试。ESP32-S3 通过其内部的另一条 SPI 总线与 SDXC 卡进行通信。存储文件采用 BDF 格式，这是一种欧洲标准的文件格式，主要用于交换和存储医学时间序列数据。BDF 文件的设计满足多通道数据存储的需求，允许每个信号具有不同的采样频率。我们存储了一个振幅为 50 μV、频率为 10 Hz、采样率为 250 sps 的正弦信号数据文件，并通过 EDFBrowser 软件读取该文件，得到了如图9所示的波形。

可以看出，数据存储格式正确且准确反映了波形，这验证了存储功能的可靠性。

## 4 结论

根据我们的实验结果，可以得出以下结论：首先，信号发生器获取的实验数据表明，我们设计的采集装置能够准确显示由模数前端采样的电信号波形，并能基于参考电压正确计算出信号的真实幅值；其次，采用ADS1299进行的对照组实验表明，LH7909在小信号场景下的背景噪声抑制性能尤为优异；此外，通过最大采样率实验发现，LH7909可实现比ADS1299更高的采样率，这一优势有助于在临床诊断中实现更清晰的波形显示；我们还在该设备中增加了三维加速度采样功能，可为临床医师和研究人员提供佩戴者的头部姿态信息，为临床诊断及脑电图（EEG）研究提供更丰富的实验依据。此外，我们还实现了对采集器中SDMC卡片离线存储功能的支持，这满足了用户在无需主机计算机或网络连接的情况下进行脑电图（EEG）信号监测的需求，为便携式EEG采集提供了更多可能性。

通过上述设计与实验，我们完成了一款脑电图采集设备的全国性量产计划，显著提升了采样率、共模抑制比及其他性能指标。此外，我们开发了Wifimanager软件，可便捷地支持多种场景下的连接与使用。我们还新增了离线存储功能，通过SPI接口将存储容量替换为SDIO，并将原有的FAT32文件系统升级为exFAT。这一改进使得通过VFS对功能接口进行统一管理成为可能，从而实现了更快的数据采集速度，并支持使用大容量SD卡进行存储。本研究对脑电图采集领域具有积极意义，尤其在未来针对脑部疾病患者的临床治疗中具有应用前景。

## 参考文献

[1] Varbu K, Muhammad N, Muhammad Y. 基于脑电图（EEG）的脑机接口（BCI）应用的过去、现在与未来。《传感器》（Sensors）。2022；22(9):3331。https://doi.org/10.3390/s22093331

[2] Guiomar Niso、Elena Romero、Jeremy T. Moreau、Alvaro Araujo、Laurens R. Krol，《无线脑电图：系统与研究综述》，《NeuroImage》第269卷，2023年，页码119774，ISSN1053-8119，摘自https://doi.org/10.1016/j.neuroimage.2022.119774。

[3] Soufineyestani M, Dowling D, Khan A. 脑电图（EEG）技术应用与现有设备。《应用科学》。2020；10(21):7453。https://doi.org/10.3390/app10217453

[4] Neethu Robinson、Ravikiran Mane、Tushar Chouhan、Guan Cuntai，《脑机接口机器人技术在运动控制与康复中的新兴趋势》，《当代生物医学工程观点》（Current Opinion in Biomedical Engineering），第20卷，2021年，页码100354，ISSN2468-4511，https://doi.org/10.1016/j.cobme.2021.100354。

[5] Pasquale Arpaia、Egidio De Benedeto、Luigi Duraccio：一款用于健康4.0监测的可穿戴集成AR-BCI免手持系统的设计、实现与计量学特性分析，《Measurement》第177卷，2021年，页码109280，ISSN 0263-2241，https://doi.org/10.1016/j.measurement.2021.109280。


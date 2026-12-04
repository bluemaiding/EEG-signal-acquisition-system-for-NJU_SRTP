# 基于 CompactPCI 平台的高精度脑电图采集系统

程景阳、李晓琼、米雪、潘绍武

生命科学学院

北京理工大学

中国北京

摘要——脑电图（EEG）是指对大脑皮层神经细胞所产生电活动进行记录的技术。作为唯一一种通过人体头皮测量脑活动的无创检测方法，EEG 已广泛应用于医学诊断、神经科学研究及商业应用等领域。目前大多数EEG采集系统通常由模拟开关、运算放大器、模数转换器及专用仪器组成，但其存在成本高昂、精度有限以及升级困难等缺点。针对认知科学研究及脑机接口（BCI）设计的需求，本文设计了一套基于 CompactPCI 平台的高精度EEG采集系统。该系统采用一款配备可调节电极的商用EEG头帽用于采集目标EEG信号，并采用德州仪器推出的高分辨率模拟前端IC芯片ADS1299来实现EEG信号的采集与转换。为便于硬件扩展、系统集成及数据处理，该设备采用3U CompactPCI卡形式设计，并连接至嵌入式计算机。系统配备了一套图形用户界面（GUI）软件，用于控制数据采集、存储及处理过程。此外，还实现了最小均方误差（LMS）自适应滤波器以优化信号。该设计采用的紧凑型、高集成度的模拟电路有效避免了环境噪声对信号的干扰，并降低了设备间连接的复杂性。同时，基于CompactPCI平台构建的系统架构使得信号通道的调整及新型算法的评估更为便捷。精度测试与α波检测实验表明，本脑电图（EEG）采集系统具有较高的精度，适用于各类EEG相关实验。本文的研究成果可为便携式EEG采集系统及脑机接口（BCI）设备的开发提供参考价值。

关键词：脑电图记录仪；采集系统；多导联；ADS1299；CompactPCI

##### Ⅰ. 引言

脑电图（EEG）是指对大脑皮层神经细胞产生的电活动进行记录的技术。作为唯一一种通过人体头皮测量脑活动的无创性方法，EEG 已广泛应用于医学诊断、心理评估、神经科学研究、商业应用等领域[1-4]。由于 EEG 信号属于弱信号，其幅值通常在 0 至 100 μV 之间，因此采集到的 EEG 数据极易受到心因伪迹、眼诱发伪迹、肌肉激活及外部噪声的影响[5]。为实现信号放大、噪声抑制及目标数据提取，现有的大多数 EEG 采集系统均配备复杂且大规模的模拟前端电路，这些电路通常由大量模拟器件或模块组成，例如运算放大器、模拟开关、模数转换器、陷波滤波器等[6]。因此，此类系统存在重量大、成本高、精度有限以及难以更新或调整等缺点。更重要的是，对在线算法进行评估以及在这些系统上实时处理采集到的数据既困难又耗时，这可能成为相关研究开展的障碍。近年来，便携式且可调节的脑电图（EEG）系统已成为一种重要发展趋势[7-9]。诸如 ANT Neuro 和 Compumedics 等制造商已推出多款便携式或移动式 EEG 采集仪器及记录平台，这些设备均配备了灵活且可扩展的软件[10-11]。

为满足认知科学研究及脑机接口（BCI）设计的需求，本文设计了一套基于紧凑型外围组件互连（CompactPCI）平台的高精度脑电图（EEG）采集系统。为降低外部噪声的耦合影响并使系统结构更为简洁，本系统采用一款配备可调电极的商用EEG头帽，用于采集头皮特定区域的EEG信号；同时，系统采用德州仪器为生物电位测量设计的高分辨率模拟前端IC芯片ADS1299来采集并转换EEG信号。为便于硬件扩展、系统集成及数据处理，该设备设计为一块3U CompactPCI卡，并通过PCI接口与嵌入式计算机连接。系统配备了一套图形用户界面（GUI）软件，用于控制数据采集、存储及处理过程；此外，还通过软件实现了一种最小均方（LMS）自适应滤波器以对信号进行优化处理。该设计采用的紧凑型、高集成度模拟电路有效避免了外部噪声对信号的干扰。基于CompactPCI平台的模块化系统架构使得信号通道的调整与扩展更为便捷；此外，基于Microsoft Windows的软件平台为开发、部署及评估新型算法提供了广阔的空间。

本文其余部分的结构安如下：第Ⅱ节将介绍本脑电图（EEG）采集系统的功能与结构概述；第Ⅲ节将阐述基于ADS

1299与FPGA芯片的硬件设计；第IV节将介绍软件设计；第V节将提供精度测试与评估实验的结果；第VI节为结论及后续相关研究工作。

#### Ⅱ. EEG 采购系统概述

## A. 总体设计

如图1所示，该脑电图（EEG）采集系统的所有硬件与软件均集成于由ADLINK Technology提供的4插槽CompactPCI机箱中。最多可选配4台EEG采集设备，每台设备均采用标准3U CompactPCI卡形式设计，提供16个采样通道；而软件系统（包括图形用户界面、编程接口、数字滤波器及设备驱动程序）则基于嵌入式计算机构建，用于实现系统控制与数据处理功能。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//48d5ccc1-e622-46dd-aea1-0f7bafb3a082/markdown_1/imgs/img_in_image_box_74_516_575_866.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A13%3A57Z%2F-1%2F%2F750bd6624aaf077ad524f146ed6684df42de9378605281ac9a163e809983c8ce" alt="Image" width="40%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图1. EEG采集系统示意图</div> </div>


该硬件设计基于 FPGA，并遵循CompactPCI标准。除CompactPCI脑电图采集设备的挡板外，还安装了 JST 连接器（S4 BPH-K-S）和J30连接器（J30J-37TJW），用于可选连接4通道Ag/AgCl电极及配备74个可调电极的脑电图头帽。输入信号通过由跳线和开关组成的信号开关模块路由至模拟前端电路。采用两块ADS1299（一种用于生物电位测量的高精度集成电路）构建模拟前端电路。信号采样、数据转换、PCI通信及设备配置等整个工作流程均由一台FPGA（XC6SLX100）完全控制。此外，还设计了一个LED面板，用于实时显示设备的工作状态。

在系统软件方面，设备驱动程序与应用程序均基于嵌入式计算机上的 Microsoft Windows 操作系统（OS）开发。设备驱动程序是基于 WinDriver 框架开发的，并通过 PCI 桥接器对各类设备进行控制。在驱动程序之上，采用 C++ 语言实现了 LMS 适应性滤波器，用于优化采集到的数据。同时，设计了图形用户界面（GUI）应用程序，以提供数据记录、数据回放、频谱分析等多种功能。此外，系统还提供了面向 MATLAB 的编程与数据接口，从而为新算法的设计、应用及评估带来更高的便捷性与效率。

## B. 模块化设计与可调节脑电图（EEG）头戴式设备

该系统的主要目的是提供一个通用平台，用于评估新型算法，并为便携式脑电图（EEG）系统的设计提供参考依据。因此，系统设计更加侧重于模块化与可重构特性：

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//48d5ccc1-e622-46dd-aea1-0f7bafb3a082/markdown_1/imgs/img_in_image_box_652_394_1077_650.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A13%3A57Z%2F-1%2F%2F0b304b584cc98dc8e050f2405582694151c9457679a4282b65e1d23bc0cad247" alt="Image" width="34%" /></div>


<div style="text-align: center;"><div style="text-align: center;">(a) 脑电图采集系统</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//48d5ccc1-e622-46dd-aea1-0f7bafb3a082/markdown_1/imgs/img_in_image_box_652_669_880_829.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A13%3A57Z%2F-1%2F%2F9ea9c53b6fd3a14650216eb51d91bdbc213097a84652f06de5225b73bc873ada" alt="Image" width="18%" /></div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//48d5ccc1-e622-46dd-aea1-0f7bafb3a082/markdown_1/imgs/img_in_image_box_884_675_1080_828.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A13%3A57Z%2F-1%2F%2F60e848ae64600db94988855caf796ee25f799a0c2674a6b8efda3aca44da7c2b" alt="Image" width="16%" /></div>


<div style="text-align: center;"><div style="text-align: center;">(b) EEG采集模块(c)EEG头戴式设备详情：图2：EEG采集系统照片</div> </div>


如图2(a)和图2(b)所示，为便于系统升级与扩展，本系统采用CompactPCI平台来集成EEG采集设备。一方面，我们用于EEG采集的每块3U CompactPCI卡均提供16个采样通道，并可灵活调整或路由输入信号；另一方面，该系统还支持其他配备CompactPCI接口的商用数据采集设备，从而能够满足特定的应用需求。

本系统采用由Medical Computer Systems Corporation提供的商用脑电图（EEG）头戴式设备作为采集EEG信号的主要工具。如图2(c)所示，可拆卸的Ag/AgCl电极可安装于EEG头戴式设备上的74个固定环中的任意一个上[12]。因此，电极的数量与安装位置可灵活调整，从而使EEG信号采集实验更具针对性和高效性。

在 CompactPCI 模块中采用了可重构 FPGA 以实现硬件控制与数据通信；同时，在 CompactPCI 系统的嵌入式

计算机中提供了通用软件平台用于软件开发。因此，用户可快速、便捷地对软件及硬件中的算法进行重新设计或重新部署。

### III. 基于 ADS1299 与 FPGA 的硬件设计

### A. 类比前端电路设计

ADS1299 是一款 24 位、低噪声、多通道模数转换器（ADC）。该器件专为生物电位测量而设计，具备高输入阻抗、高共模抑制比及低噪声放大等特性。其内置的可编程增益放大器（PGA）显著简化了模数前端的设计 $ ^{[13]} $。每个 PGA 均支持差分输入，其负输入端可通过配置寄存器在负输入引脚与偏置输入引脚之间进行切换。此外，ADS1299 的每个通道均配备灵活的输入多路复用器，可针对不同应用场景独立选择输入信号。

为进一步提升信号质量，采用了多种方法：

ADS1299 的模数前端（AFE）已具备强大的信号滤波与放大功能。为进一步降低外部噪声，在采样电路前端接入一个电阻-电容（RC）高通滤波器，用于滤除基线漂移。

ADS1299 的输入端设计为差分输入，可降低由采样电路引起的共模噪声。

为降低印刷电路板（PCB）引起的噪声，滤波电容器被布置在靠近 VREF 引脚处，以减小 VREF 引脚与 GND 平面之间的距离。

在设计该混合信号电路的PCB时，还考虑了平面层之间的分离问题；模拟部分与数字部分被严格分离，且不允许存在锯齿状交错区域。

## B. FPGA 设计

FPGA 作为系统的处理核心，负责控制其他 IC 的工作流程以及 PCI 总线通信。由 FPGA 配置的 ADS1299 对 EEG 信号进行采样并将其转换为数字信号；而作为 PCI 总线主控单元的 PCI9056 则负责发送访问命令，并控制 FPGA 与计算机之间的数据流。

如图 3 所示，FPGA 的固件由时钟模块、状态控制模块、内部随机存取存储器（RAM）读写模块、ADS1299 控制模块、数据采样模块以及 PCI 通信模块组成。

由于 ADS1299 的最大采样率为 16 KHz，而 PCI 总线的时钟频率为 33 MHz，因此需要利用 FPGA 的内部 RAM 来辅助这两个异步时钟域之间的数据传输。该 RAM 作为乒乓缓冲区使用，由两个双端口 RAM 组成：当其中一个 RAM 正在写入数据时，另一个 RAM 正在读取数据。此外，考虑到 PCI 数据总线的位宽为 32 位，而 ADS1299 是一款 24 位 ADC，因此多余的 8 位被用作通道索引（范围从 1 到 64），同时也为未来的扩展预留。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//48d5ccc1-e622-46dd-aea1-0f7bafb3a082/markdown_2/imgs/img_in_image_box_613_201_1115_427.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A13%3A58Z%2F-1%2F%2Fef6ccc635164ced4d9c40f18ed0f335585f29e02f249929c6f9a620c69d6fdba" alt="Image" width="41%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图 3. FPGA 模块化设计</div> </div>


如图4所示，FPGA的工作流程如下。

FPGA 初始化了 ADS1299 的配置，包括采样率、PGA 增益以及正负输入端。

FPGA 通过串行外设接口（SPI）对 ADS1299 的输出信号进行采样，并将采集到的数据连续存储到内部 RAM 中。

当任一乒乓RAM满载时，FPGA会向PCI9056触发一次PCI中断，该中断表示数据已就绪，此时计算机应配置一次PCI直接内存访问（DMA）操作以传输数据。

计算机启动了 PCI DMA 操作以采集数据。当 DMA 操作完成时，FPGA 会检查是否存在可用于修改 ADS 1299 配置的有效 PCI 命令；若存在此类命令，则重新初始化 ADS1299；否则，继续进行数据采样。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//48d5ccc1-e622-46dd-aea1-0f7bafb3a082/markdown_2/imgs/img_in_image_box_696_927_1036_1245.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A13%3A58Z%2F-1%2F%2Fe07e0f540561a8bd6d8660950de53a025f023b9c206b453e489c1ee29b32d647" alt="Image" width="27%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图 4. FPGA 流程图</div> </div>


## A. 软件架构

图 5 展示了本设计中的软件架构。该系统软件主要包含设备驱动程序、LMS 滤波器及图形用户界面（GUI）软件，基于 Microsoft Windows 平台采用 C++ 和 WinDriver 开发。该 GUI 软件能够在操作系统支持下实现数据的采集、存储与处理；此外，它还支持回放历史数据文件、将数据转换为 MAT 文件，以及调用 MATLAB 程序或工具箱进行高级数据分析。同时，系统采用 LMS 自适应滤波算法来抑制电源线干扰及基线漂移。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//28301fe7-61cc-40fb-81e0-b63dd2488ed8/markdown_0/imgs/img_in_image_box_134_387_516_651.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A13%3A55Z%2F-1%2F%2F3d920e0be476c51d12ee44d9c86212b3a53cf0ce2e8aef3b9f642dc1d5ea5e54" alt="Image" width="31%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图5. 软件架构图</div> </div>


## B. 软件流程图

GUI软件与PCI设备之间的数据传输由设备驱动程序完成。该软件的工作流程如图6所示：首先，软件尝试查找并打开特定的PCI设备；其次，分配一块内存作为数据缓冲区，设置DMA参数并启用PCI中断；第三，当发生中断时，软件调用中断服务例程，随即开始采集并过滤数据；最后，软件通知三个处于睡眠状态的线程执行不同的任务（包括绘制曲线、将数据保存到文件以及计算频谱），随后返回到等待中断的状态。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//28301fe7-61cc-40fb-81e0-b63dd2488ed8/markdown_0/imgs/img_in_image_box_77_982_570_1267.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A13%3A55Z%2F-1%2F%2F23ed47eba441ebc1833b2c02e7386378e6cfea7fd7541fb54d1152d9a4d5d8b8" alt="Image" width="40%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图6. 软件流程图</div> </div>


### C. 滤波算法实现

脑电图（EEG）信号强度极低，极易受到干扰；因此，通过应用信号滤波技术来提高信噪比（SNR）显得十分必要。

最小均方（LMS）自适应滤波算法是一种简单且高效的滤波方法，其滤波器权重采用逐步更新的方式（在大多数情况下初始值为零）。在每一步中，权重是通过计算均方误差的梯度来确定的。如图7所示，该算法可使滤波器权重收敛至最优值，从而使参考信号最终趋近于噪声信号。本文提出两种适用于LMS滤波器的参考信号，用于抑制电源线干扰及基线漂移。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//28301fe7-61cc-40fb-81e0-b63dd2488ed8/markdown_0/imgs/img_in_image_box_612_400_1117_519.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A13%3A56Z%2F-1%2F%2F08d0266aaf683733ade160343732920bc2bbd4524e7c091ca72d7b56a448ed33" alt="Image" width="41%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图 7. LMS 滤波器</div> </div>


如式(1)所示，为抑制电源线干扰，采用正弦信号与余弦信号作为参考信号，其中 $ f_{0} $代表电源线频率， $ f_{s} $代表采样率。

 $$ \begin{aligned}x_{1}&=C_{0}\sin\left(k\omega_{0}\right)\\x_{2}&=C_{0}\cos\left(k\omega_{0}\right)\\\omega_{0}&=2\pi f_{0}/f_{s}\end{aligned} $$ 

如式(2)所示，为抑制基线漂移，选取非零直流信号作为另一参考信号。

 $$ x_{3}=C_{DC} $$ 

经过若干次迭代步骤后，可获得最优滤波器权重，且输出误差 $ e(n) $将趋近于纯脑电图信号。

此外，步长对 LMS 算法至关重要：若步长选择过大，滤波器权重将无法收敛，从而导致系统不稳定；反之，若步长过小，则收敛速度过慢。因此，应通过实验确定合适的步长，本文中采用的步长为 0.03125。

### V. 测试与实验

### A. 准确性测试

表 I 列出了本 EEG 采集系统的主要性能参数。为测试采样精度，将 ADS1299 的工作参数设置为表 II，并对外部通道输入端进行短路处理；随后通过采样即可获取系统的输入噪声。当采样时长为 60 秒时，平均峰峰值噪声为 0.77 μV。该测试结果与 Texas Instruments 提供的精度数据吻合，表明本系统的精度已足以满足 EEG 相关研究需求。

<div style="text-align: center;"><div style="text-align: center;">表I. 技术规格书</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>项目</td><td style='text-align: center; word-wrap: break-word;'>参数</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>频道</td><td style='text-align: center; word-wrap: break-word;'>64（16×4 模块）</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>模数分辨率</td><td style='text-align: center; word-wrap: break-word;'>24 比特</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>采样率</td><td style='text-align: center; word-wrap: break-word;'>250 频率范围：Hz 至 16 kHz</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>输入信号范围</td><td style='text-align: center; word-wrap: break-word;'>0～5 V/-2.5～+2.5V</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>输入噪声</td><td style='text-align: center; word-wrap: break-word;'>1.0  $ \mu $V (70 Hz BW)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>输入阻抗</td><td style='text-align: center; word-wrap: break-word;'>&gt;1 G $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>CMRR</td><td style='text-align: center; word-wrap: break-word;'>110dB</td></tr></table>

<div style="text-align: center;"><div style="text-align: center;">表II。测试条件</div> </div>


## B. 评估实验



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>项目</td><td style='text-align: center; word-wrap: break-word;'>参数</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>输入模式</td><td style='text-align: center; word-wrap: break-word;'>差别的</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>PGA增益</td><td style='text-align: center; word-wrap: break-word;'>24</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>采样率</td><td style='text-align: center; word-wrap: break-word;'>250 Hz</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>VREF</td><td style='text-align: center; word-wrap: break-word;'>内部</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>电源供应器</td><td style='text-align: center; word-wrap: break-word;'>$ \pm 2.5 $ V</td></tr></table>

共有三名年龄在22至23岁之间的健康男性受试者参与了 $ \alpha $波检测的评估实验。首先，受试者坐在距离计算机约1米远的安静实验室内，静坐至少20分钟；其次，将64个电极连接至受试者头皮，并根据实时脑电图（EEG）信号进行适当调整，以避免连接异常；系统采样率设置为250 Hz；最后，要求每位受试者先睁眼保持1分钟，随后闭眼保持1分钟。

采集到的数据在 MATLAB 上进行处理，随后采用快速傅里叶变换（FFT）方法计算出  $ \alpha $ 波段（8-12 Hz）的频谱。

如图8所示，当受试者闭眼时，Alpha波段的振幅出现明显增大；该峰值频率为10.79 Hz。因此，该系统能够成功检测到Alpha波。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//28301fe7-61cc-40fb-81e0-b63dd2488ed8/markdown_1/imgs/img_in_chart_box_84_911_561_1081.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A13%3A57Z%2F-1%2F%2F91159ee35816aa25632ed8a52831ec5826f1972137dad96f315a85779964cc8d" alt="Image" width="38%" /></div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//28301fe7-61cc-40fb-81e0-b63dd2488ed8/markdown_1/imgs/img_in_chart_box_86_1098_563_1263.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A13%3A57Z%2F-1%2F%2Fe9dc3e63ceb6c93a7d42f3e65ac5d2a090f87c815c4248f39ab10e920db9328c" alt="Image" width="38%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图 8. Alpha 波检测实验结果</div> </div>


### VI. 结论与未来工作

本文提出了一种适用于认知科学研究及脑机接口（BCI）设计的高精度脑电图（EEG）采集系统。该系统采用ADS 1299——一款用于生物电位测量的高性能集成电路——来采集并转换EEG信号；同时采用CompactPCI平台对系统进行集成，该平台为硬件扩展提供了充足空间，并提供了通用的软件开发平台。这种高度集成的模拟电路显著提高了采集数据的精度，并降低了设备间连接的复杂性。凭借其电极与信号开关均可调节、可重构的设计特点，该系统能够满足各类EEG实验的需求。性能测试及 $ \alpha $波检测实验表明，本EEG采集系统具有高精度特性，适用于各类EEG相关实验。

随着现代集成电子技术的发展，开发便携式或移动式脑电图（EEG）系统已成为一种趋势。本文所提出的设计仅为EEG系统的小型化设计提供了一个评估平台；我们未来的工作将重点致力于设计用于长期监测的便携式、低功耗EEG采集设备。

## 参考文献

[1] M. R. Azim, S. A. Haque, M. S. Amin 与 T. Latif 合著的《基于脑电图与肌电图信号分析的 Sleep Disordered 呼吸事件检测》，载于《2010年 International Conference on Electrical and Computer Engineering（ICECE）会议论文集》，第646–649页，达卡，2010年。

[2] M.-A. Li, C. Zhang 与 J.-F. Yang，《基于 An EEG-based 方法检测疲劳驾驶状态》，载于《2010年 Seventh International Fuzzy Systems 与 Knowledge Discovery 会议论文集（FSKD）》，第 2164–2167 页，烟台，2010年。

[3] Y.-R. Zhu, R.、Zhen, H.-W. Liu 与 S. Meng，《Rehabilitation Robots BCI Technology Based 对 EEG 的影响》，载于《2008 年 International Conference on Computer Science and Software Engineering 会议论文集》，第1107-1110页，武汉，2008年。

[4] Z. Haydari, Z. Yanqing 与 H. Soltanian-Zadeh 合著的《基于 Genetic Algorithm 变换与小波变换的脑电图信号中癫痫棘波半自动检测方法》，载于 2011 年 IEEE International Conference on Bioinformatics and Biomedicine Workshops（BIBMW）会议论文集，第 635–638 页，美国亚特兰大，2011 年。

[5] Y.-C. Chen、Z.-H. Hsieh 与 W.-C. Fang，《用于便携式脑电图采集系统的无线读出前端设备》，载于《2013年IEEE第17届国际消费电子学研讨会（ISCE）论文集》，第223–224页，新竹，2013年。

[6] P. J. Davies 与 J. Bohorquez，“基于全集成模拟前端的便携式无线脑电图系统设计”，载于《2013年第29届南部分子生物医学工程会议论文集（SBEC）》，第63–64页，迈阿密，2013年。

[7] J. A. Lovelace, T. S. Witt 与 F. R. Beyette，《模块化、支持蓝牙功能的无线脑电图（EEG）平台》，载于《2013年IEEE医学与健康工程学会第35届Annual International会议论文集（EMBC）》，第6361-6364页，大阪，2013年。

[8] Y.-C. Chen、C.-H. Tsai、Z.-H. Hsieh 与 W.-C. Fang，《一种支持多通道脑电图（EEG）测量的可扩展新型读出芯片》，载于《2013年IEEE国际消费电子学会议（ICCE）论文集》，第236–237页，巴厘岛登巴萨，2013年。

[9] A. Setijadi, O. Novanda 与 T. L. R. Mengko，《便携式实验性脑电图仪的开发（案例研究：α波检测仪）》，载于《2011年 International Conference 关于 Electrical Engineering 与信息学会议论文集（ICEEI）》，第1–6页，万隆，2011年。

[10] ANT Neuro，《eegosports：超便携式EEG与EMG记录平台》，ant-neuro.com，第1段，2013年3月。[网络版]。访问地址：http://ant.neuro.com/products/eegosports_intro。[检索日期：2014年8月15日]。

[11] Compumedics Neuroscan——“Siesta 32通道脑电图无线放大器”，compumedicsneuro

scan.com，第1段，2014年1月。[在线]。获取地址：http://compumedicsneuroscan.com/siesta-eeg amplifier/。[访问日期：2014年8月15日]。

[12] Medical Computer Systems，《Medical Computer Systems 产品 MCScap》，mks.ru，第1段，2012年10月，[在线]。获取地址：http://www.mks.ru/eng/Products/EEG/EEGcap/[访问日期：2014年8月15日]。

[13] 德州仪器，《ADS1299 低噪声、8通道、24位模拟前端（用于生物电位测量）》，ti.com，第2段，2012年4月，[在线]。获取地址：http://www.ti.com/product/ADS1299。[访问日期：2014年8月15日]。


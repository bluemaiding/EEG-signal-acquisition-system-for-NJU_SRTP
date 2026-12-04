# 基于LHE7909便携式脑电图采集设备的运动想象训练系统

袁西 Zhu

南京大学电子科学与工程学院，中国南京

电子邮箱：522022230178@smail.nju.

edu.cn

Rui Yu

黄世奇

南京大学电子科学与工程学院，中国南京

电子邮箱：522022230034@smail.nju

Rui Yu

南京大学电子科学与工程学院，中国南京

电子邮箱：522022230144@smail.nju.edu.cn

edu.cn

艾军·何 $ ^{*} $

南京大学电子科学与工程学院，中国南京

通讯作者：haj@nju.edu.cn

摘要——运动想象作为脑机接口研究中的一个重要范式，可通过分析与实际运动相似的脑活动模式来实现对外部设备的控制。感觉运动节律的波动（例如事件相关去同步化/同步化现象）可用于区分不同的想象意图。然而，该领域面临的挑战包括数据质量及复杂的实验流程。本文介绍了一套基于 ESP32-S3 和 LHE7909 构建的 EEG 信号采集系统，该系统可通过 WiFi 将数据传输至主机，并支持定制化的交互式实验。该系统构建了一个涵盖信号采集、处理与分析的综合框架，为便携式 EEG 信号采集及实验训练提供了新的可能性。

关键词：脑电图；运动想象；EEG实验范式；LHE7909

## Ⅰ. 引言

脑机接口技术建立了一条将大脑活动与外部世界连接起来的通道。通过分析和处理脑电图（EEG）信号，将其转换为用于控制外部设备的指令。目前，基于EEG的BCI技术中已确立的研究范式包括P300、SSVEP、运动想象以及混合范式 $ ^{[1][2][3]} $。

在想象过程中产生的脑电图（EEG）信号与实际运动过程中产生的信号相似[4]。在想象过程中，感觉运动节律的振幅会发生变化，这种变化主要集中于$\mu$节律（8-12 Hz）和$\beta$节律（13-30 Hz），表现为事件相关去同步化（ERD）与事件相关同步化（ERS）现象[5]。通过利用这些信号模式，可基于EEG信号对与运动想象相关的意图进行分类与识别，从而建立大脑与外周设备之间的连接。执行诸如控制机械臂和无人机[6]等任务。

运动想象研究中一个重要的挑战在于数据的来源与质量问题；这些数据受限于复杂的实验流程以及不同采集设备所输出的统一格式的脑电图（EEG）数据。本文介绍了一套系统，该系统采用 ESP32-S3 作为主控芯片，驱动前端测量芯片 LHE7909，用于测量和采集在实验室中生成的原始 EEG 信号；这些信号数据将通过 WiFi 连接传输至主机软件。此外，本文还在计算机上设计了一套交互式实验范式，构建了一个涵盖信号采集、运动想象训练以及后端完整信号处理的综合性工作流。

### Ⅱ. 材料与方法

### A. 数据采集流程

整体数据采集与处理工作流程如图1所示。首先，利用Psychopy设计了一个图形化交互式实验，用于刺激并引导受试者完成相关的意象任务。受试者佩戴EEG头帽，并根据提示完成各项任务。EEG信号由数据采集板进行采样，该采集板通过WiFi与主机计算机通信；主机计算机软件负责传输EEG数据流。与此同时，Psychopy在每次试验过程中生成事件标记数据流。我们采用Lab Streaming Layer (LSL)协议来传输这些数据流。我们开发了一款程序，用于合并这两条数据流，并将其保存为BDF格式，以便后续进行数据分析与处理。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//c0e93cfe-39f4-47b0-b17d-626bd920bc53/markdown_0/imgs/img_in_image_box_640_1107_1124_1248.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A14%3A29Z%2F-1%2F%2Fb905a9fe0583f5a3d9a7fbc89069b1a4a1ffb5f622c4a52c28e5dcc5b6b267aa" alt="Image" width="39%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图1. 数据采集流程</div> </div>


本实验所使用的脑电图（EEG）采集板由He博士设计，其采用中国苏州企业Legendsemi公司生产的LH7909芯片作为模拟前端，并通过SPI通信接口进行信号采集。该采集板配备了一块24位高精度模数转换器（ADC），其共

模抑制比约为-120 dB——相较于德州仪器的ADS1299芯片，该性能提升了约-10 dB。该采集板以ESP32-S3作为主控芯片，并支持三种通信模式：串行、WiFi及蓝牙。LSL是一种适用于局域网的数据流传输协议，可高效传输时序数据流。因此，实验中的主机计算机通过连接ESP32板上的内置WiFi模块进行数据通信，从而确保EEG数据流与事件标记数据流的时序同步。

## B. 实验设计

本研究的受试者包括一名中年男性及三名年龄在23至25岁之间的男性学生，所有受试者均身体健康。电极的放置位置遵循国际公认的10-20电极导联系统。本研究采用的16个电极位点分别为：两个额极（Fp1、Fp2）、两个前颞极（F7、F8）、两个额区（F3、F4）、两个中颞极（T3、T4）、两个中央区（C3、C4）、两个后颞极（T5、T6）、两个顶区（P3、P4）以及两个枕区（O1、O2）。电极拓扑结构如图2所示。左耳垂作为参考电极，右耳垂作为接地电极。根据LHE7909芯片手册，该芯片支持的采样率范围为250 SPS至32,000 SPS。鉴于对时间分辨率无特殊要求，本研究采用经典的250 Hz采样率。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//c0e93cfe-39f4-47b0-b17d-626bd920bc53/markdown_1/imgs/img_in_image_box_151_687_528_1048.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A14%3A31Z%2F-1%2F%2F02e1597b5831ee2d8795091267ab23c6e3761590a5106c3bb06804e7f2482e07" alt="Image" width="30%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图2. 脑部电极置入位点分布</div> </div>


在图形化交互式实验的设计方面，我们的首要目标是快速验证通过该系统及数据采集流程所获取的脑电图（EEG）信号的有效性。EEG中的α节律通常出现在闭眼状态、静息状态及放松状态下；而当大脑执行特定认知任务时，该节律会显著减弱——这一现象被称为“Berger效应”。鉴于该效应的显著性以及本实验设计的简洁性，我们旨在通过开展“睁眼/闭眼”任务来观察α节律的抑制现象，从而快速验证EEG信号的有效性。

实验开始时，参与者有时间进行适应性调整；待其准备就绪后，即可按下键盘上的任意键以启动实验。当屏幕上显示“闭眼”提示时，参与者闭上双眼并保持此状态，直至听到听觉提示信号。在此期间，屏幕上会呈现几何图形；随后参与者睁开双眼并注视屏幕。每个“闭眼-睁眼”时段持续15秒，构成一次试验；本实验共进行五次试验。

在该运动想象实验中，每个试验的时间线如图3所示。在准备阶段，屏幕上会显示一个持续3秒的倒计时计时器；在提示阶段，屏幕上会出现“想象举升”或“放松”字样，提示即将进入想象阶段；该阶段持续1秒；在运动想象阶段，若提示为“想象举升”，则会显示一个球上升的动画；反之，若提示为“放松”，则会显示一个球下降的动画，直至球到达指定目标点为止。本实验共包含100个试验。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//c0e93cfe-39f4-47b0-b17d-626bd920bc53/markdown_1/imgs/img_in_image_box_646_511_1119_624.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A14%3A31Z%2F-1%2F%2Fb9c45703cd95a43b069cbef9cdb393df4689f9a1ad75dfeca8d73a203c490f34" alt="Image" width="38%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图3. 运动想象实验时间线</div> </div>


### C. 数据处理方法

### 1) 信号滤波：

由于与运动想象相关的脑电图（EEG）信号主要聚焦于 $ \mu $节律和 $ \beta $节律，因此消除低频漂移至关重要——因为低频漂移可能影响所假设的独立信号源的独立性。因此，有必要对数据中的低频漂移进行滤波处理，通常采用高通滤波器来消除频率低于1 Hz的信号。此外，还需考虑实验环境中50 Hz电网噪声带来的干扰，为此可采用IIR数字滤波器对原始信号进行陷波滤波处理。

### 2) 时频分析（TFA）：

时频分析的核心在于同时捕获信号的时间与频率信息；这对于分析脑电信号（如 EEG 或 MEG 数据）尤为重要，因为这类信号通常具有复杂的时变特性。

Morlet小波变换结合了小波分析与傅里叶分析的优势，能够在时域和频域中同时提供局部化信息，从而有效地揭示信号在时域和频域上的动态特性；其数学表达式如下：

 $$ \psi(t)=\pi^{-\frac{1}{4}}e^{i\omega_{0}t e^{-\frac{t^{2}}{2}}} $$ 

其中 t 为时间，(1)_{0} 为频率，i 为虚数单位。通过对原始信号与不同尺度的小波函数进行卷积运算，可计算出其在时域和频域中的能量分布。其时频表示式为：

 $$ W(a,b)=\int_{-\infty}^{\infty}x(t)\psi^{*}(\frac{t-b}{a})dt $$ 

$x(t)$ $为输入信号，$\psi^*$为 Morlet 小波函数的复共轭，$a$为尺度参数，$b$为时移参数。Morlet 小波变换的输出是一个复函数，用于表示信号在不同时间与频率层级上的振幅和相位信息。

### 3）独立成分分析：

独立成分分析（ICA）的主要目的是从原始信号中识别并分离出独立的源信号。ICA可将脑电图（EEG）信号分解为多个独立的神经活动成分；这些源信号通常代表大脑中不同的生理过程或伪迹（例如眼睑瞬动、肌肉活动、心跳或电极移动）。

在本实验中，我们采用 MNE-Python 中的 ICA 方法进行独立成分分析。我们加载采集到的 EEG 信号数据，拟合 ICA 模型，并将输入的 EEG 信号数据分解为独立成分。此外，我们应用了一种自动 ICA 标注算法，该算法将各成分归类为以下不同类别：脑活动、眨眼、心跳、肌肉伪迹、线路或通道噪声以及其他。该算法为属于这七个类别的每个独立成分输出相应的概率值 $ ^{[7]} $。最后，我们利用可视化工具对这些 ICA 成分进行分析，以确定应保留或剔除哪些成分。

#### III. 结果与讨论

## A. 睁眼/闭眼 $ \alpha $节律实验

在睁眼与闭眼实验中，我们旨在验证 Berger 效应。我们记录了闭眼与睁眼试验的起始及结束时间点，并将这些标记信息录入 BDF 文件中。在数据处理过程中，我们将所有闭眼/睁眼试验进行分类，构建标记为 epochs[‘closed’] 和 epochs[‘open’] 的时间窗，随后对每个类别下的所有时间窗进行平均计算。我们选取了 O1-O2 电极位点（该处的 α 脉冲波形最为显著），并采用 MNE 软件中的 Morlet 小波变换进行时频分析，设定频段为 4-45 Hz。分析结果如图 4 所示。

根据我们的实验结果，我们发现：当受试者处于清醒且闭眼状态时，8–13 Hz频段内的α节律能量增强；而当受试者睁眼时，该α节律则受到显著抑制。本实验验证了整个系统在信号采集、存储及数据处理方面的有效性。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//c0e93cfe-39f4-47b0-b17d-626bd920bc53/markdown_2/imgs/img_in_chart_box_638_112_1118_312.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A14%3A32Z%2F-1%2F%2F52e68f2fa19f7be617b4075c5dd15e57cbdd9f3c416af6e1e2878fb47d6a194d" alt="Image" width="39%" /></div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//c0e93cfe-39f4-47b0-b17d-626bd920bc53/markdown_2/imgs/img_in_chart_box_638_321_1119_521.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A14%3A32Z%2F-1%2F%2Fb0fef8ba61a7db8274aa9a39071cb4bc3f7dea6dbd3669727ad7468b01f7c77b" alt="Image" width="39%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图4. O1 电极的时频分析</div> </div>


## B. 举重想象力实验

如上所述，本实验共包含100次试验。为最大限度地减少受试者随时间推移而产生的疲劳影响，每个“想象提升”与“放松”任务均重复执行50次，并力求对执行顺序进行随机化处理。具体事件的时间线如图5所示。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//c0e93cfe-39f4-47b0-b17d-626bd920bc53/markdown_2/imgs/img_in_chart_box_637_728_1125_1033.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A14%3A32Z%2F-1%2F%2F3c6f72a6d4eb8e47c6e400cbdfde89a49e06fd07350a05a9d2cbed4696db51a7" alt="Image" width="39%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图5. 事件标记时间轴</div> </div>


经滤波处理后的数据进行了独立成分分析（ICA）处理，并采用ICA标记算法对伪迹成分进行筛选；图6展示了相关分析结果。ICA001（如图6(a)所示）位于头皮地形图的额叶区域，在ERP图像中呈现块状分布特征，其功率谱中存在高低频能量但无明显峰值，且数据方差相对较高；该成分被识别为眨眼成分。ICA004（如图6(b)所示）分布于头皮额叶地形图的双侧，呈现出相对的红蓝色分布特征；在ERP图像中，该成分表现为一条细长分布线，具有较高的低频能量和较低的方差，被识别为眼动成分。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//eeabd5aa-35c8-4c22-88c2-03519f454caa/markdown_0/imgs/img_in_chart_box_92_106_582_359.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A14%3A29Z%2F-1%2F%2F70667718c4f890a4bd27c7f3c12846590efc88c59e56b5f0ba2cafde488f640c" alt="Image" width="40%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图 6. ICA 伪迹成分：眨眼成分(a)与眼部运动分量(b)</div> </div>


将拟合的ICA模型应用于该数据集，以对数据进行重构并消除伪迹。根据事件标记，为不同任务构建了名为 epochs[ 'lift' ] 和 epochs[ 'relax' ] 的时段段；随后绘制了在举重任务与放松任务期间各频段的功率谱拓扑图，结果如图7所示。

在清醒且放松的成年受试者中，$\alpha$ 节律是其中最显著的脑电波，尤其在顶叶后部及枕叶区域表现明显；可以观察到，在进行举重任务时，该节律的能量较低；而在进行放松任务时，其能量则集中于顶叶及顶叶后部区域。$\beta$ 节律在成年受试者进行思考、处理外部信息或集中注意力时更为显著，反映了大脑的兴奋性；$\gamma$ 节律是一种由注意力或感觉刺激触发的高频脑电波，其兴奋水平甚至高于 $\beta$ 节律，其最显著的活动区域位于额叶及中央顶叶区域。对于 $\beta$ 节律与 $\gamma$ 节律而言，举重任务期间的最高能量水平分别为 $0.153~\mu\mathrm{V}^{2}/\mathrm{Hz}$ 和 $0.39~\mu\mathrm{V}^{2}/\mathrm{Hz}$，均高于放松任务期间的对应值（分别为 $0.14~\mu\mathrm{V}^{2}/\mathrm{Hz}$ 和 $0.379~\mu\mathrm{V}^{2}/\mathrm{Hz}$）；这些实验观测结果与“大脑在举重任务期间处于更专注且更兴奋的状态”这一观点相一致。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//eeabd5aa-35c8-4c22-88c2-03519f454caa/markdown_0/imgs/img_in_image_box_89_994_592_1172.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A14%3A29Z%2F-1%2F%2F2c370a380522b69654968ceaaa547b7e350e45c934a112609267169c8f2052bc" alt="Image" width="41%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图7. 举重(a)与放松(b)的功率谱拓扑图任务</div> </div>


IV. 结论

本研究验证了国产ADC芯片LHE7909在采集高质量脑电图（EEG）信号方面的卓越性能。通过睁眼/闭眼实验以及举重意象实验，我们验证了EEG信号采集的可靠性，为基于EEG实验范式的科学研究与数据分析提供了支持。此外，本研究涵盖了从EEG采集板到设计的主机程序以及基于PsychoPy平台开展的交互式实验的完整流程，支持通过下位机上的集成Wi-Fi模块实现数据流传输与通信。用户即使在无网络连接或网络条件不佳的情况下，亦可对EEG信号进行采集与分析。

综上所述，本研究开展的系列实验完整实现了脑电图（EEG）采集、范式训练及数据分析全流程，为便携式EEG采集与实验训练提供了更多应用可能。本研究设计的一站式主机软件具备基础的数据解析与分析功能，为后续开展运动想象信号分类研究及开展更多EEG范式实验奠定了基础。

## 致谢

作者衷心感谢 He 教授在 EEG 采集板的硬件电路设计过程中提供的支持以及在整个实验期间给予的指导。同时，我们亦对所有作者及实验室成员在本研究中所提供的支持与宝贵建议表示诚挚的谢意。

## 参考文献

[1] Guger C、Daban S、Sellers E、Holzner C、Krausz G、Carabalona R、Gramatica F、Edlinger G。究竟有多少人能够操控基于P300的脑机接口（BCI）？《神经科学快报》（Neurosci Lett.），2009年10月2日；第462卷（第1期）：94-98页。doi：10.1016/j.neulet.2009.06.045。预印本发表日期：2009年6月21日。PMID：19545601。

[2] Liu B、Wang Y、Gao X、Chen X. eldBETA：面向老龄群体的大型SSVEP-BCI老年照护基准数据库。《科学数据》。2022年5月31日；第9卷（第1期）：第252页。doi:10.1038/s41597-022-01372-9。PMID:35641547；PMCID:PMC9156785。

[3] Mousavi M, Krol LR, de Sa VR. 基于运动想象与错误相关脑活动的混合型脑机接口.《神经工程学杂志》. 2020年10月30日；17(5):056041. doi:10.1088/1741-2552/abaa9d. PMID:32726757。

[4] McFarland DJ, Miner LA, Vaughan TM, Wolpaw JR. 运动想象与实际运动期间的  $ \mu $ 波与  $ \beta $ 波节律拓扑图谱。《脑拓扑学》（Brain Topogr.），2000 年春季刊；12(3): 177-186。doi: 10.1023/a:1023437823106。PMID: 10791681。

[5] Pfurtscheller G, Lopes da Silva FH. 事件相关EEG/MEG同步化与去同步化：基本原理.《临床神经生理学》. 1999年11月；110(11):1842-57. doi:10.1016/s1388-2457(99)00141-8. PMID:10576479。

[6] Liu Yiliang, Su Wenbin, Li Zhijun, 等：基于运动想象的双臂机器人执行操作任务的远程操作.《IEEE 认知与开发系统汇刊》.2019;11(3):414-424.doi:10.1109/TCDS.2018.2875052.

[7] Pion-Tonachini L, Kreutz-Delgado K, Makeig S. ICLabel：一款自动化脑电图独立成分分类器、数据集及配套网站。《神经影像》（Neuroimage）。2019年9月；198：181-197。doi:10.1016/j.neuroimage.2019.05.026。电子版发表日期：2019年5月16日。PMID：31103785；PMCID：PMC6592775。


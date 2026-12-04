# 可穿戴脑电图系统中的信号质量与电极-皮肤阻抗评估 $ ^{*} $

赵志春 $ ^{a} $、Kamen Ivanov $ ^{a} $、Ludwig Lubich、Olatunji Mumini Omisore、Mei Zhanyong、Fu

Nan、Chen Jinying 与 Wang Lei $ ^{b} $

摘要——近年来，技术的进步推动了可穿戴脑电图设备应用领域的扩展。在此背景下，新型电极应运而生，因此需要特别关注以确保所获取信号的所需质量。在本研究中，我们评估了多种电极在适用于可穿戴设备的典型使用条件下的电极-皮肤阻抗与信号质量。结果表明，涂有金合金的活性干式电极性能更优；而使用被动干式电极时，难以获得理想的信号质量。此外，我们还演示了利用模拟前端芯片ADS1299进行电极-皮肤阻抗测量的方法，该方案适用于在可穿戴设备中实现。

关键词——可穿戴脑电图系统、电极-皮肤阻抗、干式电极、ADS1299、G.TEC、G.Sahara

## 1. 引言

近年来，可穿戴脑电图（EEG）设备的应用日益广泛，其中包括神经反馈、认知负荷监测及脑机接口等应用[1-3]。在使用湿式EEG电极时，较低的电极-皮肤阻抗（通常低于10 kΩ）可确保捕获到质量符合要求的信号[4,5]。然而，由于传统湿式电极的制备流程复杂且会带来用户不适感，将其应用于可穿戴设备并不现实。因此，干式电极正得到积极研发[6]。此外，现有商用EEG头戴设备中还有一种被称为“盐水浸渍毛毡垫电极”的电极类型[7]。该电极采用盐水溶液进行简化制备流程，因此其特性更接近于湿式电极，且引起的不适感较弱。由于干式电极的特性，在正常工作状态下，其电极-皮肤阻抗比湿式电极高出数个数量级[8-10]。因此，在使用干电极时，尽管仍需进行接触阻抗监测，但应设计额外的、客观的信号质量评估方法。被动干电极极易受到电磁干扰的影响；这一问题可通过在干电极附近放置一个具有高输入阻抗和低输出阻抗的缓冲装置来缓解，这种方案即被称为“主动干电极”[9]。目前，对于使用干电极时的信号质量尚无普适性的衡量标准，这些标准大多针对特定应用场景而设[10-12]。其中一种方法是在采集过程中对患者施加感觉刺激，并在脑电图（EEG）信号混合物中评估相关的诱发电位成分[12]。

尽管已有若干研究对不同类型的脑电图电极性能进行了比较，但每项研究中比较的电极数量有限[12, 13]。在本研究中，我们比较了五种不同类型电极的阻抗与信号质量，即：湿式Ag/AgCl电极、无源干式Ag/AgCl电极、商用生理盐水浸泡毛毡垫电极、定制银镀膜电极以及先进金合金镀膜电极。我们对定制银镀膜电极和金合金镀膜电极分别在无源与有源配置下进行了测试。为评估阻抗，我们采用了低噪声模拟前端ADS1299；尽管该前端在既往研究中已被广泛使用，但仅有少数研究涉及阻抗评估[14,15]。此外，作为信号质量的独立评价指标，我们采用了稳态视觉诱发电位进行评估。

##### Ⅱ. 方法

### A. 信号采集

为实现信号采集，我们基于 ADS1299 模拟前端 $ ^{[16]} $（图1）构建了一套定制化设备。采样频率为500 Hz。数字化采集的数据通过串行端口线连接传输至便携式计算机。为确保患者安全，实验期间接收计算机与市电断开连接，由其内置电池供电。

### B. 电极-皮肤阻抗评估

本研究中的阻抗测量方法基于向患者体内注入已知幅值的电流。该方法在采用 ADS1299 时的实现方案已在文献[15]中讨论，并在文献[14]中得到验证。为实现连续监测，不允许注入电流的频率落入可用的脑电图（EEG）信号频带内；因此，我们选取了采样率的四分之一（即125 Hz）作为注入电流的频率，并选取最小电流值（峰值幅值为 6 nA）。注入信号作为 EEG 信号混合成分之一进行测量。用于阻抗评估的系统配置如图 2 所示。对于一个关于 x 轴对称且占空比为 50% 的矩形信号，其第一谐波幅值为该矩形波幅值的 (4/π) 倍；此处所指的矩形信号幅值为该信号峰峰值的一半。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ef0a352d-9002-4d3c-9700-3583e2936ab8/markdown_1/imgs/img_in_image_box_136_106_574_350.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A16%3A18Z%2F-1%2F%2F1b98dbd095fb7f1387f62e6b7f6c63c7b56f93efb13ad024a1c112c30ac2b6cb" alt="Image" width="35%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图1. 总体实验框架</div> </div>


注入的矩形波电流会产生相应的矩形波电压。由于占空比为 50%，主谐波之后的第一个非零谐波为第三次谐波，该谐波位于处理带宽之外。因此，由注入电流引起的测量电压仅由第一次谐波产生。故而，阻抗等于测量电压除以电流的第一次谐波分量。由于我们测量的是均方根值，因此需将其除以电流第一次谐波的均方根值，即be  $ I_p \times (4 / \pi) / \sqrt{2} $。最终，阻抗为：

 $$ Z=\frac{U_{125Hz(RMS)}\cdot\sqrt{2}.\pi/4}{I_{p}} $$ 

其中 $ _{U125Hz} $（RMS）表示通过快速傅里叶变换（FFT）后获得的、频率与激励信号频率相同的分量的均方根值，而注入的方波电流幅值为 $ I_{p}=6\ nA $。

在推导阻抗时，我们考虑了构成差分放大器输入端RC滤波器的电容器的存在；此外，由于注入信号经过下采样处理，导致理论计算得到的首次谐波值与实测值之间存在差异。第三个误差来源是所生成电流的公差（±20%）。为补偿这一公差，在实际测量前，我们采用标称值已知的精密电阻进行了校准操作。两个电极引线之间形成的阻抗为复阻抗[13]。为使本研究更具实用性，我们暂不分析各组成部分的影响；此处假设组织阻抗远低于接触阻抗，可忽略不计。至于差分放大器的影响，由于其输入阻抗极高，实际上几乎没有电流流入其输入端。阻抗值取自记录过程中的中间时段（即开始后约4分钟）。

### C. 主动电极硬件配置

为使用干式活性电极进行实验，我们采用了由奥地利Guger Technologies OG公司生产的先进干式电极系统g. Sahara[17]。为确保电极处于正确的工作模式，电极通过一个名为g. SaharaBox的接口盒连接至放大器；该接口盒内置0.1 Hz-40 Hz的滤波器。我们将该接口盒的输出端连接至我们自主研发的基于ADS1299的数据采集系统输入端，并对前端差分放大器的输入端进行了直流模式处理。由于采用了标准连接器，因此将原装金合金镀层电极接头更换为镀银定制电极更为便捷。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ef0a352d-9002-4d3c-9700-3583e2936ab8/markdown_1/imgs/img_in_image_box_624_109_1111_419.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A16%3A18Z%2F-1%2F%2F538511d6c05735f0b885191e40c7af482470cacfa942ec399226af76f2d9a015" alt="Image" width="39%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图2. 阻抗测量装置示意图</div> </div>


### D. 基于SSVEP 的信号质量评估

作为一项额外的评估指标，我们采用了所谓的稳态视觉诱发电位（SSVEP）。该信号是脑电图（EEG）信号中的一个周期性成分，由周期性视觉刺激引发，其信噪比较高，因此易于检测。

该方法的一个缺点在于，获取 SSVEP 成分可能受到注意力、疲劳等难以控制的因素影响。在本实验中，我们选择了 15 Hz 的频率——根据文献记载，该频率为最佳值：既不过低而与 α 波活动混杂，也不过高以致所获信号幅值过小。在刺激环节，我们采用了一块定制的方形 LED 发光面板（尺寸为 80 mm × 80 mm），面板四个角各安装一个 LED，中心位置另设一个 LED，共计五个 LED。所有 LED 均采用 HLMP -EG1B-Z10DD 型，其波长为 626 nm，视角为 15°，最大亮度为 21000 mcd。这些 LED 由占空比为 50% 的矩形信号驱动，该信号通过脉冲宽度调制技术进行控制。为确保采集模块与刺激面板之间无相互干扰，刺激面板由独立的微控制器控制；两部分之间未采用导线连接；此外，在未连接受试者的情况下，对采集到的信号进行了检测，以排除刺激频率所对应的成分干扰。

### E. 所用电极与实验流程

十名健康受试者（八名男性、两名女性，年龄范围为20–40岁）参与了本实验。所有受试者在实验开始前均签署了知情同意书。实验流程符合《赫尔辛基宣言》的要求，并获得了深圳先进技术研究院伦理委员会的批准。所有与头发及皮肤接触的部件在每次使用前均经过消毒处理。受试者在舒适地坐在椅子上时进行实验。在所有实验中，LED面板与受试者眼睛之间的距离均保持在约0.5米。当受试者因刺激亮度过高而感到不适时，会在LED面板前放置一块半透明塑料片。为避免受试者疲劳，刺激面板会闪烁5秒，随后关闭5秒；单次记录时

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ef0a352d-9002-4d3c-9700-3583e2936ab8/markdown_2/imgs/img_in_image_box_110_102_589_366.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A16%3A19Z%2F-1%2F%2F9e24fe8e36271bdf706dc0c38a7047f1aa8dad7b68e96fe42217e05cd734b6ac" alt="Image" width="39%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图3. 已探索的电极类型</div> </div>


段的总时长为500秒。由于SSVEP的获取依赖于受试者的注意力，因此在记录过程中要求受试者专注于其中某一盏刺激用发光二极管；不过，受试者的头部及身体运动不受限制。

每位受试者均进行了多次记录 session。首先，通过使用四个无源电极同步采集信号进行记录。第一种电极为干式 Ag/AgCl 镀层电极（Florida Research Instruments Inc. 生产）。对于头发较短的受试者，采用短针型 TDE -200 电极（图 3c）；对于头发较长的受试者，则采用长针型 TDE -210 电极（图 3f）。第二种电极为定制电极，直径为 15 mm，针尖长度为 3 mm，其基体为镀有 0.3 μm 一层银的钢制基材（图 3b）。该基材采用基于[18]中所提设计方案的 3D 打印技术制造。我们未采取任何特殊措施来改善干式电极与皮肤的接触情况（例如皮肤刮擦或施加额外压力），因为在日常使用中这些情况并不常见。第三种电极为 TDE -201 湿式电极（图 3e），我们将其与导电凝胶（GT-10，武汉绿特科技有限公司，中国武汉）配合使用。第四种电极为经生理盐水浸泡的毛毡垫电极，取自 Emotiv EPOC + 头戴式设备（图 3a，Emotiv Inc.，澳大利亚），使用时需施加生理盐水溶液（ReNu MultiPlus）。四个电极固定于一条魔术贴带上，且电极间间距尽可能接近；操作过程中需注意避免将导电物质移离指定电极位置。在另一次实验中，采用未配备活性电极夹的 g.Sahara 金合金涂层电极头采集信号（图 3d）。所评估的电极置于枕叶区域（Oz 位置）——该部位的 SSVEP 分量最强[19]。

随后，采用 g.Sahara 系统的活性电极夹具对活性电极配置进行测试：先使用原装金合金涂层电极依次采集信号，随后再次使用安装在该活性电极夹具上的定制银涂层电极进行信号采集。在这些实验中，电极均安装于 g.GAMMAcap 设备的 Oz 位置。实验初期采用短针型（7 mm）金合金涂层电极；若信号采集失败，则重新使用长针型（16 mm）电极进行实验。

各组电极附着方式如图4所示。在所有记录实验中，对于BIAS（或GND）电极与REF电极，分别将粘性水凝胶电极（交流阻抗≤3 kΩ，直流偏移电压≤100 mV）附着于左侧和右侧乳突区。在施加电极前，使用砂纸对皮肤进行刮擦处理。

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ef0a352d-9002-4d3c-9700-3583e2936ab8/markdown_2/imgs/img_in_image_box_625_106_1113_261.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-12T06%3A16%3A19Z%2F-1%2F%2Fc46d9738f4981e02d85e4797393a0e2c2903434cc9adf45f41102aab71bf94f5" alt="Image" width="39%" /></div>


<div style="text-align: center;"><div style="text-align: center;">图4. 电极附着：(a, b) 分别为受试者（雌性与雄性）上的四个无源电极；1：湿电极；2）生理盐水浸润的毛毡垫；3）干燥的 Ag/AgCl 电极；4）银涂层（c、d）活性电极分别对女性和男性受试者进行测试。</div> </div>


### Ⅲ. 结果

测得的电极-皮肤阻抗值在不同受试者、人体不同测量部位以及不同实验 session 之间存在差异。在上一节中，我们列举了若干对测量精度有显著影响的因素；此外，有时还会遇到信号饱和的情况。为模拟真实环境，未要求受试者避免头部运动，这导致了运动伪影的产生。从实际应用角度而言，对电极-皮肤阻抗值进行排序进行比较是合理的。基于上述考虑，我们认为提供平均阻抗值数据是可接受的——这与[13]中的做法一致；我们剔除了无效数据，仅使用那些产生 SSVEP 的受试者所采集的数据。

### A. 电极-皮肤阻抗评估

电极-皮肤阻抗测量结果见表1。

<div style="text-align: center;"><div style="text-align: center;">表 I。测得阻抗（平均值）@125 Hz</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>电极</td><td style='text-align: center; word-wrap: break-word;'>干燥银/氯化银</td><td style='text-align: center; word-wrap: break-word;'>含盐的浸泡</td><td style='text-align: center; word-wrap: break-word;'>湿银/氯化银</td><td style='text-align: center; word-wrap: break-word;'>银涂上一层的</td><td style='text-align: center; word-wrap: break-word;'>黄金合金</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Avg. Imp. (k \Omega )</td><td style='text-align: center; word-wrap: break-word;'>360 k \Omega</td><td style='text-align: center; word-wrap: break-word;'>21 k \Omega</td><td style='text-align: center; word-wrap: break-word;'>17 k \Omega</td><td style='text-align: center; word-wrap: break-word;'>250 k \Omega</td><td style='text-align: center; word-wrap: break-word;'>208 k \Omega</td></tr></table>

图5a展示了其中一名受试者的实验结果。干燥的Ag/AgCl电极所测得的阻抗值升高表明其接触状态不稳定，且在电极贴附后立即出现退化现象。当使用镀金合金电极时，应考虑其设定时间因素——该时间参数对于确保电极与皮肤之间电化学界面的稳定化至关重要。为探究该设定时间，我们进行了单次持续时间较长的记录实验。在将电极贴附于受试者头部超过20分钟后，阻抗值达到了稳定水平（图5b）。

### B. 基于SSVEP的信号质量评估

我们在使用被动电极进行 SSVEP 采集方面取得了一定成效，但总体而言仍面临较大挑战。在主动电极配置中，金合金电极与银镀层电极在 SSVEP 采集方面均表现更优（图6）；其中，金合金镀层电极捕获到的 SSVEP 振幅更高。SVVEP 测量结果列于表Ⅱ中。尽管在所有测试的电极配置中，金合金镀层主动干式电极均展现出卓越的 SSVEP 采集性能，但其短针式版本即使在发长受试者身上也常无法成功采集到信号。

<div style="text-align: center;"><div style="text-align: center;">表II。</div> </div>


<div style="text-align: center;"><div style="text-align: center;">存在于SVVEP</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>电极</td><td style='text-align: center; word-wrap: break-word;'>干燥银/氯化银</td><td style='text-align: center; word-wrap: break-word;'>含盐的浸泡</td><td style='text-align: center; word-wrap: break-word;'>湿银/氯化银</td><td style='text-align: center; word-wrap: break-word;'>银被动式</td><td style='text-align: center; word-wrap: break-word;'>银激活</td><td style='text-align: center; word-wrap: break-word;'>黄金被动式</td><td style='text-align: center; word-wrap: break-word;'>黄金激活</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>存在比率</td><td style='text-align: center; word-wrap: break-word;'>2/10</td><td style='text-align: center; word-wrap: break-word;'>3/10</td><td style='text-align: center; word-wrap: break-word;'>5/10</td><td style='text-align: center; word-wrap: break-word;'>1/10</td><td style='text-align: center; word-wrap: break-word;'>3/6</td><td style='text-align: center; word-wrap: break-word;'>0/1</td><td style='text-align: center; word-wrap: break-word;'>8/9</td></tr></table>


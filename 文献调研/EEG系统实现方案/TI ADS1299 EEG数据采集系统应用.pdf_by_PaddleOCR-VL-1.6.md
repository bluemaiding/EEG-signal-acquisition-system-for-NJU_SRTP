# EEG data acquisition circuit system Based on ADS1299EEG FE

Deepshikha Acharya, Student Member IEEE, Asha Rani, Shivangi Agarwal

Instrumentation and Control Engineering Division.

NSIT Sec-3 Dwarka, University of Delhi, New Delhi, India

deepshikha.acharya@yahoo.in,

ashansit@gmail.com,

agarwal.shivangi@gmail.com

Abstract— The EEG analog front end evaluation module based on ADS1299 is presented in this paper. ADS1299EEG-FE is a recently introduced product by Texas Instruments enabling more efficient evaluation and prototyping of the EEG signals than most of the devices being used today. It is an eight-channel, 24 bit, low power, low noise, simultaneous sampling analog front end device for EEG signal acquisition and evaluation. This module uses MMBO Modular EVM motherboard that connects to the ADS1299EEG FE evaluation board using jumpers. This device provides a compact, cost effective mode of EEG signal evaluation with enhanced acquisition features enabling high levels of accuracy and portability.

Keywords— EEG data acquisition, ADS1299, analog front end evaluation module, MMBO, ADS1299EEG FE

## I. INTRODUCTION

Electroencephalography is one of the chief methods of detecting epileptic seizures, psychogenic non-epileptic seizures, migraine, encephalopathy and depression. EEG signals record the spontaneous electrical activity of the brain along the scalp over a period of time. Thus reliable EEG data acquisition is one of the chief aspects to analyse the EEG signals. ADS1299EEG FE is intended for evaluating and prototyping EEG FE signal using a simulator. Currently this model is used for development purposes and not for end equipment application.

The core is ADS1299 analog front end device for biopotential measurements and ADS1299EEG FE gives the EEG specific data acquisition module of the device. It is an eight-channel, 24-bit, simultaneous sampling device with low power and low noise features. It expedites the evaluation process and enables system development while keeping the device compact vis-à-vis size and providing a real-time simulator for signal evaluation.

## II. EXISTING EEG AFE MODELS

One of the existing models as suggested by Wenhui Quin et al. [1] in 2014 is a CMOS based bio-potential acquisition system. This device includes a capacitively coupled chopper instrumentation amplifier, spike filter and a variable gain amplifier. The device uses 0.35μm CMOS technology. Noise is 0.85μVrms (0.5-100HZ) and has an external 80 kHz clock.

Another compressed sensing AFE biosensor suggested by Daibashish Gangopadhyay, et al. [2] is based on  $ 0.13\mu m $ CMOS with alias-free sub-Nyquist acquisition through compressed sensing.

Shang-Lin Wu et al. [3] proposed a fully integrated 16 channel AFE circuitry comprising of differential difference amplifiers and DC offset rejection components. It has a noise efficiency factor 2.78 and total input referred noise of  $ 0.826\mu V_{rms} $. Also, it works in the target frequency range of  $ 0.1Hz-1.0 kHz $.

Seunghyun Lim et al. [4]suggested the use of AC coupled stabilised instrumentation amplifier for low noise and a capacitive impedance boosting loop for high input impedance. This method leads to an input impedance of 3.5GΩ and a CMRR of 139.1dB. This AFE was fabricated using a 0.18μm CMOS process. The input noise was measured to be 0.205μVrms in the bandwidth of 0.5Hz-100Hz.

A biopotential acquisition AFE suggested by Seunghyun Im et al. [5] provides effective DC offset and ripple rejection. This uses a capacitively coupled chopper instrumentation amplifier to achieve low noise. Input noise is 1.6 µVrms in a bandwidth from 1Hz to 100Hz. Ripple artifacts are reduced using a continuous time AC coupled ripple reduction loop and DC servo loop.

FPGA is used for devising the wireless healthcare monitor system as proposed by Kuen-Chih Lin and Wai-Chi Fang [6]. This highly integrated hardware design includes a biomedical front end device to acquire and digitize EEG or ECG data. This also includes a control interface to control front end circuits. Wireless Bluetooth is used to transmit the signal between processor and display platform.

Pavan Bhargava et al [7] designed a 262nW AFE for batteryless EEG acquisition. This 'deploy and forget' EEG system is capable of batteryless wireless transmission of neural data. It uses digital feedback loop to cancel electrode offset and noise pre-amplification. A dual-slope charge

sampling acquisition neural system is proposed by Seung Bae Lee et al [8]. This AFE uses the charge sampling technique for conditioning the acquired data-amplifying, filtering and sampling the data simultaneously. The PWM output is input into a circular shift register to produce a pseudo-digital output for wireless transmission. This system is 8-channel, fabricated on 0.35μm CMOS consuming 255μW. The input referred noise is 6.50μVrms in the 288-10k frequency range.

## III. SYSTEM STRUCTURE AND SCHEME OF ADS1299EEG FE

ADS1299 (for EEG application) hardware consists of the MMBO Modular EVM motherboard (as the digital control interface) connected to the ADS 1299EEG FE evaluation board. A universal AC to DC wall adapter is present to provide the +6V DC supply.

##### TABLE 1

<div style="text-align: center;"><div style="text-align: center;">Some of the features supported include-</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>HARDWARE FEATURES</td><td style='text-align: center; word-wrap: break-word;'>SOFTWARE FEATURES</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>&gt;Configurable -
-bipolar/unipolar supply operation
-internal/external clock
-DC coupled inputs
-reference electrode
-bias electrode
&gt;External bias electrode drive
&gt;External shield drive amplifier</td><td style='text-align: center; word-wrap: break-word;'>&gt;virtual oscilloscope, FFT, histogram for analysis
&gt;enable data exporting for data post processing</td></tr></table>

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//3bea1c5c-da44-4424-b1c2-69be3c458f11/markdown_1/imgs/img_in_image_box_632_108_1086_493.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A53Z%2F-1%2F%2F012a2e7725dd47816afb34d3b2fb17681894affb15be057c130fcba99232172e" alt="Image" width="38%" /></div>


Fig1: ADS1299EEG FE and the MMBO circuit boards.

<div style="text-align: center;"><div style="text-align: center;">Figure 1 gives the ADS1299EEG FE circuit board along with the MMBO control board. This evaluation module (EVM) is further connected to the computer using a USB port for analysis of the data. Figure 2 gives the schematic diagram for the ADS circuit board.</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//3bea1c5c-da44-4424-b1c2-69be3c458f11/markdown_1/imgs/img_in_image_box_149_954_859_1373.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A53Z%2F-1%2F%2Fb264e71f3dd29186c23979ca60c38079f1403dad2647d5a493e58c5a697e7bdd" alt="Image" width="59%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Fig2: ADS1299EEG FE schematic</div> </div>


## IV. HARDWARE DESIGN AND COMPONENTS

The ADS1299EEG FE board is configured (Fig.3) to be used with MMBO data converter.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//3bea1c5c-da44-4424-b1c2-69be3c458f11/markdown_2/imgs/img_in_image_box_109_230_594_667.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A55Z%2F-1%2F%2Fd0c8fccd0d3b291cfb228562ff290507d0260fec212d9f694f04ed307cad83f5" alt="Image" width="40%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Fig3: ADS 1299 EEG functional block diagram [8]</div> </div>


External support circuitry provided for testing includes external references, clocks, lead-off resistors and shield drive amplifiers. Some of the hardware components are-

Power Supply: The main power supplies for the front-end board are supplied by MMBO through jumper J4. ADS1299EEG FE is set for a default unipolar analog supply of +5V and +1.8V or +3V digital supply.

Clock: ADS1299 has an on-chip oscillator circuit with a frequency of  $ 2.048 \pm 5\% $ MHz powered by +1.8V or +3V digital supply. The provision of attaching an external clock is also present for higher accuracy needs.

- Reference: There is an on-chip reference circuit which provides reference voltages. External reference can be provided using U3 generator and driver buffer.

- Analog inputs: The device board is designed for 8 channel input. It works on 2 modes-

1) Differential Input Mode

2) Single Ended Inputs

Apart from these hardware features, some of the other system on chip features are-

- On-chip bias amplifier and oscillator

Programmable MUX to enable setting of reference and bias electrode.

- DC/AC lead off detection

- Low channel noise (1μVpp for 65Hz bandwidth)

- Eight integrated INAs and eight 24-bit ADCs

Data rates of 250 to 16,000 samples per second

## V. SOFTWARE PACKAGE GUI AND CHANNEL REGISTERS

The ADS1299EEG FE evaluation module GUI has the following features:

- ADC register: This tab includes all the control registers (channel registers, LOFF and BIAS, GPIO and other registers, register map) in a series of tabs

- Analysis: This tab provides different ways to interpret the acquired data in a series of related tabs (Scope, FFT, Histogram)

Apart from these, there is an ‘About tab’ and ‘Save tab’ for providing information about the EVM and saving the data respectively.

Registers: The following are the ADC registers and their functions (as present in ADS1299EEG FE)-

- Global channel Register:

This allows the user to manipulate the device configuration such as MRB/Daisy-chain mode, clock connection, data rate, internal test source amplitude and frequency, reference voltage, bias drive and the lead-off registers.

- Channel Control Registers:

This enables the user to configure the front end MUX globally or individually.

GPIO and Other Registers:

This controls the four general purpose I/O pins, SRB1 control, pulse mode control and lead off comparators.

Lead-Off and BIAS Registers:

This includes controls for lead-off detection, lead-off status register, bias voltage and internal bias drive amplifier.

Register Map:

This allows the user to view the state of all the internal registers.

 $ \underline{\text{Analysis:}} $ This measures the exact amplitude of the input signals from each channel. Also, noise, sampling rate, PGA gain can also be evaluated.

Waveform examination tool: This helps zoom in the waveform for selective analysis.

- Histogram tool: This gives the bin separation of different amplitudes of the EEG waveform harmonics in the form of histograms.

FFT tool: This allows the user to examine the channel specific spectrum and also evaluate SNR, THD, CMRR, etc.

## VI. SYSTEM CHARACTERISTICS

Following are some of the electrical characteristics of the ADS1299 that makes it superior to some of its counterparts.

- Input referred noise-  $ 1\mu V_{pp} $ for a frequency range of 0.01-70Hz

- Offset error - 60μV

Gain error-0.1% of full scale

Common mode rejection ratio-(-)120dB  $ [f_{CM}=50Hz $ and 60Hz]

- Total Harmonic Distortion- (-)99dB  $ [V_{IN}=-0.5\text{dBFs}, f_{IN}=10\text{Hz}] $

Some of the characteristic plots of the electrical characteristics of ADS1299 [10]

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//876f47f7-d5ab-45e3-bc56-49c35a297028/markdown_0/imgs/img_in_chart_box_88_260_557_544.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A48Z%2F-1%2F%2Fe1b9e94432f550c49a9a18f06ef473ad332e73f034369446591716728e277b2f" alt="Image" width="39%" /></div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//876f47f7-d5ab-45e3-bc56-49c35a297028/markdown_0/imgs/img_in_chart_box_106_561_562_862.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A48Z%2F-1%2F%2F65ea5412758403625c40e8672ba01243630cfc4bb2b24bf157e28c35bbd90c0c" alt="Image" width="38%" /></div>


<div style="text-align: center;"><div style="text-align: center;">COMMON-MODE REJECTION RATIO vs FREQUENCY</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//876f47f7-d5ab-45e3-bc56-49c35a297028/markdown_0/imgs/img_in_chart_box_99_901_568_1190.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A48Z%2F-1%2F%2Fc4275408ae51da0e20871441077869432c9ed34599a16e20accdb659268bc7ea" alt="Image" width="39%" /></div>


<div style="text-align: center;"><div style="text-align: center;">THD vs FREQUENCY</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//876f47f7-d5ab-45e3-bc56-49c35a297028/markdown_0/imgs/img_in_chart_box_622_122_1099_425.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A49Z%2F-1%2F%2F20a8d8d2370622c9538682a42baaeedb90cb29a5e67a21a4ed74ec9d00999015" alt="Image" width="40%" /></div>


## VII. EVM TEST OPTIONS

### (a) On-Chip Input Short

This test gives the channel noise present and the offset. To conduct this test, the input is internally shorted by setting the input MUX of each channel to 001. Control registers are set such that gain is 24, SRB2 is open, channel input shorted and power-down is normal.

#### (b) External Input Short

Here the positive and negative input channels are tied to a common voltage via a  $ 5k\Omega $ resistor. This test is used to determine the input bias current on noise. Here, the bias current appears as a DC offset because of the input  $ 5k\Omega $ impedance.

#### (c) Common Reference on Negative Inputs

Here all negative inputs are connected to a common reference. Consequently an on-board test using this setting is used to check the noise present. The noise in this test includes the channel noise and that of the two  $ 5k\Omega $ resistors.

#### (d) Buffered Common Reference Input

The previous test yields leakage current of the order of 3.2nA for a 16 channel system which increases progressively with increase in the number of channels. To avoid this, the common reference is buffered before connecting all negative inputs. Reduced leakage current however has a trade-off with increased noise introduced by an additional op-amp (buffer).

#### (e) Test Signal and Other MUX inputs

The internally generated test signal is used to check signal integrity while the MUX is used to measure supply voltage, temperature, etc.

#### (f) Arbitrary Input Signal

Any arbitrary input signal can be fed via J6 and the corresponding results obtained. This can be done by either using the differential input method or the single ended input method.

## VIII. CONCLUSION

ADS1299EEG analog front end module provides an overall improvement in the existing technologies. This 8 channel simultaneous sampling device provides low noise, low power

data acquisition. Apart from these, it has a host of hardware programmable features which makes it user friendly. The software provides a host of features for data analysis and evaluation thus giving signal processors an apt simulation platform.

##### ACKNOWLEDGMENT

Special thanks for all the facility, the support and encouragement which was received by me from the members of the Research Lab of the Instrumentation & Control Engineering Division, Netaji Subhas Institute of Technology, New Delhi.

## REFERENCES

[1] W Qin; K Ke; Y Wang; Y Qin; T Yi; Z Hong, "A low power analog front-end for portable biopotential acquisition systems," Solid-State and Integrated Circuit Technology (ICSICT), 2014 12th IEEE International Conference on, vol., no., pp.1,3, 28-31 Oct. 2014

[2] D. Gangopadhyay, .; E G Allstot, .; AMR Dixon, .; K Natarajan, ; S Gupta,.; D.J Allstot,., "Compressed Sensing Analog Front-End for Bio-Sensor Applications," Solid-State Circuits, IEEE Journal of, vol.49, no.2, pp.426,438, Feb. 2014

[3] S L Wu1, P-T Huang, T C Huang, K N Chen, J C Chiou, K H Chen, C-T Chiu, HM Tong, C T Chuang and W Hwang, Energy-Efficient Low-Noise 16-Channel AnalogFront-End Circuit for Bio-potential Acquisition

[4] S Lim; C Seok; H H Kim; H Song; H Ko, "A fully integrated electroencephalogram (EEG) analog front-end IC with capacitive input impedance boosting loop," Custom Integrated Circuits Conference (CICC), 2014 IEEE Proceedings of the , vol., no., pp.1,4, 15-17 Sept. 2014

[5] S Im; C Seok; H H Kim; H Song; H Ko; D D Cho, "A versatile biopotential acquisition analog front end IC with effective DC offset and ripple rejection," Integrated Circuits (ISIC), 2014 14th International Symposium on , vol., no., pp.504,507, 10-12 Dec. 2014

[6] KC Lin; W C Fang, "A highly integrated hardware design implemented on FPGA for a wireless healthcare monitoring system," Consumer Electronics - Taiwan (ICCE-TW), 2014

IEEE International Conference on, vol., no., pp.187,188, 26-28 May 2014

[7] Bhargava, P.; Hairston, W.D.; Proie, R.M., "A 262nW analog front end with a digitally-assisted low noise amplifier for batteryless EEG acquisition," SOI-3D-Subthreshold Microelectronics Technology Unified Conference (S3S), 2014 IEEE, vol., no., pp.1,2, 6-9 Oct. 2014

[8] Lee SB, Lee B, Gosselin B, Ghovanloo M. A Dual Slope Charge Sampling Analog Front-End for a Wireless Neural Recording System. Conference proceedings: Annual International Conference of the IEEE Engineering in Medicine and Biology Society IEEE Engineering in Medicine and Biology Society Annual Conference. 2014:2014:3134-3137.

[9] EEG Front-End Performance Demonstration Kit, User's Guide SLAU443A-May 2012-Revised October 2014

[10] Low-Noise, 8-Channel, 24-Bit Analog Front-End for Biopotential Measurements, SBAS499A –July 2012–Revised August 2012


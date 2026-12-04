# EEG Front-End Performance Demonstration Kit

This user's guide describes the characteristics, operation, and use of the ADS1299EEG-FE. This EVM is an evaluation module for the ADS1299, an eight-channel, 24-bit, low-power; integrated analog front-end (AFE) designed for electroencephalography (EEG) applications. The ADS1299ECG-FE is intended for prototyping and evaluation. This user's guide includes a complete circuit description, schematic diagram, and bill of materials.

The following related documents are available through the Texas Instruments web site at  $ \underline{\text{www.ti.com}} $.



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Device</td><td style='text-align: center; word-wrap: break-word;'>Literature Number</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299</td><td style='text-align: center; word-wrap: break-word;'>SBAS499</td></tr></table>

## Contents

1 ADS1299EEG-FE Overview.....4    
1.1 Important Disclaimer Information.....4    
1.2 Information About Cautions and Warnings.....4    
2 Overview.....5    
2.1 Introduction.....5    
2.2 Supported Features.....5    
2.3 Features Not Supported in Current Version.....5    
2.4 ADS1299EEG-FE Hardware.....5    
2.5 Factory Default Jumper Settings.....6    
3 Software Installation.....7    
3.1 Minimum Requirements.....7    
3.2 Installing the Software.....7    
3.3 Install the ADS1299 EVM Hardware Drivers.....10    
4 ADS1299EEG-FE Daughter Card Hardware Introduction.....13    
4.1 Power Supply.....14    
4.2 Clock.....15    
4.3 Reference.....16    
4.4 Accessing ADS1299 Analog Signals.....16    
4.5 Accessing ADS1299 Digital Signals.....16    
4.6 Analog Inputs.....17    
5 Using the Software: ADS1299 Control Registers and GUI.....18    
5.1 Overview and Features.....18    
5.2 Global Channel Registers.....19    
5.3 Channel Control Registers.....19    
5.4 GPIO and Other Registers.....23    
5.5 Lead-Off and BIAS Registers.....23    
5.6 Register Map.....26    
6 ADS1299EEG-FE Analysis Tools.....27    
6.1 Scope Tab.....27    
6.2 Histogram Tool.....28    
6.3 FFT Tool.....29    
7 EEG Specific Features.....32    
7.1 Reference Signal and Patient Bias Signal.....32

Intel, Pentium, Celeron are registered trademarks of Intel Corporation. SPI is a trademark of Motorola.

##### www.ti.com

7.2 Lead-Off Detection ..... 36    
7.3 External Calibration/Test Signals ..... 40    
8 Test Options on the EVM ..... 43    
8.1 On-Chip (ADS1299) Input Short ..... 43    
8.2 External Input Short with 5K Resistor ..... 44    
8.3 Noise with Common Reference on Negative Inputs ..... 46    
8.4 Noise with Buffered Common Reference Input ..... 48    
8.5 Internally Generated Test Signal and Other Multiplexer Inputs ..... 49    
8.6 Arbitrary Input Signal ..... 49    
9 Bill of Materials, Layouts and Schematics ..... 50    
9.1 ADS1299EEG-FE Front-End Board Schematics ..... 50    
9.2 Printed Circuit Board Layout ..... 54    
9.3 Bill of Materials ..... 57    
9.4 ADS1299EEG-FE Power-Supply Recommendations ..... 59

#### List of Figures

1 ADS1299EEG-FE Kit.....6    
2 Executable to Run ADS1299 Software Installation.....7    
3 Initialization of ADS1299EEG-FE.....8    
4 License Agreement.....8    
5 Installation Process.....9    
6 USBStyx Driver Preinstallation.....9    
7 Completion of ADS1299 Software Installation.....10    
8 New Hardware Wizard.....10    
9 New Hardware Wizard Screen 3.....11    
10 Completion of the Initial USB Drive.....11    
11 Second 'New Hardware' Wizard.....12    
12 Install the USBStyx Driver.....12    
13 ADS1299 EEG-FE Front End Block Diagram.....14    
14 Input Configurations Supported by the EEG-FE a) Differential Inputs b) Single-Ended Inputs.....17    
15 File Save Option Under 'Save' Tab.....18    
16 Channel Registers GUI for Global Registers.....19    
17 Input Multiplexer for a Single Channel (MAIN = [000 or 110 or 111]).....20    
18 Channel Control Registers GUI Panel.....20    
19 Register Bit for SRB1 Routing.....20    
20 Internal Test Signals.....21    
21 Simplified Diode Arrangement.....22    
22 Eight Channel Read of Internal Temperature Data.....22    
23 GPIO Control Register GUI Panel.....23    
24 LOFF_STATP and LOFF_STATN Comparators.....24    
25 LOFF_SENSP and LOFF_SENS N Registers GUI Panel.....24    
26 Lead-Off Status Indicator.....25    
27 BIAS_SENSP and BIAS_SENS GUI Panel.....26    
28 Device Register Settings.....26    
29 Scope Tool Features.....27    
30 Zoom Option on the Waveform Examination Tool.....28    
31 Histogram Bins for Input Short Noise.....29    
32 Analysis : FFT Graph of Input Short Test.....30    
33 Analysis : FFT : AC Analysis Parameters : Windowing Options.....31    
34 Analysis : FFT : FFT Analysis : Input Short Condition.....31    
35 Changing the User-Defined Dynamic Range for Channel 1.....32

##### www.ti.com

36 Dedicated Reference and Bias Electrode ..... 33    
37 Programmable Reference and Bias Electrode ..... 34    
38 Settings for Normal Electrode ..... 35    
39 Configuring BIASREF and Bias Drive Buffer ..... 35    
40 Setting up the Bias Drive Loop ..... 36    
41 Setting the LOFF Register Bits ..... 37    
42 Configuring the Lead Off Comparator ..... 37    
43 Lead off Status Registers ..... 37    
44 Scope tab for Impedance Measurement at 31.25 Hz ..... 38    
45 FFT Analysis for Impedance Measurement at 31.25 Hz ..... 39    
46 Scope Tab for Impedance Measurement at fDR/4 (DR = 4ksps) ..... 40    
47 Multiplexer Setting for Calibration with Electrode Disconnected ..... 41    
48 Multiplexer Setting with Positive Electrode Connected to Test Signal ..... 42    
49 Multiplexer Setting with Both Electrodes Connected to Test Signal ..... 43    
50 Channel Settings for Input Short Test ..... 44    
51 Scope Tab for Input Short Test ..... 44    
52 Channel Settings for External Input Short Test ..... 45    
53 Scope Showing Noise for Input Short with 5k Resistors ..... 46    
54 MISC1 Register Setting for SRB1 ..... 47    
55 Noise with Negative Input Connected to SRB1 Pin ..... 47    
56 Noise with OPA376 in SRB1 Path ..... 48    
57 Scope Tab with Sinusoidal Inputs on AIN1 ..... 49    
58 ADS1299EEG-FC Schematic ..... 50    
59 ADS1299EEG-FC Jumper Schematic ..... 51    
60 ECG Power Supplies ..... 52    
61 External Reference Drivers (Not Installed) ..... 53    
62 ECG MDK Board Interface Adapter ..... 53    
63 ADS1299EEG-FE Top Assembly ..... 54    
64 ADS1299EEG-FE Top Layer ..... 54    
65 ADS1299EEG-FE Internal Layer (1) ..... 55    
66 ADS1299EEG-FE Internal Layer (2) ..... 55    
67 ADS1299EEG-FE Bottom Layer ..... 56    
68 ADS1299EEG-FE Bottom Assembly ..... 56    
69 Recommended Power Supply for ADS1299EEG-FE ..... 59

##### List of Tables

1 Factory Default Jumper Settings ..... 6    
2 Power Supply Test Points ..... 15    
3 Analog Supply Configurations ..... 15    
4 Digital Supply Configurations ..... 15    
5 Clock Jumper Options ..... 15    
6 External Reference Jumper Options ..... 16    
7 Test Signals ..... 16    
8 Serial Interface Pin Out ..... 16    
9 Dedicated Reference Drive Options through REF_ELEC ..... 33    
10 Bill of Materials ..... 57

## 1 ADS1299EEG-FE Overview

### 1.1 Important Disclaimer Information

#### CAUTION

The ADS1299EEG-FE is intended for feasibility and evaluation testing only in laboratory and development environments. This product is not for diagnostic use.

The ADS1299EEG-FE is to be used only under these conditions:

- The ADS1299EEG-FE is intended only for electrical evaluation of the features of the ADS1299 device in a laboratory, simulation, or development environment.

- The ADS1299EEG-FE is not intended for direct interface with a patient, patient diagnostics, or with a defibrillator.

- The ADS1299EEG-FE is intended for development purposes ONLY. It is not intended to be used as all or part of an end-equipment application.

- The ADS1299EEG-FE should be used only by qualified engineers and technicians who are familiar with the risks associated with handling electrical and mechanical components, systems, and subsystems.

- You are responsible for the safety of yourself, your fellow employees and contractors, and your co-workers when using or handling the ADS1299EEG-FE. Furthermore, you are fully responsible for the contact interface between the human body and electronics; consequently, you are responsible for preventing electrical hazards such as shock, electrostatic discharge, and electrical overstress of electric circuit components.

### 1.2 Information About Cautions and Warnings

This document contains caution statements. The information in a caution statement is provided for your protection. Be sure to read each caution carefully.

#### CAUTION

This is an example of a caution statement. A caution statement describes a situation that could potentially damage your software or equipment.

## 2 Overview

### 2.1 Introduction

The ADS1299EEG-FE is intended for evaluating the ADS1299 low-power, low noise 24-bit, simultaneously sampling, eight-channel front-end for EEG applications. The digital SPI™ control interface is provided by the MMB0 Modular EVM motherboard (Rev. D or higher) that connects to the ADS1299EEG FE evaluation board (Rev A). The ADS1299EEG-FE (see Figure 1) is NOT a reference design for EEG applications; rather, its purpose is to expedite evaluation and system development. The output of the ADS1299 yields a raw, unfiltered EEG signal.

The MMB0 motherboard allows the ADS1299EEG-FE to be connected to the computer via an available USB port. This manual shows how to use the MMB0 as part of the ADS1299EEG-FE, but does not provide technical details about the MMB0 itself.

Throughout this document, the abbreviation EVM and the term evaluation module are synonymous with the ADS1299EEG-FE.

### 2.2 Supported Features

#### Hardware Features:

- Configurable for bipolar or unipolar supply operation

- Configurable for internal and external clock and reference via jumper settings

- Configurable for dc-coupled inputs

• External bias electrode drive

• Option to provide a common reference to all channels negative terminals.

• Option to select any electrode as reference electrode

• Option to choose any electrode as bias electrode

• External shield drive amplifier

#### Software Features:

• Analysis tools including a virtual oscilloscope, histogram, FFT.

• Data export for post-processing of raw EEG data

### 2.3 Features Not Supported in Current Version

NOTE:

The following features are NOT SUPPORTED by the current version of the evaluation kit.

• Real-time data processing

• AC lead-off detection filters

### 2.4 ADS1299EEG-FE Hardware

Figure 1 shows the hardware included in the ADS1299EEG-FE kit. Contact the factory if any component is missing. Also, it is highly recommended that you check the TI website at  $ \underline{\text{http://www.ti.com}} $ to verify that you have the latest software.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//11ddc60d-45ac-4fed-bd23-b257d6d26d1b/markdown_2/imgs/img_in_image_box_304_169_919_732.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A45Z%2F-1%2F%2Ff92ed8e80d4ac14a923ef6868a948cb0f76a2255abbb70b05c0633e1b8385c84" alt="Image" width="50%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 1. ADS1299EEG-FE Kit</div> </div>


The complete kit includes the following items:

• ADS1299EEG FE printed circuit board (PCB), Rev A

• MMB0 (Modular EVM motherboard, Rev D or higher)

### 2.5 Factory Default Jumper Settings

<div style="text-align: center;"><div style="text-align: center;">Table 1. Factory Default Jumper Settings</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Jumper Name</td><td style='text-align: center; word-wrap: break-word;'>Settings</td><td style='text-align: center; word-wrap: break-word;'>Comment</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP1</td><td style='text-align: center; word-wrap: break-word;'>Not Installed</td><td style='text-align: center; word-wrap: break-word;'>Used for programmable bias drive.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP2</td><td style='text-align: center; word-wrap: break-word;'>2-3</td><td style='text-align: center; word-wrap: break-word;'>Unipolar analog supply (AVDD = 5V)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP3</td><td style='text-align: center; word-wrap: break-word;'>Not Installed</td><td style='text-align: center; word-wrap: break-word;'>Related to external reference generation circuitry</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP4</td><td style='text-align: center; word-wrap: break-word;'>1-2</td><td style='text-align: center; word-wrap: break-word;'>5V supply to board</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP5</td><td style='text-align: center; word-wrap: break-word;'>Not Installed</td><td style='text-align: center; word-wrap: break-word;'>Option to provide hardware PWDN signal.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP6</td><td style='text-align: center; word-wrap: break-word;'>1-2</td><td style='text-align: center; word-wrap: break-word;'>BIAS_ELEC to onboard midsupply</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP7</td><td style='text-align: center; word-wrap: break-word;'>1-2</td><td style='text-align: center; word-wrap: break-word;'>Route REF_ELEC to buffer input (buffer output is not used by default)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP8</td><td style='text-align: center; word-wrap: break-word;'>1-2</td><td style='text-align: center; word-wrap: break-word;'>Route REF_ELEC directly to SRB1</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP17</td><td style='text-align: center; word-wrap: break-word;'>Not Installed</td><td style='text-align: center; word-wrap: break-word;'>Related to shield drive circuitry</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP18</td><td style='text-align: center; word-wrap: break-word;'>2-3</td><td style='text-align: center; word-wrap: break-word;'>Clock from Oscillator on the EVM</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP19</td><td style='text-align: center; word-wrap: break-word;'>1-2</td><td style='text-align: center; word-wrap: break-word;'>Power for Oscillator on the EVM</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP20</td><td style='text-align: center; word-wrap: break-word;'>1-2</td><td style='text-align: center; word-wrap: break-word;'>Unipolar supply (AVSS = 0V)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP21</td><td style='text-align: center; word-wrap: break-word;'>1-2</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP22</td><td style='text-align: center; word-wrap: break-word;'>2-3</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP23</td><td style='text-align: center; word-wrap: break-word;'>1-2</td><td style='text-align: center; word-wrap: break-word;'>CLKSEL = 0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP24</td><td style='text-align: center; word-wrap: break-word;'>2-3</td><td style='text-align: center; word-wrap: break-word;'>Digital supply (DVDD =3.3)</td></tr></table>

<div style="text-align: center;"><div style="text-align: center;">Table 1. Factory Default Jumper Settings (continued)</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Jumper Name</td><td style='text-align: center; word-wrap: break-word;'>Settings</td><td style='text-align: center; word-wrap: break-word;'>Comment</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP25</td><td style='text-align: center; word-wrap: break-word;'>1-2/ 3-4/5-6</td><td style='text-align: center; word-wrap: break-word;'>- BIAS_ELEC connected to all INPs\n- BIAS_ELEC connected to all INMs\n- BIAS_ELEC shorted to REF_ELEC which connects to SRB1</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>J6</td><td style='text-align: center; word-wrap: break-word;'>5-6/ 7-8/ 9-10/ ... 32-34 / 35-36</td><td style='text-align: center; word-wrap: break-word;'>connect jumpers on all channels</td></tr></table>

## 3 Software Installation

### 3.1 Minimum Requirements

Before installing the software that is intended for use with the EVM kit, verify that your PC meets the minimum requirements outlined in this section.

#### 3.1.1 Required Setup for ADS1299EEG-FE Software

Install the software on a PC-compatible computer that meets these specifications:

- Intel $ ^{\circledR} $ Pentium $ ^{\circledR} $ III/ Celeron $ ^{\circledR} $ processor, 866 MHz or equivalent

• Minimum 256MB of RAM (512MB or greater recommended)

USB 1.1-compatible input

Hard disk drive with at least 200MB free space

- Microsoft® Windows® XP operating system with SP2 (Windows Vista and Windows 7 are NOT supported at this time)

• Mouse or other pointing device

- 1280 x 960 minimum display resolution

### 3.2 Installing the Software

CAUTION

Do not connect the ADS1299EEG-FE hardware before installing the software on a suitable PC. Failure to observe this caution may cause Microsoft Windows to not recognize the ADS1299EEG-FE.

The latest software is available from the TI web site at  $ \underline{\text{www.ti.com/ads1299}} $. Check the ADS1299 Product Folder on the TI web site regularly for updated versions.

To install the ADS1299 software, click on the executable shown in Figure 2. Then follow the prompts illustrated in Figure 3 through Figure 7.



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Name</td><td style='text-align: center; word-wrap: break-word;'>Size</td><td style='text-align: center; word-wrap: break-word;'>Type</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ads1299-eeg-fe-1.0.0.exe</td><td style='text-align: center; word-wrap: break-word;'>159,612 KB</td><td style='text-align: center; word-wrap: break-word;'>Application</td></tr></table>

<div style="text-align: center;"><div style="text-align: center;">Figure 2. Executable to Run ADS1299 Software Installation</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//415dbec6-d460-4bba-bfe6-b41ae6a4db9d/markdown_1/imgs/img_in_image_box_271_170_954_695.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A42Z%2F-1%2F%2F6a64758dd2d5ca870aa0dbefb1219f1830f865c885b0042b874f772aa9f1bb0a" alt="Image" width="55%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 3. Initialization of ADS1299EEG-FE</div> </div>


You must accept the license agreement (shown in Figure 4) before you can proceed with the installation.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//415dbec6-d460-4bba-bfe6-b41ae6a4db9d/markdown_1/imgs/img_in_image_box_269_803_952_1332.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A42Z%2F-1%2F%2Faf0d72959bb250dce12fc5b0591ecc940f28af326dc0294259b51a6fcb62a6a1" alt="Image" width="55%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 4. License Agreement</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//415dbec6-d460-4bba-bfe6-b41ae6a4db9d/markdown_2/imgs/img_in_image_box_270_170_952_696.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A43Z%2F-1%2F%2Fc4f3a060fe0b260d3b682eecec0bcfd865f1602b47b0660dc4c301209f7f9ca8" alt="Image" width="55%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 5. Installation Process</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//415dbec6-d460-4bba-bfe6-b41ae6a4db9d/markdown_2/imgs/img_in_image_box_270_775_950_1300.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A43Z%2F-1%2F%2Ffa51824aa26ff78c4af8c6f7339da08d729c18f05092672bbec467aa714cc0ac" alt="Image" width="55%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 6. USBStyx Driver Preinstallation</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//981e263d-a728-4d05-8be7-35c0741bb348/markdown_0/imgs/img_in_image_box_271_170_953_694.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A41Z%2F-1%2F%2Fc03766e7b5e3909d2a7d4e9dc9e13f14ee98e21609b0f90c023363ef00a2d843" alt="Image" width="55%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 7. Completion of ADS1299 Software Installation</div> </div>


### 3.3 Install the ADS1299 EVM Hardware Drivers

Apply power to the MMB0 using the supplied wall mount power supply and connect the MMB0 to your PC via any available USB port. There are two USB drivers which will be installed. Follow the steps shown in the figures below to install the USB drivers.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//981e263d-a728-4d05-8be7-35c0741bb348/markdown_0/imgs/img_in_image_box_272_902_953_1425.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A41Z%2F-1%2F%2Fe5593ce63e708a6abe22606a06460da9c3a4c4fc899c4983a950a5341c396c44" alt="Image" width="55%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 8. New Hardware Wizard</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//981e263d-a728-4d05-8be7-35c0741bb348/markdown_1/imgs/img_in_image_box_272_169_953_692.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A42Z%2F-1%2F%2Fabce35a1e345fc3aaa727ffd58022d6c0c70323e002a62c6694aacb36c91f870" alt="Image" width="55%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 9. New Hardware Wizard Screen 3</div> </div>


Click Next and allow the wizard to find and install the driver.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//981e263d-a728-4d05-8be7-35c0741bb348/markdown_1/imgs/img_in_image_box_272_803_952_1326.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A42Z%2F-1%2F%2F5763ad8fb84621a6404fcfb048d1225352640b43ccd9a2a91352ad3fb850c373" alt="Image" width="55%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 10. Completion of the Initial USB Drive</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//981e263d-a728-4d05-8be7-35c0741bb348/markdown_2/imgs/img_in_image_box_266_154_955_793.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A43Z%2F-1%2F%2Fec380d4b25e7ce67ed2de9ff9448ce276e8867e8cad1b6f0a791b41ac9b062dd" alt="Image" width="56%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 11. Second 'New Hardware' Wizard</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//981e263d-a728-4d05-8be7-35c0741bb348/markdown_2/imgs/img_in_image_box_270_896_956_1427.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A43Z%2F-1%2F%2Fe57d4eba001a5a8b64da7c439193b2be0a0973a1abb0b4e2bbab132b16707676" alt="Image" width="56%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 12. Install the USBStyx Driver</div> </div>


By this time the ADS1299EEG FE software will have prompted the user an with error message. Click 'OK'. It may be necessary to close the program, power cycle the ADS1299EEG FE and restart the program. This process may need to be done again should you plug the ADS1299ECG FE into a different USB port on your computer.

## 4 ADS1299EEG-FE Daughter Card Hardware Introduction

#### CAUTION

Many of the components on the ADS1299EEG-FE are susceptible to damage by electrostatic discharge (ESD). Customers are advised to observe proper ESD handling procedures when unpacking and handling the EVM, including the use of a grounded wrist strap, bootstraps, or mats at an approved ESD workstation. An electrostatic smock and safety glasses should also be worn.

The ADS1299 ECG front-end evaluation board is configured to be used with the TI MMB0 data converter evaluation platform. The key features of the ADS1299 system on a chip (SOC) are:

• Eight integrated INAs and eight 24-bit high-resolution ADCs

Low channel noise of  $ 1\ \mu V_{pp} $ for 65-Hz bandwidth

Low power consumption (5mW/channel)

• Data rates of 250SPS to 16kSPS

- 5V unipolar or bipolar analog supply, 1.8V to 3.6V digital supply.

DC /AC Lead off detection

• On-chip oscillator

• On-chip bias amplifier

• Versatile MUX to enable programmable reference and bias electrode

• SPI data interface

The ADS1299EEG-FE can be used to evaluate the performance of ADS1299 chip. Users can provide any type of signal directly to the ADS1299 through a variety of hardware jumper settings (J6, JP25). External support circuits are provided for testing purposes such as external references, clocks, lead-off resistors, and shield drive amplifiers.

Figure 13 shows the functional block diagram with important jumper names for the EVM.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//bc993603-7f25-455a-ba05-d139bef0dc02/markdown_1/imgs/img_in_image_box_113_171_1112_976.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A43Z%2F-1%2F%2F4a253d7cb6e483d510dd0ce849f1970e1e7c6a9e175e3e696351a3f2ecb3818b" alt="Image" width="81%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 13. ADS1299 EEG-FE Front End Block Diagram</div> </div>


The ADS1299EEG-FE board is a four-layer circuit board. The board layout is provided in Section 9; the schematics are appended to this document. The following sections explain some of the hardware settings possible with the EVM for evaluating the ADS1299 under various test conditions.

### 4.1 Power Supply

The EEG front-end EVM mounts on the MIMBU EVM with connectors J2, J3 and J4. The main power supplies (+5V, +3V and +1.8V) for the front-end board are supplied by the host board (MMB0) through connector J4. All other power supplies needed for the front-end board are generated on board by power management devices. The EVM is shipped in +5V unipolar supply configuration.

The ADS1299 can operate from +5.0V analog supply (AVDD/AVSS) and +1.8V to +3.0V digital supply (DVDD). A bipolar analog supply ( $ \pm2.5 $V) can be used as well. The analog power consumption of the front-end board can be measured by the current flowing through the JP2 jumper and JP20 jumper. The ADS1299 can be powered down by shorting jumper JP5.

Test points TP5, TP6, TP7, TP8, TP9, TP10, and TP14 are provided to verify that the host power supplies are correct. The corresponding voltages are shown in Table 2.

<div style="text-align: center;"><div style="text-align: center;">Table 2. Power Supply Test Points</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Test Point</td><td style='text-align: center; word-wrap: break-word;'>Voltage</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>TP7</td><td style='text-align: center; word-wrap: break-word;'>+5.0V</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>TP9</td><td style='text-align: center; word-wrap: break-word;'>+1.8V</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>TP10</td><td style='text-align: center; word-wrap: break-word;'>+3.3V</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>TP5</td><td style='text-align: center; word-wrap: break-word;'>+5.0V</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>TP13</td><td style='text-align: center; word-wrap: break-word;'>+2.5V</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>TP6</td><td style='text-align: center; word-wrap: break-word;'>-2.5V</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>TP8</td><td style='text-align: center; word-wrap: break-word;'>GND</td></tr></table>

The front-end board must be properly configured in order to achieve the various power-supply schemes. The default power-supply setting for the ADS1299EEG-FE is a unipolar analog supply of 5V and DVDD of either +3V or +1.8V. Table 3 shows the board and component configurations for each analog power-supply scheme; Table 4 shows the board configurations for the digital supply.

<div style="text-align: center;"><div style="text-align: center;">Table 3. Analog Supply Configurations</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td rowspan="2">Power Supplies</td><td style='text-align: center; word-wrap: break-word;'>Unipolar Analog Supply</td><td style='text-align: center; word-wrap: break-word;'>Bipolar Analog Supply</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>5V</td><td style='text-align: center; word-wrap: break-word;'>$ \pm $2.5V</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP2 (AVDD)</td><td style='text-align: center; word-wrap: break-word;'>2-3 (default)</td><td style='text-align: center; word-wrap: break-word;'>1-2</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP20 (AVSS)</td><td style='text-align: center; word-wrap: break-word;'>1-2 (default)</td><td style='text-align: center; word-wrap: break-word;'>2-3</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>U8</td><td style='text-align: center; word-wrap: break-word;'>Don&#x27;t Care</td><td style='text-align: center; word-wrap: break-word;'>TPS72325</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>U9</td><td style='text-align: center; word-wrap: break-word;'>Don&#x27;t Care</td><td style='text-align: center; word-wrap: break-word;'>TPS73225</td></tr></table>

<div style="text-align: center;"><div style="text-align: center;">Table 4. Digital Supply Configurations</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>DVDD</td><td style='text-align: center; word-wrap: break-word;'>+3.0V</td><td style='text-align: center; word-wrap: break-word;'>+1.8V</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP24</td><td style='text-align: center; word-wrap: break-word;'>2-3 (default)</td><td style='text-align: center; word-wrap: break-word;'>1-2</td></tr></table>

### 4.2 Clock

The ADS1299 has an on-chip oscillator circuit that generates a 2.048-MHz clock (nominal). This clock can vary by  $ \pm5\% $ over temperature. For applications that require higher accuracy, the ADS1299 can also accept an external clock signal. The ADS1299EEG-FE provides an option to test both internal and external clock configurations. It also provides an option to generate the external clock from either the onboard oscillator or from an external clock source.

The onboard oscillator is powered by the DVDD supply of the ADS1299. Care must be taken to ensure that the external oscillator can operate either with +1.8V or +3.0V, depending on the DVDD supply configuration. Table 5 shows the jumper settings for the three options for the ADS1299 clocks.

<div style="text-align: center;"><div style="text-align: center;">Table 5. Clock Jumper Options</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>ADS1299 Clock</td><td style='text-align: center; word-wrap: break-word;'>Internal Clock from the ADS1299</td><td style='text-align: center; word-wrap: break-word;'>Clock from Oscillator on the EVM</td><td style='text-align: center; word-wrap: break-word;'>External Clock Source</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP18</td><td style='text-align: center; word-wrap: break-word;'>Not Installed</td><td style='text-align: center; word-wrap: break-word;'>2-3 (default)</td><td style='text-align: center; word-wrap: break-word;'>1-2</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP19</td><td style='text-align: center; word-wrap: break-word;'>Don&#x27;t Care</td><td style='text-align: center; word-wrap: break-word;'>1-2</td><td style='text-align: center; word-wrap: break-word;'>Don&#x27;t Care</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>J3- pin 17</td><td style='text-align: center; word-wrap: break-word;'>Don&#x27;t Care</td><td style='text-align: center; word-wrap: break-word;'>Don&#x27;t Care</td><td style='text-align: center; word-wrap: break-word;'>External Clock Source</td></tr></table>

A 2.048-MHz oscillator available for +3V and +1.8V DVDD is the FXO-HC735-2.048 MHz and SiT8002AC-34-18E-2.048, respectively. The EVM is shipped with the external oscillator enabled.

### 4.3 Reference

The ADS1299 has an on-chip internal reference circuit that provides reference voltages to the device. Alternatively, the internal reference can be powered down and VREFP can be applied externally. This configuration is achieved with the external reference generator (U3) and driver buffer. The EVM has the footprints for the necessary circuitry, but the components are not installed at the factory.

The external reference voltage can be set to 4.096V. Measure TP3 to make sure the external reference is correct. The setting for the external reference is described in Table 6.

<div style="text-align: center;"><div style="text-align: center;">Table 6. External Reference Jumper Options</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td rowspan="2">ADS1299 Reference</td><td style='text-align: center; word-wrap: break-word;'>Internal Reference</td><td style='text-align: center; word-wrap: break-word;'>External Reference</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>VREF = 4.5V</td><td style='text-align: center; word-wrap: break-word;'>VREFP = 4.096V</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>JP3</td><td style='text-align: center; word-wrap: break-word;'>Not Installed</td><td style='text-align: center; word-wrap: break-word;'>Installed</td></tr></table>

The software uses the VREF value entered in the Global Registers control tab (refer to Section 5.2) to calculate the input-referred voltage value for all the tests. The default value is 4.5V. If any other value is used, the user must update this field in the Global Registers control tab.

### 4.4 Accessing ADS1299 Analog Signals

Some ADS1299 output signals are provided as test points for probing purposes through J5. Table 7 lists the various test signals with the corresponding test points.

<div style="text-align: center;"><div style="text-align: center;">Table 7. Test Signals</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Signal</td><td colspan="2">J5 Pin Number</td><td style='text-align: center; word-wrap: break-word;'>Signal</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>RESERVE</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>RESERVE</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>RESERVE</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>RESERVE</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>PWDN</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>GPIO4</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>DAISY_IN</td><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>GPIO3</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>AGND</td><td style='text-align: center; word-wrap: break-word;'>9</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'>RESERVE</td></tr></table>

### 4.5 Accessing ADS1299 Digital Signals

The ADS1299 digital signals (including SPI interface signals, some GPIO signals, and some of the control signals) are available at connector J3. These signals are used to interface to the MMB0 board DSP. The pin out for this connector is given in Table 8.

<div style="text-align: center;"><div style="text-align: center;">Table 8. Serial Interface Pin Out</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Signal</td><td colspan="2">J3 Pin Number</td><td style='text-align: center; word-wrap: break-word;'>Signal</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>START/CS</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>CLKSEL</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>CLK</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>GND</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>NC</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>GPIO1</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>CS</td><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>RESETB</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>NC</td><td style='text-align: center; word-wrap: break-word;'>9</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'>GND</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>DIN</td><td style='text-align: center; word-wrap: break-word;'>11</td><td style='text-align: center; word-wrap: break-word;'>12</td><td style='text-align: center; word-wrap: break-word;'>GPIO2</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>DOUT</td><td style='text-align: center; word-wrap: break-word;'>13</td><td style='text-align: center; word-wrap: break-word;'>14</td><td style='text-align: center; word-wrap: break-word;'>NC/START</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>DRDYB</td><td style='text-align: center; word-wrap: break-word;'>15</td><td style='text-align: center; word-wrap: break-word;'>16</td><td style='text-align: center; word-wrap: break-word;'>SCL</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>EXT_CLK</td><td style='text-align: center; word-wrap: break-word;'>17</td><td style='text-align: center; word-wrap: break-word;'>18</td><td style='text-align: center; word-wrap: break-word;'>GND</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>NC</td><td style='text-align: center; word-wrap: break-word;'>19</td><td style='text-align: center; word-wrap: break-word;'>20</td><td style='text-align: center; word-wrap: break-word;'>SDA</td></tr></table>

### 4.6 Analog Inputs

The ADS1299EEG-FE is designed so that it can be used as a eight channel data acquisition board. Arbitrary input signals can be fed to the ADS1299 by feeding the signal directly at connector J6. Figure 14 shows the input configurations that are available in the EVM.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//c7788b69-4f08-4c73-8fc4-0952c7501de3/markdown_1/imgs/img_in_image_box_359_271_861_468.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A44Z%2F-1%2F%2F6c4317a1e101543f0f937bce7bb785078a262d866c5fde2268c9a7bb43b00a76" alt="Image" width="41%" /></div>


<div style="text-align: center;"><div style="text-align: center;">(a)</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//c7788b69-4f08-4c73-8fc4-0952c7501de3/markdown_1/imgs/img_in_image_box_360_534_863_738.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A45Z%2F-1%2F%2Ff869e605274caba802b29d7c0b42afc5c63535a28290f2b494cb09819e2ba4de" alt="Image" width="41%" /></div>


<div style="text-align: center;"><div style="text-align: center;">(b)</div> </div>


<div style="text-align: center;"><div style="text-align: center;">A single channel without mux is shown for simplicity.</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 14. Input Configurations Supported by the EEG-FE a) Differential Inputs b) Single-Ended Inputs</div> </div>


#### 4.6.1 Differential Inputs

To digitize eight differential inputs.

1. Set all jumpers to factory defaults as described in Section 2.5.

2. Remove jumpers from pin 5-36 of J6.

3. Provide the differential inputs on the even pins 6-36 of J6.

While used with differential inputs, care needs to be taken to ensure that the analog inputs are within the input common mode range of the PGA. If the input differential signal is centered around 0V, the ADS1299 needs to be operated with a bipolar supply. Refer to Section 4.1 for details on setting the EVM to operate with a bipolar supply.

#### 4.6.2 Single-Ended Inputs

For single-ended inputs, the measurement can be done with respect to the voltage applied to the SRB1 pin of the ADS1299. To digitize eight single-ended inputs,

1. Set all jumpers to factory defaults as described in

2. Remove jumpers from pin 5-36 of J6.

3. Short pin 5 and 6 of JP25. Set the SRB1 bit in the MISC1 register to route the SRB1 pin to the negative input of the channels (refer to Section 8.3 for details). This will route BIAS_ELEC (mid supply) to the negative inputs of the channels through the SRB1 pin.

4. Provide the single-ended inputs to pins 36, 32, 28, 24, 20, 16, 12, 8 of J6 for channels 1-8 respectively.

Apart from providing the option to feed inputs directly at the jumper (for general purpose data acquisition), the ADS1299 EVM provides multiple configurations specific to the EEG application. These configurations are explained in detail in Section 7.

## 5 Using the Software: ADS1299 Control Registers and GUI

Before starting to use the EVM software, there is one important feature that users should be aware of. The software GUI contains a Save tab that allows all data from any combination of channels to be saved in a given directory location with notes to describe the saved data. Figure 15 shows the Save tab options.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//c7788b69-4f08-4c73-8fc4-0952c7501de3/markdown_2/imgs/img_in_image_box_106_270_1115_1044.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A46Z%2F-1%2F%2F6f78f96e3571c6de4a48a21268d69df9d9f183723bf353022080db3d7cf67d88" alt="Image" width="82%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 15. File Save Option Under 'Save' Tab</div> </div>


### 5.1 Overview and Features

This section provides a quick overview of the various features and functions of the ADS1299EEG-FE software package.

There are four primary tabs across the left side of the GUI:

• About tab: Provides information about the EVM and software version revisions.

ADC Register tab: Includes all of the control registers for the ADS1299, in a series of related sub-tabs:

– Channel Registers tab

- LOFF and BIAS tab

GPIO and Other Registers tab

– Register Map tab

- Analysis tab: Provides different ways to analyze captured data in the time or frequency domain, with a series of related sub-tabs:

- Scope tab

- FFT tab

- Histogram tab

• Save tab: Provides options for saving data

### 5.2 Global Channel Registers

The first section under the Channel Registers→Global Channel Registers tab allows the user to manipulate the entire ADS1299 configuration and lead-off registers. The Global Channel Registers box includes Configuration Register 1 (controls daisy-chain/MRB mode, clock connection, and data rate); Configuration Register 2 (controls internal test source amplitude and frequency); Configuration Register 3 (controls the reference buffer power-up/-down processes, the reference voltage, the bias drive enable/disable, and the bias reference); and the Lead-Off Control Register (controls the comparator threshold and the magnitude and frequency of the lead-off signal). shows the GUI panel to manipulate these registers and the respective settings for each.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//650e2890-5a31-4157-b325-19f91d651d34/markdown_0/imgs/img_in_image_box_115_531_1105_866.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A48Z%2F-1%2F%2Fe9b16e1ed50d3f78076211043ecfd5558ce517da298fc1ff2feb29766f002fd5" alt="Image" width="80%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 16. Channel Registers GUI for Global Registers</div> </div>


### 5.3 Channel Control Registers

The second section under the Channel Registers tab is the Channel Control Registers box. This panel allows the user to uniquely configure the front-end MUX for each channel. Additionally, at the top of the Channel Control Registers box is the option to globally set all channels to the same setting. The channel-specific MUX is illustrated in Figure 17. The panel snapshot for the channel control registers is shown in Figure 18. Figure 19 shows the register bit to control the switches which connect all channels negative input to SRB1 pin. This bit is located in "GPIO and other registers" tab.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//650e2890-5a31-4157-b325-19f91d651d34/markdown_1/imgs/img_in_image_box_107_167_1117_792.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A50Z%2F-1%2F%2F2f0a714e40709e6dc3d4fc83b6fe26894b934799cb1f0889bfb30eceb59cbf1a" alt="Image" width="82%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 17. Input Multiplexer for a Single Channel (MAIN = [000 or 110 or 111])</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//650e2890-5a31-4157-b325-19f91d651d34/markdown_1/imgs/img_in_image_box_108_866_1111_1275.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A50Z%2F-1%2F%2Fe94b2741f444bb73f3beafdac7ef2c23c39d81aa8a16e09ebb92ed6d7c130711" alt="Image" width="81%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 18. Channel Control Registers GUI Panel</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//650e2890-5a31-4157-b325-19f91d651d34/markdown_1/imgs/img_in_image_box_110_1357_1113_1446.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A50Z%2F-1%2F%2Fd082a45c65626695397d7f8778ed0660fd5ad56b8ffe244d06440529ec81409c" alt="Image" width="81%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 19. Register Bit for SRB1 Routing</div> </div>


#### 5.3.1 Internal Test Signals Input

Conjugation Register 2 controls the signal amplitude and frequency of an internally-generated square wave test signals. The primary purpose of this test signal is to verify the functionality of the front-end MUX, the PGA, and the ADC. The test signals may be viewed on the Analysis→Scope tab, as Figure 20 shows. Detailed instructions for using the Analysis→Scope tab is provided in Section 6.1.1.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//650e2890-5a31-4157-b325-19f91d651d34/markdown_2/imgs/img_in_image_box_105_291_1117_933.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A51Z%2F-1%2F%2Ff488c31030c6d10942eee9ad73bd683e41849f7f2e3223719d11841fe203ce00" alt="Image" width="82%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 20. Internal Test Signals</div> </div>


#### 5.3.2 Temperature Sensor and the Scope Tab

The internal temperature sensor on the ADS1299 is shown in . When the internal MUX is routed to the temperature sensor input, the output voltage of the ADC may be converted to a temperature value, using Equation 1.

 $$  Temperature(^{\circ}C)=\left[\frac{Temperature Reading(\mu V)-145,300\mu V}{490\mu V/^{\circ}C}\right]+25^{\circ}C $$ 

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ca41bc4e-2402-4860-ad7c-bf9d3f2c5fb4/markdown_0/imgs/img_in_image_box_510_164_714_419.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A44Z%2F-1%2F%2F2ddaa58249e4ca91cf989fec86f8aa56102093bfda260ee19123051652be7766" alt="Image" width="16%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 21. Simplified Diode Arrangement</div> </div>


The output voltage corresponding to a given temperature can be read selecting the Temperature Sensor option on the Channel Control Registers GUI (see Figure 17) and verified using the Analysis→Scope tab as shown in Figure 22. The number 0.146V (on the y-axis) can be calculated as a temperature using Equation 1:

 $$ Temperature=(0.146-0.145300)/0.00049+25=26.4^{\circ}C $$ 

It should be noted that the temperature sensor input cannot be used with a gain setting of 24 as it will saturate the PGA output.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ca41bc4e-2402-4860-ad7c-bf9d3f2c5fb4/markdown_0/imgs/img_in_image_box_153_693_1116_1319.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A44Z%2F-1%2F%2F83c7053f7b34efaddc2114b09d165bd9302cf7ad58522fdb04330d4c9666e02d" alt="Image" width="78%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 22. Eight Channel Read of Internal Temperature Data</div> </div>


#### 5.3.3 Normal Electrode Input

The Normal electrode input on the MUX routes the inputs (VINP and VINN) differentially to the internal PGA, as Figure 17 illustrates. An exception is if the SRB1 bit is set high. If channel is in Normal electrode mode and SRB1 bit is set high the signal on SRB1 pin is routed to negative inputs of all channels instead of VINN inputs.

#### 5.3.4 MV_{DD} Input and the Scope Tab

The MV_{DD} input option allows the measurement of the supply voltage V_{S} = (AV_{DD} + AV_{SS})/2 for channels 1, 2, 5, 6, 7, and 8; however, the supply voltage for channel 3 and 4 will be DV_{DD}/4. As an example, in bipolar supply mode, AV_{DD} = 3.0V and AV_{SS} = -2.5V. Therefore, with the PGA gain = 1, the output voltage measured by the ADC will be approximately 0.25V.

#### 5.3.5 Bias Measurement

This measurement takes the voltage at the BIASIN pin and measures it on the PGA with respect to (AVDD + AVSS)/2 or BIASREF. This option can be used to give a calibration/test signal to ADS1299 device without connecting the calibration/test signal to the electrodes. The positive signal can be applied to BIASIN pin and the negative input can be applied to the BIASREF pin. More details on this can be found in Section 7.3.

#### 5.3.6 Bias Positive Electrode Drive and Bias Negative Electrode

This option can be used to have a selectable bias electrode. This option routes the signal on BIASIN pin to any of positive or negative pins of the channel inputs.

### 5.4 GPIO and Other Registers

The GPIO and Other Registers tab, located under the Analysis tab, includes controls for GPIO1 through GPIO4, SRB1 control, pulse mode control and lead off comparators power down. The GPIO registers control four general-purpose I/O pins. Figure 23 illustrates the GPIO Control Register GUI panel.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ca41bc4e-2402-4860-ad7c-bf9d3f2c5fb4/markdown_1/imgs/img_in_image_box_333_855_888_1147.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A45Z%2F-1%2F%2Fdd734bb9833e77a209acb6490d1bb5a3c7fce19b7547bbf77c64f9cf4b8f8d15" alt="Image" width="45%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 23. GPIO Control Register GUI Panel</div> </div>


### 5.5 Lead-Off and BIAS Registers

The Lead-Off Detection and Current Control Registers and the Bias Derivation Control Registers are located under the ADC Register→LOFF and BIAS tab.

#### 5.5.1 Lead-Off Sense (LOFF_SENSP and LOFF_SENSN) Registers

These registers enable lead-off detection for both the positive and negative channels. Figure 24 describes the 4-bit DAC settings to configure the lead-off threshold. Note that the LOFF_FLIPx bits change the direction of the lead-off current if this option is selected. Figure 24 illustrates the connections from the positive and negative inputs to the lead-off comparators. Figure 25 shows the respective GUI panel on the EVM software.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ca41bc4e-2402-4860-ad7c-bf9d3f2c5fb4/markdown_2/imgs/img_in_image_box_428_314_799_660.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A46Z%2F-1%2F%2F62e175b7c2e9e69042f10f983059a3ed562e6934b600861e3c84047178341ed7" alt="Image" width="30%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 24. LOFF_STATP and LOFF_STATN Comparators</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ca41bc4e-2402-4860-ad7c-bf9d3f2c5fb4/markdown_2/imgs/img_in_image_box_110_735_1109_1123.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A46Z%2F-1%2F%2Fddee1f54caad2dfb5b921346a8fee83355f5a44f870bdb679cb1f93d89cb1f08" alt="Image" width="81%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 25. LOFF_SENSP and LOFF_SENSNS Registers GUI Panel</div> </div>


#### 5.5.2 Lead-Off Status Registers (LOFF_STATP and LOFF STATN)

These registers store the output of the lead-off comparator that corresponds with each input. When a lead is disconnected, the corresponding register bit activates low. The GUI for this feature is enabled by clicking in the upper right-hand corner of the EVM software on the Show/Poll Lead-Off Status button. Pressing this button causes a pop-up box that shows the status of the lead-off registers. The GUI shows when a lead is disconnected by turning its bit from green to red. Figure 26 illustrates the Lead-Off Status Registers GUI controls.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ca4ac7e6-404c-46b6-9958-85070c23295d/markdown_0/imgs/img_in_image_box_109_169_1111_944.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A43Z%2F-1%2F%2Fba7552995104efdef9eccc3341ef1f8c341e614b158bd053b8fa38edd785b0c2" alt="Image" width="81%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 26. Lead-Off Status Indicator</div> </div>


#### 5.5.3 Bias Drive Derivation Control Registers

The Bias Drive Derivation Control Registers enable the user to set any combination of positive and/or negative electrodes to derive the BIAS voltage that is fed to the internal bias drive amplifier. Figure 27 shows the corresponding GUI controls. The details about bias drive can be found in Section 5.5.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ca4ac7e6-404c-46b6-9958-85070c23295d/markdown_1/imgs/img_in_image_box_109_170_1114_481.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A44Z%2F-1%2F%2F397bb3ae2823b2e458800a0059c536e5795c86bea455cce45103a01fee7df17b" alt="Image" width="82%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 27. BIAS_SENSP and BIAS_SENS N GUI Panel</div> </div>


### 5.6 Register Map

The Register Map→ Device Registers tab is a helpful debug feature that allows the user to view the state of all the internal registers. This tab is illustrated in Figure 28.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ca4ac7e6-404c-46b6-9958-85070c23295d/markdown_1/imgs/img_in_image_box_231_665_990_1422.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A44Z%2F-1%2F%2F5f9254421cd47e7a5fdc7510073f042d141189bb8b09728027d5658e48979c4c" alt="Image" width="62%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 28. Device Register Settings</div> </div>


## 6 ADS1299EEG-FE Analysis Tools

Under the Analysis tab in the ADS1299EEG-FE GUI software, there are four different analysis tools shown that enable a detailed examination of the signals selected by the front-end MUX:

• Scope

• Analysis

• Histogram

FFT

These tools are detailed in the following subsections.

### 6.1 Scope Tab

#### 6.1.1 Using the Analysis→Scope Tool

The Scope tool (available under the Analysis tab) is a very useful means of examining the exact amplitude of the measured input signals from each channel. Additionally, users can determine the noise contribution from each channel at a given resolution, and review the sampling rate, the PGA gain, and the input signal amplitude. Figure 29 illustrates the Scope tool features.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ca4ac7e6-404c-46b6-9958-85070c23295d/markdown_2/imgs/img_in_image_box_106_603_1118_1263.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A45Z%2F-1%2F%2F4a2eead41e19f1ba15e74eb3a3b377c32cc87f424715bad4274eb9439905b27d" alt="Image" width="82%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 29. Scope Tool Features</div> </div>


#### 6.1.2 Waveform Examination Tool

The waveform examination tool allows the user to zoom in either on all channels simultaneously or on a single channel. Figure 30 shows an example of the waveform examination tool with the magnifying glass zoomed in on 90 samples.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//4adb618e-0cf3-4e0c-a5e1-fbfa5148e11e/markdown_0/imgs/img_in_image_box_139_170_1117_813.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A44Z%2F-1%2F%2F55f4e53cdc031581fd12fbd7a1be0ca49b0d5d32cf00b7a25940d5948a6eee35" alt="Image" width="79%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 30. Zoom Option on the Waveform Examination Tool</div> </div>


### 6.2 Histogram Tool

The Histogram tool is located under the Analysis→Histogram tab.

#### 6.2.1 Using the Analysis→Histogram Tool

The Analysis→Histogram tool is used primarily to view the bin separation of the different amplitudes of the EEG waveform harmonics. Figure 31 illustrates the histogram output for input short on all channels. The same Signal Zoom analysis may be used on the histogram plots for a more detailed examination of the amplitude bins. The Analysis table gives the mean of the input signal and also the rms and peak-to-peak value of the signal on each channel.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//4adb618e-0cf3-4e0c-a5e1-fbfa5148e11e/markdown_1/imgs/img_in_image_box_106_176_1115_825.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A45Z%2F-1%2F%2F6924dc8d0364ce7f60b49d1749ee7de71a8144d007a4325f92a53336d68e1f56" alt="Image" width="82%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 31. Histogram Bins for Input Short Noise</div> </div>


### 6.3 FFT Tool

The FFT tool is located under the Analysis→FFT tab.

#### 6.3.1 Using the Analysis→FFT Tool

The Analysis→FFT tool allows the user to examine the channel-specific spectrum as well as typical figures of merit such as SNR, THD, ENOB, and CMRR. Each feature is numbered below and described in detail in the following subsections. Figure 32 illustrates an Analysis→FFT plot for input short configuration. The explanation of different tabs is explained below.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//4adb618e-0cf3-4e0c-a5e1-fbfa5148e11e/markdown_2/imgs/img_in_image_box_108_170_1114_826.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A46Z%2F-1%2F%2F61b48dff10143e89b4f5106c3b042a2c115ab210da67b99e019d50f33fd23a50" alt="Image" width="82%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 32. Analysis : FFT Graph of Input Short Test</div> </div>


#### Coherent Frequency Calculator: 1

Coherent sampling in an FFT is defined as  $ F_{AIN}/F_{SAMPLE} = N_{WINDOW}/N_{TOTAL} $, where:

 $ F_{AIN} $ is the input frequency

FSAMPLE is the sampling frequency of the ADS1299

• N_{WINDOW} is the number of odd integer cycles during a given sampling period

-  $ N_{TOTAL} $ is the number of data points (in powers of 2) that is used to create the FFT. If the conditions for coherent sampling can be met, the FFT results for a periodic signal will be optimized. The  $ I_{deal} A_{IN} $ Frequency is a value that is calculated based on the sampling rate, such that the coherent sampling criteria can be met.

#### AC Analysis Parameters: 2

This section of the tool allows the user to dictate the number of harmonics, dc leakage bins, harmonic leakage bins, and fundamental leakage bins that are used in the creation of various histograms. Pressing the Windowing button, illustrated in Figure 33, allows the user to evaluate the FFT graph under a variety of different windows. Note that pressing the Reference button toggles between dBFS (decibels, full-scale) and dBc (decibels to carrier).

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//47cc6db2-550f-48d3-abaa-dbd1503332c5/markdown_0/imgs/img_in_image_box_315_167_909_491.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A49Z%2F-1%2F%2F4afe76764a3bea9c1e7d35097bac332645c47143f62daf954dc891784c137cbc" alt="Image" width="48%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 33. Analysis : FFT : AC Analysis Parameters : Windowing Options</div> </div>


#### FFT Analysis: 3

Pressing the FFT Analysis button pulls up the window shown in Figure 34. This window can be useful because the different tabulated figures of merit can show more detailed information about the channel-to-channel noise.



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td colspan="9">FFT Analysis</td></tr><tr><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>Channel 1</td><td style='text-align: center; word-wrap: break-word;'>Channel 2</td><td style='text-align: center; word-wrap: break-word;'>Channel 3</td><td style='text-align: center; word-wrap: break-word;'>Channel 4</td><td style='text-align: center; word-wrap: break-word;'>Channel 5</td><td style='text-align: center; word-wrap: break-word;'>Channel 6</td><td style='text-align: center; word-wrap: break-word;'>Channel 7</td><td style='text-align: center; word-wrap: break-word;'>Channel 8</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>SNR (dBFS)</td><td style='text-align: center; word-wrap: break-word;'>71.37</td><td style='text-align: center; word-wrap: break-word;'>76.21</td><td style='text-align: center; word-wrap: break-word;'>75.04</td><td style='text-align: center; word-wrap: break-word;'>73.30</td><td style='text-align: center; word-wrap: break-word;'>67.94</td><td style='text-align: center; word-wrap: break-word;'>79.41</td><td style='text-align: center; word-wrap: break-word;'>86.35</td><td style='text-align: center; word-wrap: break-word;'>88.37</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>SNRD(dB)</td><td style='text-align: center; word-wrap: break-word;'>71.37</td><td style='text-align: center; word-wrap: break-word;'>76.21</td><td style='text-align: center; word-wrap: break-word;'>75.04</td><td style='text-align: center; word-wrap: break-word;'>73.29</td><td style='text-align: center; word-wrap: break-word;'>67.94</td><td style='text-align: center; word-wrap: break-word;'>79.41</td><td style='text-align: center; word-wrap: break-word;'>86.35</td><td style='text-align: center; word-wrap: break-word;'>88.37</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>THD (dBc)</td><td style='text-align: center; word-wrap: break-word;'>110.10</td><td style='text-align: center; word-wrap: break-word;'>115.00</td><td style='text-align: center; word-wrap: break-word;'>113.71</td><td style='text-align: center; word-wrap: break-word;'>112.00</td><td style='text-align: center; word-wrap: break-word;'>106.66</td><td style='text-align: center; word-wrap: break-word;'>118.02</td><td style='text-align: center; word-wrap: break-word;'>124.63</td><td style='text-align: center; word-wrap: break-word;'>127.32</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>SFDR (dBc)</td><td style='text-align: center; word-wrap: break-word;'>110.10</td><td style='text-align: center; word-wrap: break-word;'>115.00</td><td style='text-align: center; word-wrap: break-word;'>113.71</td><td style='text-align: center; word-wrap: break-word;'>112.00</td><td style='text-align: center; word-wrap: break-word;'>106.66</td><td style='text-align: center; word-wrap: break-word;'>118.02</td><td style='text-align: center; word-wrap: break-word;'>124.63</td><td style='text-align: center; word-wrap: break-word;'>127.32</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ENOB</td><td style='text-align: center; word-wrap: break-word;'>11.56</td><td style='text-align: center; word-wrap: break-word;'>12.37</td><td style='text-align: center; word-wrap: break-word;'>12.17</td><td style='text-align: center; word-wrap: break-word;'>11.88</td><td style='text-align: center; word-wrap: break-word;'>10.99</td><td style='text-align: center; word-wrap: break-word;'>12.90</td><td style='text-align: center; word-wrap: break-word;'>14.05</td><td style='text-align: center; word-wrap: break-word;'>14.39</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>enob</td><td style='text-align: center; word-wrap: break-word;'>11.56</td><td style='text-align: center; word-wrap: break-word;'>12.37</td><td style='text-align: center; word-wrap: break-word;'>12.17</td><td style='text-align: center; word-wrap: break-word;'>11.88</td><td style='text-align: center; word-wrap: break-word;'>10.99</td><td style='text-align: center; word-wrap: break-word;'>12.90</td><td style='text-align: center; word-wrap: break-word;'>14.05</td><td style='text-align: center; word-wrap: break-word;'>14.39</td></tr><tr><td style='text-align: center; word-wrap: break-word;'># of Harmonics (SNR)</td><td style='text-align: center; word-wrap: break-word;'>0.00</td><td style='text-align: center; word-wrap: break-word;'>0.00</td><td style='text-align: center; word-wrap: break-word;'>0.00</td><td style='text-align: center; word-wrap: break-word;'>0.00</td><td style='text-align: center; word-wrap: break-word;'>0.00</td><td style='text-align: center; word-wrap: break-word;'>0.00</td><td style='text-align: center; word-wrap: break-word;'>0.00</td><td style='text-align: center; word-wrap: break-word;'>0.00</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Worst Spur (dB)</td><td style='text-align: center; word-wrap: break-word;'>27.88</td><td style='text-align: center; word-wrap: break-word;'>33.90</td><td style='text-align: center; word-wrap: break-word;'>34.62</td><td style='text-align: center; word-wrap: break-word;'>38.23</td><td style='text-align: center; word-wrap: break-word;'>21.55</td><td style='text-align: center; word-wrap: break-word;'>25.41</td><td style='text-align: center; word-wrap: break-word;'>28.95</td><td style='text-align: center; word-wrap: break-word;'>50.38</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2nd HD (dBc)</td><td style='text-align: center; word-wrap: break-word;'>110.10</td><td style='text-align: center; word-wrap: break-word;'>115.00</td><td style='text-align: center; word-wrap: break-word;'>113.71</td><td style='text-align: center; word-wrap: break-word;'>112.00</td><td style='text-align: center; word-wrap: break-word;'>106.66</td><td style='text-align: center; word-wrap: break-word;'>118.02</td><td style='text-align: center; word-wrap: break-word;'>124.63</td><td style='text-align: center; word-wrap: break-word;'>127.32</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3rd HD (dBc)</td><td style='text-align: center; word-wrap: break-word;'>Inf</td><td style='text-align: center; word-wrap: break-word;'>Inf</td><td style='text-align: center; word-wrap: break-word;'>Inf</td><td style='text-align: center; word-wrap: break-word;'>Inf</td><td style='text-align: center; word-wrap: break-word;'>Inf</td><td style='text-align: center; word-wrap: break-word;'>Inf</td><td style='text-align: center; word-wrap: break-word;'>Inf</td><td style='text-align: center; word-wrap: break-word;'>Inf</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>4th HD (dBc)</td><td style='text-align: center; word-wrap: break-word;'>Inf</td><td style='text-align: center; word-wrap: break-word;'>Inf</td><td style='text-align: center; word-wrap: break-word;'>Inf</td><td style='text-align: center; word-wrap: break-word;'>Inf</td><td style='text-align: center; word-wrap: break-word;'>Inf</td><td style='text-align: center; word-wrap: break-word;'>Inf</td><td style='text-align: center; word-wrap: break-word;'>Inf</td><td style='text-align: center; word-wrap: break-word;'>Inf</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>5th HD (dBc)</td><td style='text-align: center; word-wrap: break-word;'>Inf</td><td style='text-align: center; word-wrap: break-word;'>Inf</td><td style='text-align: center; word-wrap: break-word;'>Inf</td><td style='text-align: center; word-wrap: break-word;'>Inf</td><td style='text-align: center; word-wrap: break-word;'>Inf</td><td style='text-align: center; word-wrap: break-word;'>Inf</td><td style='text-align: center; word-wrap: break-word;'>Inf</td><td style='text-align: center; word-wrap: break-word;'>Inf</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Fundamental (dB)</td><td style='text-align: center; word-wrap: break-word;'>-60.90</td><td style='text-align: center; word-wrap: break-word;'>-65.74</td><td style='text-align: center; word-wrap: break-word;'>-64.57</td><td style='text-align: center; word-wrap: break-word;'>-62.83</td><td style='text-align: center; word-wrap: break-word;'>-57.48</td><td style='text-align: center; word-wrap: break-word;'>-68.90</td><td style='text-align: center; word-wrap: break-word;'>-75.76</td><td style='text-align: center; word-wrap: break-word;'>-77.83</td></tr><tr><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>PGA Setting</td><td style='text-align: center; word-wrap: break-word;'>12</td><td style='text-align: center; word-wrap: break-word;'>12</td><td style='text-align: center; word-wrap: break-word;'>12</td><td style='text-align: center; word-wrap: break-word;'>12</td><td style='text-align: center; word-wrap: break-word;'>12</td><td style='text-align: center; word-wrap: break-word;'>12</td><td style='text-align: center; word-wrap: break-word;'>12</td><td style='text-align: center; word-wrap: break-word;'>12</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>CMRR</td><td style='text-align: center; word-wrap: break-word;'>140.69</td><td style='text-align: center; word-wrap: break-word;'>145.54</td><td style='text-align: center; word-wrap: break-word;'>144.52</td><td style='text-align: center; word-wrap: break-word;'>142.78</td><td style='text-align: center; word-wrap: break-word;'>137.46</td><td style='text-align: center; word-wrap: break-word;'>148.30</td><td style='text-align: center; word-wrap: break-word;'>154.63</td><td style='text-align: center; word-wrap: break-word;'>158.67</td></tr><tr><td colspan="9">Close</td></tr></table>

<div style="text-align: center;"><div style="text-align: center;">Figure 34. Analysis : FFT : FFT Analysis : Input Short Condition</div> </div>


#### User-Defined Dynamic Range: 4

This section enables the user to examine the SNR of a specific channel within a given frequency band defined by Low Frequency and High Frequency. The SNR displayed in this window will also show under the Dynamic Range heading as Figure 35 illustrates.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//47cc6db2-550f-48d3-abaa-dbd1503332c5/markdown_1/imgs/img_in_image_box_226_170_995_352.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A50Z%2F-1%2F%2F4e20a53816b2db7b66a932d1d8deb376a528fb2f7977705ecad74fe6dcb82e12" alt="Image" width="62%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 35. Changing the User-Defined Dynamic Range for Channel 1</div> </div>


### Input Amplitude: 5

This field is a user input that is important for accurately calculating the CMRR of each channel.

## 7 EEG Specific Features

This section describes some of the EEG specific features supported by the EVM, including the reference/patient bias signals, lead off detection and calibration.

### 7.1 Reference Signal and Patient Bias Signal

A typical EEG system has multiple electrodes (32 up to 256, hereby called as the "normal electrodes") connected to the scalp that are used to acquire EEG signals. In addition to these electrode signals, an EEG system also uses two additional signals, a reference signal and a patient bias signal. The reference signal is used as the reference for the single-ended EEG measurements. The patient bias signal is used for biasing the patient to set the common mode of the EEG signals (typically mid supply).

#### Dedicated reference and patient bias electrodes

Many EEG systems have two dedicated electrodes, one used as the reference signal for the EEG measurement (hereby called as the “reference electrode”) and the other used for the patient bias signal (hereby called as the “bias electrode”). The EVM has two signals (BIAS_ELEC, REF_ELEC) available at the connector JP25 that correspond to these two electrodes. The BIAS_DRV signal is similar to the BIAS_ELEC, but appears as a separate signal. The BIAS_DRV can be used as the BIAS_ELEC signal by installing JP1 (1-2). It can also be used as the input to the BIAS_SHD buffer by installing JP17 and the additional shield drive circuitry.

#### Programmable reference and patient bias electrodes

Certain EEG systems provide the flexibility to be able to route the reference and/or the patient bias signals through any of the normal electrodes.

The internal multiplexer of the ADS1299 provides ample flexibility for

(a) Choosing the voltage applied to these electrodes (Fixed or closed loop),

(b) Being able to route the reference and patient bias signals to either the dedicated electrode or any other normal electrode.

#### 7.1.1 Using the Dedicated Reference and Patient Bias Electrodes

This is the simplest option for electrode connection and is illustrated in Figure 36. One dedicated electrode is chosen as a bias electrode and a potential is applied to it to bias the patient at about mid-supply voltage. Similarly a fixed electrode is chosen as the reference electrode and all the other electrodes are measured with respect to this electrode. Below we discuss different options available on the EVM board to connect the bias electrode BIAS_ELEC/BIAS_DRV and reference electrode REF_ELEC.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//47cc6db2-550f-48d3-abaa-dbd1503332c5/markdown_2/imgs/img_in_image_box_108_167_1108_892.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A51Z%2F-1%2F%2Fdff479814f4ea1c0b476ae20bf39a981b44f44971763503091b99017f7f70faf" alt="Image" width="81%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 36. Dedicated Reference and Bias Electrode</div> </div>


Reference: The reference electrode (REF_ELEC) input is used to drive the negative inputs of the channel through SRB1 pin on ADS1299 device. The reference electrode is connected to the negative inputs of all the channels. This leads to increased leakage current on the reference electrode since current of all the channels gets added. The EVM provides an option to buffer the reference electrode to reduce the leakage. The disadvantage of the buffered approach is the additional noise of the buffer amplifier. The table below shows the jumper settings for the two options.

<div style="text-align: center;"><div style="text-align: center;">Table 9. Dedicated Reference Drive Options through REF_ELEC</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>JP7</td><td style='text-align: center; word-wrap: break-word;'>JP8</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Un Buffered</td><td style='text-align: center; word-wrap: break-word;'>Don&#x27;t care</td><td style='text-align: center; word-wrap: break-word;'>1-2</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Buffered</td><td style='text-align: center; word-wrap: break-word;'>1-2</td><td style='text-align: center; word-wrap: break-word;'>2-3</td></tr></table>

Bias: There is an option to provide the bias to a fixed electrode either through BIAS_ELEC or through BIAS_DRV. BIAS_ELEC option needs an external amplifier U11 to buffer the mid supply. For the BIAS_DRV option the buffer is built inside the ADS1299 chip. The BIAS_DRV option also helps in improving common mode rejection by implementing a feedback loop. The details on selecting the inputs for bias drive are discussed in Section 5.5.3 and Section 7.1.3.

#### 7.1.2 Programmable Reference and Bias Electrodes

The multiplexer in ADS1299 allows any electrode to be chosen as the bias electrode or reference electrode. This is illustrated in Figure 37.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//e2cb5609-1bf2-451d-9aef-79fae130c84b/markdown_0/imgs/img_in_image_box_209_248_1015_825.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A46Z%2F-1%2F%2Fc30cf07a07415fc75752a1e2ceb29add8c69928a457aeb175eebb5a831da324e" alt="Image" width="65%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 37. Programmable Reference and Bias Electrode</div> </div>


The reference electrode selection is done using SRB2 pin. The SRB2 bit in CHxSET register is set high for the electrode chosen as reference. This reference is routed out on SRB2 pin and can be routed to SRB1 pin as a reference for all other channels. On the EVM, a jumper between pin 2 and pin 3 of JP7 and JP8 is needed for this configuration. In Figure 37, the channel 1 electrode is selected as a reference electrode and is routed out to SRB2 pin.

The bias selection is done using BIASIN pin. The voltage in this pin can be routed to positive input of any channel by writing MUX = 110 on the CHxSET register. On the EVM a jumper between pin 2 and pin 3 of JP6 is required, to route the mid supply to BIASIN. In the illustration in Figure 37 channel 7 is used as a bias electrode.

#### 7.1.3 Biasing the Patient with a Feedback Loop

There are two options on the EVM board to bias the patient. First option is to use onboard BIAS_ELEC signal to drive the patient as explained in the earlier section. Second option, which is described below, is to drive the body with BIAS_DRV signal generated by ADS1299 chip. The advantage of using BIAS_DRV signal is that it takes advantage of feedback loop to get better common mode rejection. The bandwidth of the BIAS loop is determined by R8 (390kΩ) and C20 (10nF). Users can change these values to set the bandwidth based on the specific application. The stability of the loop is determined by the user's specific system. Therefore, optimization may be needed on the feedback component values to ensure stability if additional filtering components and long cables are added before the ADS1299EEG-FE.

The ADS1299 offers full flexibility by letting the user select any combination of the electrodes to generate the bias voltage. Refer to the ADS1299 data sheet ( $ \underline{\text{SBAS499}} $) for more details.

The reference voltage for the on-chip right leg drive can be driven externally. The on-chip voltage is set to mid-supply. If the application requires the common mode to be set to any other voltage, this configuration can be accomplished by setting the appropriate bit in the Configuration 3 Register. The external BIASREF voltage is set by resistor R1 and adjustable resistor R2.

The following procedure needs to be applied to activate the Bias drive circuitry:

Step 1. Set the inputs to Normal Electrode, refer Figure 38

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//e2cb5609-1bf2-451d-9aef-79fae130c84b/markdown_1/imgs/img_in_image_box_121_317_1105_1009.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A47Z%2F-1%2F%2Fd974dcf295f2fd7fdeb3d670ef909cda2658e2bae6178c10507b95cf6202c4cf" alt="Image" width="80%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 38. Settings for Normal Electrode</div> </div>


Step 2. Turn on the bias drive buffer and set the internal bias drive reference; refer to Figure 39.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//e2cb5609-1bf2-451d-9aef-79fae130c84b/markdown_1/imgs/img_in_image_box_105_1108_1111_1185.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A47Z%2F-1%2F%2Fdeda8303a90ccba22496c118d20aea0e16dcac92f60a1a069d5476f455205095" alt="Image" width="82%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 39. Configuring BIASREF and Bias Drive Buffer</div> </div>


Step 3. Select the electrodes to be chosen for the bias drive loop. In this case, the channel 1 and 2 input signals are used (as Figure 40 shows).

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//e2cb5609-1bf2-451d-9aef-79fae130c84b/markdown_2/imgs/img_in_image_box_115_172_1114_489.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A48Z%2F-1%2F%2F8d1019011b447e1d30c2a108d81d55ea97bbc08cf8587ca6479a786b629af28a" alt="Image" width="81%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 40. Setting up the Bias Drive Loop</div> </div>


Once these steps are completed, measure and verify that the voltage on either side of R8 is close to mid-supply. This measurement confirms whether the Bias drive loop is functional. Apart from the BIAS_DRV signal, the ADS1299EEG-FE also offers an option to drive the cable shield. The EEG cable shield signal can be connected to BIAS_SHD. The jumper (1-2) on JP17 must be shorted to enable the shield drive. The footprints for the components needed for the shield drive circuitry are available on the board. But the components are not installed at the factory.

### 7.2 Lead-Off Detection

The ADS1299 provides multiple schemes to implement the lead-off detection function. These schemes include current source at dc, at 7.8 Hz, 31.2 Hz or at  $ f_{DR/4} $. There is also a wide range on the amplitude of currents available. Refer to the ADS1299 product data sheet (SBAS499) for additional details.

While attempting to use the lead-off detection, care must be taken to analyze the input signal. If the input signal is dc-coupled, the dc lead-off scheme can be used. If the input signal is ac-coupled, the ac lead-off scheme must be used. When using the dc lead-off scheme, be sure to bias the patient to set the input common-mode before activating lead-off detection.

#### 7.2.1 DC Lead-Off

At board power-up, the firmware sets the appropriate registers so that dc lead-off is selected. In the event of a reset signal, the register values default to the device default settings. In such a scenario, follow this procedure to reactivate the lead-off circuitry.

Step 1. Make sure the input is dc-coupled and that the bias drive circuit is operational, as explained in Section 7.1.3

Step 2. Choose the lead-off scheme by setting the respective bits in the LOFF register (in the LOFF control tab). Select the DC Lead-Off Detect, 6.25 nA, Current Source scheme, and set the comparator threshold to 95%. Select the appropriate inputs for lead-off detection by clicking the bits of the LOFF_SENSP and LOFF_SENSN Registers. The LOFF tab should appear as shown in Figure 41.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//25dacc77-d98c-4c2f-9e81-b3c77de15f34/markdown_0/imgs/img_in_image_box_108_167_1111_559.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A49Z%2F-1%2F%2F39d4ba15528ac7212189c15a14e682ccbe4e7b75115cdc67e31d9114b3d4d01f" alt="Image" width="81%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 41. Setting the LOFF Register Bits</div> </div>


Step 3. Turn on the lead-off comparator by setting the bit in the Configuration 4 Register in the Global Registers control tab, as Figure 42 shows.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//25dacc77-d98c-4c2f-9e81-b3c77de15f34/markdown_0/imgs/img_in_image_box_105_680_1112_764.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A49Z%2F-1%2F%2F27337ac946137057c9271719401bf92083516881e9061bcbf81aedf699729ed6" alt="Image" width="82%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 42. Configuring the Lead Off Comparator</div> </div>


Step 4. The software has an option where the LOFF_STAIP and LOFF_STAIM Registers are continuously polled (set the Read Status Registers switch as shown in shown in Figure 43). This option allows the user to see the lead-off detection scheme work in real time. Figure 44 shows a case for which only positive electrodes are connected.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//25dacc77-d98c-4c2f-9e81-b3c77de15f34/markdown_0/imgs/img_in_image_box_468_926_756_1362.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A49Z%2F-1%2F%2F45e9747b6cd74dc615118b5e74c3c301f246a6f0c0a10324165d50c0ac67f7c2" alt="Image" width="23%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 43. Lead off Status Registers</div> </div>


#### 7.2.2 AC Lead-Off Detection

AC lead off detection can be used in three ways

1. To measure electrode impedance with inband excitation for one time use at electrode placement.

2. To simultaneously measure electrode impedance with EEG, by using out of band excitation.

3. To detect if a lead is off for an AC coupled input.

These options are explained below.

#### In band Electrode impedance measurement

ADS1299 provides two frequency options (7.8 Hz and 31.25 Hz) to measure the electrode impedance within the bandwidth of interest for EEG. There are four amplitude of current source ( $ I_{leadoff} $) options available 6 nA, 24 nA, 6 μA, and 24 μA. The electrode impedance measurement at these frequencies cannot be done simultaneously with EEG measurements. The voltage developed at the -inputs depends on the impedance on each electrode and the current used for lead-off detection. If we denote the source impedance on INP pin as  $ Z_{inp} $ and the source impedance on INM pin as  $ Z_{inm} $ the peak to peak voltage developed on channel input is  $ 2 \times (I_{leadoff} \times Z_{inp} + I_{leadoff} \times Z_{inm}) $.

As an example Figure 44 shows the snapshot of the scope with 5K impedance on each source with 6  $ \mu $A of lead-off current at 31.25 Hz. We expect a theoretical peak to peak voltage of 120mV. The observed peak-to-peak voltage is 128mV which is within the tolerance specification of current source. The results can also be analyzed in frequency domain using the FFT analysis tab as shown in Figure 45. The magnitude of the fundamental component will be directly proportional to the electrode impedance being measured.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//25dacc77-d98c-4c2f-9e81-b3c77de15f34/markdown_1/imgs/img_in_image_box_106_687_1116_1326.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A50Z%2F-1%2F%2Fe1cf3f2e49ef8c545cbc53d60aff2ff6f11df27770af42e0b01bc18289c0bb6c" alt="Image" width="82%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 44. Scope tab for Impedance Measurement at 31.25 Hz</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//25dacc77-d98c-4c2f-9e81-b3c77de15f34/markdown_2/imgs/img_in_image_box_106_171_1111_811.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A32%3A51Z%2F-1%2F%2Ff9313f1b67b9544e8d8ed6e7b66b7509dcbd9cf2d120a66f248dd950f3146bb0" alt="Image" width="82%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 45. FFT Analysis for Impedance Measurement at 31.25 Hz</div> </div>


#### Out of band Lead off detection

ADS1299 also provides option to do electrode impedance measurement at frequencies outside the EEG bandwidth of interest. The frequency for this AC current source is set at  $ f_{DR}/4 $. For example, to do an AC lead-off detection at 1 kHz, the data rate for the device must be set at 4Ksps. These measurements can be done concurrently with the EEG measurement. Figure 46 shows the fft result of AC lead off detection at fDR/4 with data rate of 4Ksps. The impedance component is present at 1 KHz and must be bandpass filtered. The EEG information is at low frequencies and the data must be low pass filtered to extract the information. It is recommended to use only nA range current sources for concurrent measurement of EEG and impedance. For  $ \mu $A range the noise from the current source will be too large and it may swamp the EEG signal.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//432a2b11-ca15-43b3-8869-5f91f7aa3ba1/markdown_0/imgs/img_in_image_box_107_171_1115_803.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A16Z%2F-1%2F%2F4ca0e29e82a045992f29507dfb7459475a38f0faf28b57780e218c5b8434cf83" alt="Image" width="82%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 46. Scope Tab for Impedance Measurement at fDR/4 (DR = 4ksps)</div> </div>


### 7.3 External Calibration/Test Signals

ADS1299 generates a square wave test signal that can be used to check the functionality of the signal chain (Refer to the datasheet for details). It also gives the user an option to provide external test signals for calibration. For evaluation purposes with the EVM, the test signals can be provided directly to the jumpers of the corresponding signals. SRB1 (pin2 of JP8), SRB2 (pin3 of JP7), BIASIN (Pin3 of JP6), BIASREF (does not appear at a jumper, needs to be soldered to one side of R5).

#### 7.3.1 Channel Inputs Disconnected

It may sometimes be required to provide a calibration or test signal to ADS1299 channel without the signal being routed to the channel input pins (or electrodes). This can be accomplished by applying the positive test signal to BIASIN pin and the negative test signal to BIASREF pin. The channel multiplexer must be set as 010, BIASREF_INT bit in Config 3 register must be set to 0 to choose external BIASREF and BIAS_MEAS bit in Config 3 must be set to 1. These multiplexer settings are illustrated in Figure 47.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//432a2b11-ca15-43b3-8869-5f91f7aa3ba1/markdown_1/imgs/img_in_image_box_119_164_1106_860.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A26Z%2F-1%2F%2F425e458bdd2fa73e127bd55aba3dbaef1c09a0ae2a9329c3569793156e32df3f" alt="Image" width="80%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 47. Multiplexer Setting for Calibration with Electrode Disconnected</div> </div>


#### 7.3.2 Channel Inputs Connected

It may sometimes be required to provide a calibration or test signal to ADS1299 device with the positive input connected to the pin or electrode. This can be accomplished by connecting the positive test signal to SRB2 pin and the negative test signal to SRB1 pin. The channel input multiplexer must be set for Normal Electrode (000), SRB2 switch must be closed and SRB1 switch must be closed. This multiplexer setting is illustrated in Figure 48.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//432a2b11-ca15-43b3-8869-5f91f7aa3ba1/markdown_2/imgs/img_in_image_box_123_161_1107_865.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A35Z%2F-1%2F%2Fd23c82e86e888a1d1cc78fe064c802a7cf6e49beb106f03b97bf30e0f877afc0" alt="Image" width="80%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 48. Multiplexer Setting with Positive Electrode Connected to Test Signal</div> </div>


If it is desired to have both the input pins connected during calibration or test, the following connections must be made. The positive test signal must be tied to SRB2 pin and the negative test signal must tie to BIASIN pin. The channel multiplexer must be set for 111 and the SRB2 switch must be closed. This multiplexer setting is illustrated in Figure 49.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//4d297c33-ce15-478f-add5-26188dd61b53/markdown_0/imgs/img_in_image_box_120_164_1106_857.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A16Z%2F-1%2F%2Fb03272219bf68531435a5c71bc90bb396eeb7f30b36cc7cd2db3b375881f0ec9" alt="Image" width="80%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 49. Multiplexer Setting with Both Electrodes Connected to Test Signal</div> </div>


## 8 Test Options on the EVM

### 8.1 On-Chip (ADS1299) Input Short

The channel input can be shorted internally by setting the input multiplexer of the individual channel to 001. The channel control registers must be set as shown in Figure 50. This test gives the noise in the channel. It also gives the offset in the channel. The result can be seen in the analysis tab. Figure 51 shows a snapshot of the scope for internal input short with gain setting of 24. The channel offset in this example is 23 µV and noise is less than 1 µVpp. 5000pts at 500sps is taken, thereby giving data for 10 seconds.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//4d297c33-ce15-478f-add5-26188dd61b53/markdown_1/imgs/img_in_image_box_114_170_1115_621.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A26Z%2F-1%2F%2F39c54b2e54a439f0db798bbe9baa37f0098f582145b63263f5c0a59e1783b7e2" alt="Image" width="81%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 50. Channel Settings for Input Short Test</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//4d297c33-ce15-478f-add5-26188dd61b53/markdown_1/imgs/img_in_image_box_225_705_994_1208.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A27Z%2F-1%2F%2Fe9899f47de1e15df3776df593d274a9971b48d966e2b583f41c7a7737694b962" alt="Image" width="62%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 51. Scope Tab for Input Short Test</div> </div>


### 8.2 External Input Short with 5K Resistor

There is an option on board to tie the positive and negative input of the channel to a common voltage (VCM) on BIAS_ELEC through 5K resistors. The following jumper settings are needed for this test. On JP6 short pin 1 and pin 2. On JP25 short (1-2) and (2-3). The connector J6 must have jumpers across from left to right to connect the inputs to the ADS1299 channels. The noise from U11 which is used to generate the BIAS_ELEC appears as common mode noise for this test and is rejected. Same is true for noise from resistor R10 in BIAS_ELEC path. The only noise source present are two 5K resistors in the input path and the channel noise. This test is useful to measure the effect of input bias current on noise.

The PGA in ADS1299 has CMOS input and thus has negligible current noise. The input bias current is as a result of chopping the PGA to remove flicker noise. This bias current doesn't manifest itself as noise and appears like a DC offset in presence of 5K input impedance. The Channel control registers must be programmed as shown in Figure 52. The results in the analysis tab are shown in Figure 53. The average peak-to-peak noise for this test is 1.27μV. The increase in noise is due to the noise from 5K resistors. The two 5K resistors contribute about 0.67μVpp in 65-Hz bandwidth.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//4d297c33-ce15-478f-add5-26188dd61b53/markdown_2/imgs/img_in_image_box_110_303_1112_756.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A37Z%2F-1%2F%2F588853556b3840161814405f81e47f91373727afbfd2729ee77cf72628bcdf52" alt="Image" width="81%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 52. Channel Settings for External Input Short Test</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//1cd01a41-841d-4305-9206-c9b97edd93cb/markdown_0/imgs/img_in_chart_box_204_167_1011_706.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A17Z%2F-1%2F%2Fd2872b41eef6deecc6a75955e1ac4dcf3befabd5c711a7007d17c9aa3d8f7e75" alt="Image" width="65%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 53. Scope Showing Noise for Input Short with 5k Resistors</div> </div>


### 8.3 Noise with Common Reference on Negative Inputs

There is an option in ADS1299 to connect all the channels negative inputs to a common reference. This can be accomplished by giving a signal on SRB1 pin and setting the bit SRB1 bit in MISC1 register. There is an option on board to test out the channel noise performance with this setting. On JP25 a jumper on (3-4) and (5-6) is needed. On JP8 a jumper (1-2) is required. These settings routes the common mode voltage VCM on BIAS_ELEC to all the positive inputs. It also connects BIAS_ELEC to REF_ELEC via R11 (5K). REF_ELEC is connected to SRB1 pin on ADS1299. The noise in this test includes noise of two 5K resistors and the channel noise. The SRB1 control switch must be set as shown in Figure 54. The snapshot of the scope in the analysis tab is shown in Figure 55. The average peak-to-peak noise for this test is 1.28μV.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//1cd01a41-841d-4305-9206-c9b97edd93cb/markdown_1/imgs/img_in_image_box_218_173_954_827.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A27Z%2F-1%2F%2F4032e0f8f3f7c373d4be4ed7d63e78866712d26210214eff100322cc0a558024" alt="Image" width="60%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 54. MISC1 Register Setting for SRB1</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//1cd01a41-841d-4305-9206-c9b97edd93cb/markdown_1/imgs/img_in_image_box_264_919_961_1373.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A28Z%2F-1%2F%2Ff13885d679682a3a6d0b1ea022caf7269b63184c907aca15a68b9d067262745b" alt="Image" width="56%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 55. Noise with Negative Input Connected to SRB1 Pin</div> </div>


### 8.4 Noise with Buffered Common Reference Input

Connecting all the negative inputs to one reference electrode can lead to excessive leakage current on the electrode. The typical leakage current on ADS1299 channel is 200 pA. So for a 16 channel system total leakage may be as large as 3.2 nA. This number will become progressively worse as channel count is increased. If the leakage number is not acceptable there is an option to buffer the common reference input before connected it to all the negative inputs of the channel. On JP25 jumpers (3-4) and (5-6) are required. On JP8 a jumper (2-3) is required and on JP7 a jumper (1-2) is needed. The GUI settings are same as in Figure 54. Figure 56 shows a snapshot of the noise with SRB1 driven by a buffered reference. The drawback of using the buffer in the SRB1 path is increased noise. The noise contributors in these settings are two 5-kΩ resistors, op amp U4 and ADS1299 channel. As can be seen from the Figure 56 the noise with this approach is larger than noise in previous three approaches. At present OPA376 is installed on board for U4. A lower noise op amp can be used if needed.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//1cd01a41-841d-4305-9206-c9b97edd93cb/markdown_2/imgs/img_in_image_box_188_448_1039_1003.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A38Z%2F-1%2F%2F0d8d0c6369ed85ee7ef31f2f49feb3e814116c282da0bd65957151729ac63d08" alt="Image" width="69%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 56. Noise with OPA376 in SRB1 Path</div> </div>


### 8.5 Internally Generated Test Signal and Other Multiplexer Inputs

ADS1299 internally generates a test signal that can be used for signal integrity check. Also the multiplexer provides options to measure supply voltage, temperature, etc. Details of these inputs can be found in Section 5.3.

### 8.6 Arbitrary Input Signal

Any input signal can be fed to the device on connector J6 as described in Section 4.6. Figure 57 shows the results obtained when a single-ended sinusoidal signal is applied to AIN1 by following the steps described in Section 4.6.2.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//d0ce6c7e-e85c-4a7a-98be-3cb4cb5596aa/markdown_0/imgs/img_in_image_box_115_400_1107_1067.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A17Z%2F-1%2F%2F3aeffeb0fa9b9217e42eaa987e62bbb2ca4e9becc61173369ea0a28be8e34ead" alt="Image" width="81%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 57. Scope Tab with Sinusoidal Inputs on AIN1</div> </div>


## 9 Bill of Materials, Layouts and Schematics

I his section contains the complete bill of materials, printed circuit board (PCB) layouts, and schematic diagrams for the ADS1299EEG-FE.

NOTE: Board layouts are not to scale. These are intended to show how the board is laid out; do not use for manufacturing ADS1299EEG-FE PCBs.

### 9.1 ADS1299EEG-FE Front-End Board Schematics

Figure 58 through Figure 62 shown the schematic diagrams of the ADS1299EEG-FE.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//d0ce6c7e-e85c-4a7a-98be-3cb4cb5596aa/markdown_1/imgs/img_in_image_box_105_426_1120_1024.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A27Z%2F-1%2F%2F70f33a2a38be1dff19d03de9e79dd2d1bc8d90f19b8263bbfbbdeff5f0ff76ab" alt="Image" width="82%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 58. ADS1299EEG-FC Schematic</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//d0ce6c7e-e85c-4a7a-98be-3cb4cb5596aa/markdown_2/imgs/img_in_image_box_223_170_1003_1275.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A37Z%2F-1%2F%2F83fb91b067fe894f751d93b8815a4161ead6f3eb37bfa449b4c1510634d8af79" alt="Image" width="63%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 59. ADS1299EEG-FC Jumper Schematic</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//0859c0d1-9853-4fd3-9faa-30224b6a87dc/markdown_0/imgs/img_in_image_box_156_169_1070_1169.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A17Z%2F-1%2F%2Ff9bfa8d0d8ac1eaa092d9898265512bf2b962f3e0dfbe852430911de54578dc6" alt="Image" width="74%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 60. ECG Power Supplies</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//0859c0d1-9853-4fd3-9faa-30224b6a87dc/markdown_1/imgs/img_in_image_box_104_164_1119_476.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A27Z%2F-1%2F%2Fcca9f4663e787a8f6c7900e8f031cb616035f4e411b17338823e4fade292bf04" alt="Image" width="82%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 61. External Reference Drivers (Not Installed)</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//0859c0d1-9853-4fd3-9faa-30224b6a87dc/markdown_1/imgs/img_in_image_box_108_546_1119_837.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A28Z%2F-1%2F%2F6fbeca52e7a186aa19e1e9650696fbe7b6b65ed762497bbc1db503b671b6c1cd" alt="Image" width="82%" /></div>


<div style="text-align: center;"><div style="text-align: center;">NOTE: Populate J2, J3, and J4 female connectors from the bott</div> </div>


<div style="text-align: center;"><div style="text-align: center;">Figure 62. ECG MDK Board Interface Adapter</div> </div>


### 9.2 Printed Circuit Board Layout

Figure 63 through Figure 68 show the ADS1299EEG-FE PCB layout.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//0859c0d1-9853-4fd3-9faa-30224b6a87dc/markdown_2/imgs/img_in_image_box_378_225_848_738.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A38Z%2F-1%2F%2F44d04778ba36198d8fef7b6f3cec0fab3b1eca0c687865e760937271bd482b77" alt="Image" width="38%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 63. ADS1299EEG-FE Top Assembly</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//0859c0d1-9853-4fd3-9faa-30224b6a87dc/markdown_2/imgs/img_in_image_box_384_830_837_1327.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A40Z%2F-1%2F%2Fac77123c5efba567f2a7327914ee7a7a5ebdab79b7afd894d7e8a1c11aa45a90" alt="Image" width="37%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 64. ADS1299EEG-FE Top Layer</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//867cc733-95f7-496d-a4ab-9036ec2470f1/markdown_0/imgs/img_in_image_box_342_179_873_753.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A17Z%2F-1%2F%2Feea73bfca5f7361cc0a376fca2b4645f5a73c96a3a2bee5282570bd4bb633985" alt="Image" width="43%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 65. ADS1299EEG-FE Internal Layer (1)</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//867cc733-95f7-496d-a4ab-9036ec2470f1/markdown_0/imgs/img_in_image_box_359_848_868_1401.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A18Z%2F-1%2F%2Fa5e9a627421ea2e6a8237e77430b7900d943ba9760ceb5b4d2cbcde78d67ec0c" alt="Image" width="41%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 66. ADS1299EEG-FE Internal Layer (2)</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//867cc733-95f7-496d-a4ab-9036ec2470f1/markdown_1/imgs/img_in_image_box_355_182_867_742.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A28Z%2F-1%2F%2F6f350c12ebc0d4a26aceb8ba735bcb6c6bd973de8f3120377a0de90c422d2bf2" alt="Image" width="41%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 67. ADS1299EEG-FE Bottom Layer</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//867cc733-95f7-496d-a4ab-9036ec2470f1/markdown_1/imgs/img_in_image_box_345_847_866_1368.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A30Z%2F-1%2F%2F1446fd3b4184acded5a100ba6377c842155cecb9f68318bfe423e3ef1bbe1084" alt="Image" width="42%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 68. ADS1299EEG-FE Bottom Assembly</div> </div>


### 9.3 Bill of Materials

Table 10 lists the bill of materials for the ADS1299ECG-FE.

<div style="text-align: center;"><div style="text-align: center;">Table 10. Bill of Materials</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Qty</td><td style='text-align: center; word-wrap: break-word;'>Ref Des</td><td style='text-align: center; word-wrap: break-word;'>Description</td><td style='text-align: center; word-wrap: break-word;'>MFR</td><td style='text-align: center; word-wrap: break-word;'>Part Number</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>NA</td><td style='text-align: center; word-wrap: break-word;'>Printed Wiring Board</td><td style='text-align: center; word-wrap: break-word;'>TI</td><td style='text-align: center; word-wrap: break-word;'>6541979</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>19</td><td style='text-align: center; word-wrap: break-word;'>C1, C2, C3, C4, C5, C6, C11, C17, C23, C24, C47, C48, C49, C58, C62, C76, C77, C97, C99</td><td style='text-align: center; word-wrap: break-word;'>CAP CER 1UF 25V, 10% X5R 0603</td><td style='text-align: center; word-wrap: break-word;'>Murata</td><td style='text-align: center; word-wrap: break-word;'>GRM188R61E105KA12D</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>C7, C8, C15, C19, C21, C22, C34, C38, C40, C41, C42, C43, C98</td><td style='text-align: center; word-wrap: break-word;'>Not Installed</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>C9, C68, C71</td><td style='text-align: center; word-wrap: break-word;'>CAP CER 100UF 10V, 20% X5R 1210</td><td style='text-align: center; word-wrap: break-word;'>Taiyo Yuden</td><td style='text-align: center; word-wrap: break-word;'>LMK325BJ107MM-T</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>9</td><td style='text-align: center; word-wrap: break-word;'>C10, C45, C46, C50, C51, C60, C61, C65, C66</td><td style='text-align: center; word-wrap: break-word;'>CAP CER 10UF 10V, 10% X5R 0805</td><td style='text-align: center; word-wrap: break-word;'>Murata</td><td style='text-align: center; word-wrap: break-word;'>GRM219R61A106KE44D</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'>C12, C13, C14, C16, C18, C57, C69, C70, C94, C95</td><td style='text-align: center; word-wrap: break-word;'>CAP CER 0.1UF 50V, 10% X7R 0603</td><td style='text-align: center; word-wrap: break-word;'>Murata</td><td style='text-align: center; word-wrap: break-word;'>GRM188R71H104KA93D</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>C20, C67</td><td style='text-align: center; word-wrap: break-word;'>CAP CER 10000PF 50V, 10% X7R 0603</td><td style='text-align: center; word-wrap: break-word;'>Murata</td><td style='text-align: center; word-wrap: break-word;'>GRM188R71H103KA01D</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>C33, C35</td><td style='text-align: center; word-wrap: break-word;'>Not Installed</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>C39</td><td style='text-align: center; word-wrap: break-word;'>Not Installed</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>C59, C63, C64</td><td style='text-align: center; word-wrap: break-word;'>CAP CER 2.2UF 6.3V, 10% X5R 0603</td><td style='text-align: center; word-wrap: break-word;'>Murata</td><td style='text-align: center; word-wrap: break-word;'>GRM185R60J225KE26D</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>17</td><td style='text-align: center; word-wrap: break-word;'>C72, C73, C75, C80, C81, C82, C83, C84, C85, C86, C87, C88, C89, C90, C91, C92, C93</td><td style='text-align: center; word-wrap: break-word;'>CAP CER 4700PF 50V, 10% X7R 0603</td><td style='text-align: center; word-wrap: break-word;'>Murata</td><td style='text-align: center; word-wrap: break-word;'>GRM188R71H472KA01D</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>AIN1</td><td style='text-align: center; word-wrap: break-word;'>CONN SMA JACK STRAIGHT PCB</td><td style='text-align: center; word-wrap: break-word;'>Amphenol</td><td style='text-align: center; word-wrap: break-word;'>132134</td></tr><tr><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>Emerson</td><td style='text-align: center; word-wrap: break-word;'>142-0701-201</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>J3 (Top)</td><td style='text-align: center; word-wrap: break-word;'>10 Pin, Dual Row, SM Header (20 Pos.)</td><td style='text-align: center; word-wrap: break-word;'>Samtec</td><td style='text-align: center; word-wrap: break-word;'>TSM-110-01-T-DV-P</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>J2, J3 (Bottom)</td><td style='text-align: center; word-wrap: break-word;'>10 Pin, Dual Row, SM Header (20 Pos.)</td><td style='text-align: center; word-wrap: break-word;'>Samtec</td><td style='text-align: center; word-wrap: break-word;'>SSW-110-22-F-D-VS-K</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>J4 (Bottom)</td><td style='text-align: center; word-wrap: break-word;'>5 Pin, Dual Row, SM Header (10 Pos.)</td><td style='text-align: center; word-wrap: break-word;'>Samtec</td><td style='text-align: center; word-wrap: break-word;'>SSW-105-22-F-D-VS-K</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>J5</td><td style='text-align: center; word-wrap: break-word;'>Not Installed</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>J6</td><td style='text-align: center; word-wrap: break-word;'>18 Pin, Dual Row, Header (36 Pos.)</td><td style='text-align: center; word-wrap: break-word;'>Samtec</td><td style='text-align: center; word-wrap: break-word;'>SSW-118-21-F-D</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>11</td><td style='text-align: center; word-wrap: break-word;'>JP1, JP2, JP6, JP7, JP8, JP18, JP20, JP21, JP22, JP23, JP24</td><td style='text-align: center; word-wrap: break-word;'>3 Position Jumper 0.1&quot; spacing</td><td style='text-align: center; word-wrap: break-word;'>Samtec</td><td style='text-align: center; word-wrap: break-word;'>TSW-103-07-T-S</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>JP3</td><td style='text-align: center; word-wrap: break-word;'>Not Installed</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>JP4, JP5, JP17, JP19</td><td style='text-align: center; word-wrap: break-word;'>2 Pin 0.1inch, Header</td><td style='text-align: center; word-wrap: break-word;'>Samtec</td><td style='text-align: center; word-wrap: break-word;'>TSW-102-07-T-S</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>JP25</td><td style='text-align: center; word-wrap: break-word;'>3 Pin, Dual Row, Header (6 Pos.)</td><td style='text-align: center; word-wrap: break-word;'>Samtec</td><td style='text-align: center; word-wrap: break-word;'>TSW-103-07-T-D</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>L1, L2, L4, L5</td><td style='text-align: center; word-wrap: break-word;'>INDUCTOR MULTILAYER 3.3UH 0805</td><td style='text-align: center; word-wrap: break-word;'>TDK</td><td style='text-align: center; word-wrap: break-word;'>MLZ2012A3R3W</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>OSC1</td><td style='text-align: center; word-wrap: break-word;'>OSC 2.0480 MHZ 3.3 V, HCMOS SMT</td><td style='text-align: center; word-wrap: break-word;'>Fox</td><td style='text-align: center; word-wrap: break-word;'>FXO-HC735-2.048MHZ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>R1, R4, R5, R47, R48, R49, R50, R51, R52, R53, R56, R57, R68, R69, R70</td><td style='text-align: center; word-wrap: break-word;'>Not Installed</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>R2</td><td style='text-align: center; word-wrap: break-word;'>Not Installed</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>R3, R25, R71, R72, R73, R74</td><td style='text-align: center; word-wrap: break-word;'>RES 0.0 OHM 1/10W 5% 0603 SMD</td><td style='text-align: center; word-wrap: break-word;'>Yageo</td><td style='text-align: center; word-wrap: break-word;'>RC0603JR-070RL</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>R6, R7, R67, R75</td><td style='text-align: center; word-wrap: break-word;'>RES 10.0K OHM 1/10W 1% 0603 SMD</td><td style='text-align: center; word-wrap: break-word;'>Yageo</td><td style='text-align: center; word-wrap: break-word;'>RC0603FR-0710KL</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>R8</td><td style='text-align: center; word-wrap: break-word;'>RES 392K OHM 1/10W 1% 0603 SMD</td><td style='text-align: center; word-wrap: break-word;'>Yageo</td><td style='text-align: center; word-wrap: break-word;'>RC0603FR-07392KL</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>19</td><td style='text-align: center; word-wrap: break-word;'>R10, R11, R12, R80, R81, R82, R83, R84, R85, R86, R87, R88, R89, R90, R91, R92, R93, R94, R95</td><td style='text-align: center; word-wrap: break-word;'>RES 4.99K OHM 1/10W 1% 0603 SMD</td><td style='text-align: center; word-wrap: break-word;'>Yageo</td><td style='text-align: center; word-wrap: break-word;'>RC0603FR-074K99L</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>R13, R14, R15</td><td style='text-align: center; word-wrap: break-word;'>RES 0.0 OHM 1/16W 0402 SMD</td><td style='text-align: center; word-wrap: break-word;'>Yageo</td><td style='text-align: center; word-wrap: break-word;'>RC0402JR-070RL</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>R16, R17, R18</td><td style='text-align: center; word-wrap: break-word;'>Not Installed</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>R23, R24</td><td style='text-align: center; word-wrap: break-word;'>RES 2.0M OHM 1/10W 5% 0603 SMD</td><td style='text-align: center; word-wrap: break-word;'>Yageo</td><td style='text-align: center; word-wrap: break-word;'>RC0603JR-072ML</td></tr></table>

<div style="text-align: center;"><div style="text-align: center;">Table 10. Bill of Materials (continued)</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Qty</td><td style='text-align: center; word-wrap: break-word;'>Ref Des</td><td style='text-align: center; word-wrap: break-word;'>Description</td><td style='text-align: center; word-wrap: break-word;'>MFR</td><td style='text-align: center; word-wrap: break-word;'>Part Number</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>TP1, TP2, TP8, TP11, TP12</td><td style='text-align: center; word-wrap: break-word;'>TEST POINT PC MINI .040&#x27;D BLACK</td><td style='text-align: center; word-wrap: break-word;'>Keystone</td><td style='text-align: center; word-wrap: break-word;'>5001</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>TP3, TP4, TP5, TP6, TP7, TP9, TP10, TP13</td><td style='text-align: center; word-wrap: break-word;'>TEST POINT PC MINI .040&#x27;D RED</td><td style='text-align: center; word-wrap: break-word;'>Keystone</td><td style='text-align: center; word-wrap: break-word;'>5000</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>U1</td><td style='text-align: center; word-wrap: break-word;'>ADS1299, Low-Noise, 8-Channel, 24-bit analog Front-End for Biopotential Measurements</td><td style='text-align: center; word-wrap: break-word;'>TI</td><td style='text-align: center; word-wrap: break-word;'>ADS1299CPAG</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>U2</td><td style='text-align: center; word-wrap: break-word;'>Not Installed</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>U3, U5</td><td style='text-align: center; word-wrap: break-word;'>Not Installed</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>U4, U11</td><td style='text-align: center; word-wrap: break-word;'>IC OP AMP GP 5.5MHZ SGL 8SOIC</td><td style='text-align: center; word-wrap: break-word;'>TI</td><td style='text-align: center; word-wrap: break-word;'>OPA376AID</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>U4A, U11A</td><td style='text-align: center; word-wrap: break-word;'>Not Installed</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>U6</td><td style='text-align: center; word-wrap: break-word;'>IC UNREG CHRG PUMP V INV SOT23-5</td><td style='text-align: center; word-wrap: break-word;'>TI</td><td style='text-align: center; word-wrap: break-word;'>TPS60403DBVT</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>U8</td><td style='text-align: center; word-wrap: break-word;'>IC LDO REG NEG 200MA 2.5 V, SOT23</td><td style='text-align: center; word-wrap: break-word;'>TI</td><td style='text-align: center; word-wrap: break-word;'>TPS72325DBVT</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>U9</td><td style='text-align: center; word-wrap: break-word;'>IC LDO REG 250MA 2.5 V, SOT23-5</td><td style='text-align: center; word-wrap: break-word;'>TI</td><td style='text-align: center; word-wrap: break-word;'>TPS73225DBVT</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>U10</td><td style='text-align: center; word-wrap: break-word;'>IC EEPROM 256KBIT 400KHZ 8TSSOP</td><td style='text-align: center; word-wrap: break-word;'>Microchip</td><td style='text-align: center; word-wrap: break-word;'>24AA256-I/ST</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>30</td><td style='text-align: center; word-wrap: break-word;'>NA</td><td style='text-align: center; word-wrap: break-word;'>0.100 Shunt - Black Shunts</td><td style='text-align: center; word-wrap: break-word;'>3M</td><td style='text-align: center; word-wrap: break-word;'>969102-0000-DA</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>NA</td><td style='text-align: center; word-wrap: break-word;'>MMB0 Motherboard</td><td style='text-align: center; word-wrap: break-word;'>TI</td><td style='text-align: center; word-wrap: break-word;'>6462011</td></tr></table>

### 9.4 ADS1299EEG-FE Power-Supply Recommendations

If you chose to power the MMB0 board through the wall adapter jack, it must comply with the following requirements:

Output voltage: 5.5 VDC to 15 VDC.

Maximum output current:  $ \geq 500 $ mA.

• Output connector: barrel plug (positive center), 2.5-mm I.D. x 5.5-mm O.D. (9-mm insertion depth).

• Complies with applicable regional safety standards.

Figure 69 shows a +6V power-supply cable (not provided in the EVM kit) connected to a battery pack with four 1.5V batteries connected in series. Connecting to a wall-powered source makes the ADS1299EEG-FE more susceptible to 50 Hz/60 Hz noise pickup; therefore, for best performance, it is recommended to power the ADS1299EEG-FE with a battery source. This configuration minimizes the amount of noise pickup seen at the digitized output of the ADS1299.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//aff6de60-d6da-4eb5-90f1-78d65e5a87d1/markdown_1/imgs/img_in_image_box_317_506_892_974.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T12%3A33%3A25Z%2F-1%2F%2F7ae8feb77c6a5e46c4fd94d30ae20bc3a6ed40d2a78d3f5f0fb1c51891953b31" alt="Image" width="46%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 69. Recommended Power Supply for ADS1299EEG-FE</div> </div>


## Revision History

Changes from A Revision (October 2014) to B Revision Page    
• Deleted bullet in Section 2.4 ... "Universal AC to DC wall adapter" ..... 6    
• Added new paragraph to Section 9.4... "If you chose to power the MMB0 board through the wall adapter jack" ..... 59    
• Deleted "provided in the EVM kit" from Section 9.4 ..... 59

NOTE: Page numbers for previous revisions may differ from page numbers in the current version.

# STANDARD TERMS AND CONDITIONS FOR EVALUATION MODULES

1. Delivery: TI delivers TI evaluation boards, kits, or modules, including any accompanying demonstration software, components, or documentation (collectively, an "EVM" or "EVMs") to the User ("User") in accordance with the terms and conditions set forth herein. Acceptance of the EVM is expressly subject to the following terms and conditions.

1.1 EVMs are intended solely for product or software developers for use in a research and development setting to facilitate feasibility evaluation, experimentation, or scientific analysis of TI semiconductors products. EVMs have no direct function and are not finished products. EVMs shall not be directly or indirectly assembled as a part or subassembly in any finished product. For clarification, any software or software tools provided with the EVM ("Software") shall not be subject to the terms and conditions set forth herein but rather shall be subject to the applicable terms and conditions that accompany such Software.

1.2 EVMs are not intended for consumer or household use. EVMs may not be sold, sublicensed, leased, rented, loaned, assigned, or otherwise distributed for commercial purposes by Users, in whole or in part, or used in any finished product or production system.

## 2 Limited Warranty and Related Remedies/Disclaimers:

2.1 These terms and conditions do not apply to Software. The warranty, if any, for Software is covered in the applicable Software License Agreement.

2.2 TI warrants that the TI EVM will conform to TI's published specifications for ninety (90) days after the date TI delivers such EVM to User. Notwithstanding the foregoing, TI shall not be liable for any defects that are caused by neglect, misuse or mistreatment by an entity other than TI, including improper installation or testing, or for any EVMs that have been altered or modified in any way by an entity other than TI. Moreover, TI shall not be liable for any defects that result from User's design, specifications or instructions for such EVMs. Testing and other quality control techniques are used to the extent TI deems necessary or as mandated by government requirements. TI does not test all parameters of each EVM.

2.3 If any EVM fails to conform to the warranty set forth above, TI's sole liability shall be at its option to repair or replace such EVM, or credit User's account for such EVM. TI's liability under this warranty shall be limited to EVMs that are returned during the warranty period to the address designated by TI and that are determined by TI not to conform to such warranty. If TI elects to repair or replace such EVM, TI shall have a reasonable time to repair such EVM or provide replacements. Repaired EVMs shall be warranted for the remainder of the original warranty period. Replaced EVMs shall be warranted for a new full ninety (90) day warranty period.

## 3 Regulatory Notices:

### 3.1 United States

#### 3.1.1 Notice applicable to EVMs not FCC-Approved:

This kit is designed to allow product developers to evaluate electronic components, circuitry, or software associated with the kit to determine whether to incorporate such items in a finished product and software developers to write software applications for use with the end product. This kit is not a finished product and when assembled may not be resold or otherwise marketed unless all required FCC equipment authorizations are first obtained. Operation is subject to the condition that this product not cause harmful interference to licensed radio stations and that this product accepts harmful interference. Unless the assembled kit is designed to operate under part 15, part 18 or part 95 of this chapter, the operator of the kit must operate under the authority of an FCC license holder or must secure an experimental authorization under part 5 of this chapter.

#### 3.1.2 For EVMs annotated as FCC – FEDERAL COMMUNICATIONS COMMISSION Part 15 Compliant:

##### CAUTION

This device complies with part 15 of the FCC Rules. Operation is subject to the following two conditions: (1) This device may not cause harmful interference, and (2) this device must accept any interference received, including interference that may cause undesired operation.

Changes or modifications not expressly approved by the party responsible for compliance could void the user's authority to operate the equipment.

##### FCC Interference Statement for Class A EVM devices

NOTE: This equipment has been tested and found to comply with the limits for a Class A digital device, pursuant to part 15 of the FCC Rules. These limits are designed to provide reasonable protection against harmful interference when the equipment is operated in a commercial environment. This equipment generates, uses, and can radiate radio frequency energy and, if not installed and used in accordance with the instruction manual, may cause harmful interference to radio communications. Operation of this equipment in a residential area is likely to cause harmful interference in which case the user will be required to correct the interference at his own expense.

##### FCC Interference Statement for Class B EVM devices

NOTE: This equipment has been tested and found to comply with the limits for a Class B digital device, pursuant to part 15 of the FCC Rules. These limits are designed to provide reasonable protection against harmful interference in a residential installation. This equipment generates, uses and can radiate radio frequency energy and, if not installed and used in accordance with the instructions, may cause harmful interference to radio communications. However, there is no guarantee that interference will not occur in a particular installation. If this equipment does cause harmful interference to radio or television reception, which can be determined by turning the equipment off and on, the user is encouraged to try to correct the interference by one or more of the following measures:

• Reorient or relocate the receiving antenna.

• Increase the separation between the equipment and receiver.

• Connect the equipment into an outlet on a circuit different from that to which the receiver is connected.

• Consult the dealer or an experienced radio/TV technician for help.

### 3.2 Canada

#### 3.2.1 For EVMs issued with an Industry Canada Certificate of Conformance to RSS-210

##### Concerning EVMs Including Radio Transmitters:

This device complies with Industry Canada license-exempt RSS standard(s). Operation is subject to the following two conditions: (1) this device may not cause interference, and (2) this device must accept any interference, including interference that may cause undesired operation of the device.

##### Concernant les EVMs avec appareils radio:

Le présent appareil est conforme aux CNR d'Industrie Canada applicables aux appareils radio exempts de licence. L'exploitation est autorisée aux deux conditions suivantes: (1) l'appareil ne doit pas produire de brouillage, et (2) l'utilisateur de l'appareil doit accepter tout brouillage radioélectrique subi, même si le brouillage est susceptible d'en compromettre le fonctionnement.

##### Concerning EVMs Including Detachable Antennas:

Under Industry Canada regulations, this radio transmitter may only operate using an antenna of a type and maximum (or lesser) gain approved for the transmitter by Industry Canada. To reduce potential radio interference to other users, the antenna type and its gain should be so chosen that the equivalent isotropically radiated power (e.i.r.p.) is not more than that necessary for successful communication. This radio transmitter has been approved by Industry Canada to operate with the antenna types listed in the user guide with the maximum permissible gain and required antenna impedance for each antenna type indicated. Antenna types not included in this list, having a gain greater than the maximum gain indicated for that type, are strictly prohibited for use with this device.

##### Concernant les EVMs avec antennas détachables

Conformément à la réglementation d'Industrie Canada, le présent émetteur radio peut fonctionner avec une antenne d'un type et d'un gain maximal (ou inférieur) approuvé pour l'émetteur par Industrie Canada. Dans le but de réduire les risques de brouillage radioélectrique à l'intention des autres utilisateurs, il faut choisir le type d'antenne et son gain de sorte que la puissance isotrope rayonnée équivalente (p.i.r.e.) ne dépasse pas l'intensité nécessaire à l'établissement d'une communication satisfaisante. Le présent émetteur radio a été approuvé par Industrie Canada pour fonctionner avec les types d'antenne énumérés dans le manuel d'usage et ayant un gain admissible maximal et l'impédance requise pour chaque type d'antenne. Les types d'antenne non inclus dans cette liste, ou dont le gain est supérieur au gain maximal indiqué, sont strictement interdits pour l'exploitation de l'émetteur

### 3.3 Japan

3.3.1 Notice for EVMs delivered in Japan: Please see http://www.tij.co.jp/lsds/ti_ja/general/eStore/notice_01.page 日本国内に輸入される評価用キット、ボードについては、次のところをご覧ください。http://www.tij.co.jp/lsds/ti_ja/general/eStore/notice_01.page

3.3.2 Notice for Users of EVMs Considered “Radio Frequency Products” in Japan: EVMs entering Japan may not be certified by TI as conforming to Technical Regulations of Radio Law of Japan.

If User uses EVMs in Japan, not certified to Technical Regulations of Radio Law of Japan, User is required by Radio Law of Japan to follow the instructions below with respect to EVMs:

1. Use EVMs in a shielded room or any other test facility as defined in the notification #173 issued by Ministry of Internal Affairs and Communications on March 28, 2006, based on Sub-section 1.1 of Article 6 of the Ministry's Rule for Enforcement of Radio Law of Japan.

2. Use EVMs only after User obtains the license of Test Radio Station as provided in Radio Law of Japan with respect to EVMs, or

3. Use of EVMs only after User obtains the Technical Regulations Conformity Certification as provided in Radio Law of Japan with respect to EVMs. Also, do not transfer EVMs, unless User gives the same notice above to the transferee. Please note that if User does not follow the instructions above, User will be subject to penalties of Radio Law of Japan.

【無線電波を送信する製品の開発キットをお使いになる際の注意事項】開発キットの中には技術基準適合証明を受けていないものがあります。技術適合証明を受けていないものご使用に際しては、電波法遵守のため、以下のいずれかの措置を取っていただく必要がありますのでご注意ください。

1. 電波法施行規則第6条第1項第1号に基づく平成18年3月28日総務省告示第173号で定められた電波暗室等の試験設備でご使用いただく。

2. 実験局の免許を取得後ご使用いただく。

3. 技術基準適合証明を取得後ご使用いただく。

なお、本製品は、上記の「ご使用にあたっての注意」を譲渡先、移転先に通知しない限り、譲渡、移転できないものとします。

上記を遵守頂けない場合は、電波法の罰則が適用される可能性があることをご留意ください。日本テキサス・イ

ンスツルメンツ株式会社

東京都新宿区西新宿6丁目24番1号

西新宿三井ビル

3.3.3 Notice for EVMs for Power Line Communication: Please see http://www.tij.co.jp/lsds/ti_ja/general/eStore/notice_02.page

電力線搬送波通信についての開発キットをお使いになる際の注意事項については、次のところをご覧ください。http://www.tij.co.jp/lsds/ti_ja/general/eStore/notice_02.page

## 4 EVM Use Restrictions and Warnings:

4.1 EVMS ARE NOT FOR USE IN FUNCTIONAL SAFETY AND/OR SAFETY CRITICAL EVALUATIONS, INCLUDING BUT NOT LIMITED TO EVALUATIONS OF LIFE SUPPORT APPLICATIONS.

4.2 User must read and apply the user guide and other available documentation provided by TI regarding the EVM prior to handling or using the EVM, including without limitation any warning or restriction notices. The notices contain important safety information related to, for example, temperatures and voltages.

4.3 Safety-Related Warnings and Restrictions:

4.3.1 User shall operate the EVM within TI's recommended specifications and environmental considerations stated in the user guide, other available documentation provided by TI, and any other applicable requirements and employ reasonable and customary safeguards. Exceeding the specified performance ratings and specifications (including but not limited to input and output voltage, current, power, and environmental ranges) for the EVM may cause personal injury or death, or property damage. If there are questions concerning performance ratings and specifications, User should contact a TI field representative prior to connecting interface electronics including input power and intended loads. Any loads applied outside of the specified output range may also result in unintended and/or inaccurate operation and/or possible permanent damage to the EVM and/or interface electronics. Please consult the EVM user guide prior to connecting any load to the EVM output. If there is uncertainty as to the load specification, please contact a TI field representative. During normal operation, even with the inputs and outputs kept within the specified allowable ranges, some circuit components may have elevated case temperatures. These components include but are not limited to linear regulators, switching transistors, pass transistors, current sense resistors, and heat sinks, which can be identified using the information in the associated documentation. When working with the EVM, please be aware that the EVM may become very warm.

4.3.2 EVMs are intended solely for use by technically qualified, professional electronics experts who are familiar with the dangers and application risks associated with handling electrical mechanical components, systems, and subsystems. User assumes all responsibility and liability for proper and safe handling and use of the EVM by User or its employees, affiliates, contractors or designees. User assumes all responsibility and liability to ensure that any interfaces (electronic and/or mechanical) between the EVM and any human body are designed with suitable isolation and means to safely limit accessible leakage currents to minimize the risk of electrical shock hazard. User assumes all responsibility and liability for any improper or unsafe handling or use of the EVM by User or its employees, affiliates, contractors or designees.

4.4 User assumes all responsibility and liability to determine whether the EVM is subject to any applicable international, federal, state, or local laws and regulations related to User's handling and use of the EVM and, if applicable, User assumes all responsibility and liability for compliance in all respects with such laws and regulations. User assumes all responsibility and liability for proper disposal and recycling of the EVM consistent with all applicable international, federal, state, and local requirements.

5. Accuracy of Information: To the extent TI provides information on the availability and function of EVMs, TI attempts to be as accurate as possible. However, TI does not warrant the accuracy of EVM descriptions, EVM availability or other information on its websites as accurate, complete, reliable, current, or error-free.

6. Disclaimers:

6.1 EXCEPT AS SET FORTH ABOVE, EVMS AND ANY WRITTEN DESIGN MATERIALS PROVIDED WITH THE EVM (AND THE DESIGN OF THE EVM ITSELF) ARE PROVIDED "AS IS" AND "WITH ALL FAULTS." TI DISCLAIMS ALL OTHER WARRANTIES, EXPRESS OR IMPLIED, REGARDING SUCH ITEMS, INCLUDING BUT NOT LIMITED TO ANY IMPLIED WARRANTIES OF MERCHANTABILITY OR FITNESS FOR A PARTICULAR PURPOSE OR NON-INFRINGEMENT OF ANY THIRD PARTY PATENTS, COPYRIGHTS, TRADE SECRETS OR OTHER INTELLECTUAL PROPERTY RIGHTS.

6.2 EXCEPT FOR THE LIMITED RIGHT TO USE THE EVM SET FORTH HEREIN, NOTHING IN THESE TERMS AND CONDITIONS SHALL BE CONSTRUED AS GRANTING OR CONFERRING ANY RIGHTS BY LICENSE, PATENT, OR ANY OTHER INDUSTRIAL OR INTELLECTUAL PROPERTY RIGHT OF TI, ITS SUPPLIERS/LICENSORS OR ANY OTHER THIRD PARTY, TO USE THE EVM IN ANY FINISHED END-USER OR READY-TO-USE FINAL PRODUCT, OR FOR ANY INVENTION, DISCOVERY OR IMPROVEMENT MADE, CONCEIVED OR ACQUIRED PRIOR TO OR AFTER DELIVERY OF THE EVM.

7. USER'S INDEMNITY OBLIGATIONS AND REPRESENTATIONS. USER WILL DEFEND, INDEMNIFY AND HOLD TI, ITS LICENSORS AND THEIR REPRESENTATIVES HARMLESS FROM AND AGAINST ANY AND ALL CLAIMS, DAMAGES, LOSSES, EXPENSES, COSTS AND LIABILITIES (COLLECTIVELY, "CLAIMS") ARISING OUT OF OR IN CONNECTION WITH ANY HANDLING OR USE OF THE EVM THAT IS NOT IN ACCORDANCE WITH THESE TERMS AND CONDITIONS. THIS OBLIGATION SHALL APPLY WHETHER CLAIMS ARISE UNDER STATUTE, REGULATION, OR THE LAW OF TORT, CONTRACT OR ANY OTHER LEGAL THEORY, AND EVEN IF THE EVM FAILS TO PERFORM AS DESCRIBED OR EXPECTED.

8. Limitations on Damages and Liability:

8.1 General Limitations. IN NO EVENT SHALL TI BE LIABLE FOR ANY SPECIAL, COLLATERAL, INDIRECT, PUNITIVE, INCIDENTAL, CONSEQUENTIAL, OR EXEMPLARY DAMAGES IN CONNECTION WITH OR ARISING OUT OF THESE TERMS AND CONDITIONS OR THE USE OF THE EVMS PROVIDED HEREUNDER, REGARDLESS OF WHETHER TI HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES. EXCLUDED DAMAGES INCLUDE, BUT ARE NOT LIMITED TO, COST OF REMOVAL OR REINSTALLATION, ANCILLARY COSTS TO THE PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES, RETESTING, OUTSIDE COMPUTER TIME, LABOR COSTS, LOSS OF GOODWILL, LOSS OF PROFITS, LOSS OF SAVINGS, LOSS OF USE, LOSS OF DATA, OR BUSINESS Interruption. NO CLAIM, SUIT OR ACTION SHALL BE BROUGHT AGAINST TI MORE THAN ONE YEAR AFTER THE RELATED CAUSE OF ACTION HAS OCCURRED.

8.2 Specific Limitations. IN NO EVENT SHALL TI'S AGGREGATE LIABILITY FROM ANY WARRANTY OR OTHER OBLIGATION ARISING OUT OF OR IN CONNECTION WITH THESE TERMS AND CONDITIONS, OR ANY USE OF ANY TI EVM PROVIDED HEREUNDER, EXCEED THE TOTAL AMOUNT PAID TO TI FOR THE PARTICULAR UNITS SOLD UNDER THESE TERMS AND CONDITIONS WITH RESPECT TO WHICH LOSSES OR DAMAGES ARE CLAIMED. THE EXISTENCE OF MORE THAN ONE CLAIM AGAINST THE PARTICULAR UNITS SOLD TO USER UNDER THESE TERMS AND CONDITIONS SHALL NOT ENLARGE OR EXTEND THIS LIMIT.

9. Return Policy. Except as otherwise provided, TI does not offer any refunds, returns, or exchanges. Furthermore, no return of EVM(s) will be accepted if the package has been opened and no return of the EVM(s) will be accepted if they are damaged or otherwise not in a resalable condition. If User feels it has been incorrectly charged for the EVM(s) it ordered or that delivery violates the applicable order, User should contact TI. All refunds will be made in full within thirty (30) working days from the return of the components(s), excluding any postage or packaging costs.

10. Governing Law: These terms and conditions shall be governed by and interpreted in accordance with the laws of the State of Texas, without reference to conflict-of-laws principles. User agrees that non-exclusive jurisdiction for any dispute arising out of or relating to these terms and conditions lies within courts located in the State of Texas and consents to venue in Dallas County, Texas. Notwithstanding the foregoing, any judgment may be enforced in any United States or foreign court, and TI may seek injunctive relief in any United States or foreign court.

# IMPORTANT NOTICE

Texas Instruments Incorporated and its subsidiaries (TI) reserve the right to make corrections, enhancements, improvements and other changes to its semiconductor products and services per JESD46, latest issue, and to discontinue any product or service per JESD48, latest issue. Buyers should obtain the latest relevant information before placing orders and should verify that such information is current and complete. All semiconductor products (also referred to herein as "components") are sold subject to TI's terms and conditions of sale supplied at the time of order acknowledgment.

TI warrants performance of its components to the specifications applicable at the time of sale, in accordance with the warranty in TI's terms and conditions of sale of semiconductor products. Testing and other quality control techniques are used to the extent TI deems necessary to support this warranty. Except where mandated by applicable law, testing of all parameters of each component is not necessarily performed.

TI assumes no liability for applications assistance or the design of Buyers' products. Buyers are responsible for their products and applications using TI components. To minimize the risks associated with Buyers' products and applications, Buyers should provide adequate design and operating safeguards.

TI does not warrant or represent that any license, either express or implied, is granted under any patent right, copyright, mask work right, or other intellectual property right relating to any combination, machine, or process in which TI components or services are used. Information published by TI regarding third-party products or services does not constitute a license to use such products or services or a warranty or endorsement thereof. Use of such information may require a license from a third party under the patents or other intellectual property of the third party, or a license from TI under the patents or other intellectual property of TI.

Reproduction of significant portions of TI information in TI data books or data sheets is permissible only if reproduction is without alteration and is accompanied by all associated warranties, conditions, limitations, and notices. TI is not responsible for such altered documentation. Information of third parties may be subject to additional restrictions.

Resale of TI components or services with statements different from or beyond the parameters stated by TI for that component or service voids all express and any implied warranties for the associated TI component or service and is an unfair and deceptive business practice. TI is not responsible or liable for any such statements.

Buyer acknowledges and agrees that it is solely responsible for compliance with all legal, regulatory and safety-related requirements concerning its products, and any use of TI components in its applications, notwithstanding any applications-related information or support that may be provided by TI. Buyer represents and agrees that it has all the necessary expertise to create and implement safeguards which anticipate dangerous consequences of failures, monitor failures and their consequences, lessen the likelihood of failures that might cause harm and take appropriate remedial actions. Buyer will fully indemnify TI and its representatives against any damages arising out of the use of any TI components in safety-critical applications.

In some cases, TI components may be promoted specifically to facilitate safety-related applications. With such components, TI's goal is to help enable customers to design and create their own end-product solutions that meet applicable functional safety standards and requirements. Nonetheless, such components are subject to these terms.

No TI components are authorized for use in FDA Class III (or similar life-critical medical equipment) unless authorized officers of the parties have executed a special agreement specifically governing such use.

Only those TI components which TI has specifically designated as military grade or "enhanced plastic" are designed and intended for use in military/aerospace applications or environments. Buyer acknowledges and agrees that any military or aerospace use of TI components which have not been so designated is solely at the Buyer's risk, and that Buyer is solely responsible for compliance with all legal and regulatory requirements in connection with such use.

TI has specifically designated certain components as meeting ISO/TS16949 requirements, mainly for automotive use. In any case of use of non-designated products, TI will not be responsible for any failure to meet ISO/TS16949.



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Products</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>Applications</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Audio</td><td style='text-align: center; word-wrap: break-word;'>www.ti.com/audio</td><td style='text-align: center; word-wrap: break-word;'>Automotive and Transportation</td><td style='text-align: center; word-wrap: break-word;'>www.ti.com/automotive</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Amplifiers</td><td style='text-align: center; word-wrap: break-word;'>amplifier.ti.com</td><td style='text-align: center; word-wrap: break-word;'>Communications and Telecom</td><td style='text-align: center; word-wrap: break-word;'>www.ti.com/communications</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Data Converters</td><td style='text-align: center; word-wrap: break-word;'>dataconverter.ti.com</td><td style='text-align: center; word-wrap: break-word;'>Computers and Peripherals</td><td style='text-align: center; word-wrap: break-word;'>www.ti.com/computers</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>DLP $ ^{®} $ Products</td><td style='text-align: center; word-wrap: break-word;'>www.dlp.com</td><td style='text-align: center; word-wrap: break-word;'>Consumer Electronics</td><td style='text-align: center; word-wrap: break-word;'>www.ti.com/consumer-apps</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>DSP</td><td style='text-align: center; word-wrap: break-word;'>dsp.ti.com</td><td style='text-align: center; word-wrap: break-word;'>Energy and Lighting</td><td style='text-align: center; word-wrap: break-word;'>www.ti.com/energy</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Clocks and Timers</td><td style='text-align: center; word-wrap: break-word;'>www.ti.com/clocks</td><td style='text-align: center; word-wrap: break-word;'>Industrial</td><td style='text-align: center; word-wrap: break-word;'>www.ti.com/industrial</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Interface</td><td style='text-align: center; word-wrap: break-word;'>interface.ti.com</td><td style='text-align: center; word-wrap: break-word;'>Medical</td><td style='text-align: center; word-wrap: break-word;'>www.ti.com/medical</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Logic</td><td style='text-align: center; word-wrap: break-word;'>logic.ti.com</td><td style='text-align: center; word-wrap: break-word;'>Security</td><td style='text-align: center; word-wrap: break-word;'>www.ti.com/security</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Power Mgmt</td><td style='text-align: center; word-wrap: break-word;'>power.ti.com</td><td style='text-align: center; word-wrap: break-word;'>Space, Avionics and Defense</td><td style='text-align: center; word-wrap: break-word;'>www.ti.com/space-avionics-defense</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Microcontrollers</td><td style='text-align: center; word-wrap: break-word;'>microcontroller.ti.com</td><td style='text-align: center; word-wrap: break-word;'>Video and Imaging</td><td style='text-align: center; word-wrap: break-word;'>www.ti.com/video</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>RFID</td><td style='text-align: center; word-wrap: break-word;'>www.ti-rfid.com</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>OMAP Applications Processors</td><td style='text-align: center; word-wrap: break-word;'>www.ti.com/omap</td><td style='text-align: center; word-wrap: break-word;'>TI E2E Community</td><td style='text-align: center; word-wrap: break-word;'>e2e.ti.com</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Wireless Connectivity</td><td style='text-align: center; word-wrap: break-word;'>www.ti.com/wirelessconnectivity</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'></td></tr></table>


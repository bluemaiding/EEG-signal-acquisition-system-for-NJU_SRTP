RHD2216

RHD2132

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//9d6caac7-fe08-446a-b5a0-7ec8ac5f9c89/markdown_0/imgs/img_in_image_box_139_284_376_479.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A31Z%2F-1%2F%2Fcb5f7f2352188e79d022f13680346c62924029010ddd670abb95259529b610ad" alt="Image" width="19%" /></div>


#### Features

# Digital Electrophysiology Interface Chips

Fully integrated electrophysiology amplifier array with on-chip 16-bit analog-to-digital converter (ADC) and industry-standard serial peripheral interface (SPI)

ADC operation to 1.05 MSamples per second; supports sampling 32 amplifier channels at 30 kSamples/s each

Low input-referred noise: 2.4  $ \mu $V $ _{rms} $ typical

Standard four-wire 16-bit SPI interface with CMOS or low-voltage differential signaling (LVDS) I/O pins

♦ Upper cutoff frequency of all amplifiers set by on-chip registers; adjustable from 100 Hz to 20 kHz

♦ Lower cutoff frequency of all amplifiers set by on-chip registers; adjustable from 0.1 Hz to 500 Hz

Integrated multi-frequency in situ electrode impedance measurement capability

Optional on-chip DSP high-pass filters for amplifier offset removal

Auxiliary ADC inputs for interfacing additional sensors.

Individual amplifier power up/down for power minimization

#### Applications

Recording spikes and/or local field potentials (LFPs) from microelectrodes

♦ Low-power wireless headstages or backpacks for electrophysiology experiments

Miniaturized multi-channel headstages for neural or ECoG recording

“Smart Petri dish” in vitro recording systems

Portable EKG or EMG monitoring systems

Advanced prosthetic limb controller front-ends

11 December 2012; updated 8 December 2023

#### Description

The Intan Technologies RHD2000-series microchips are complete low-power electrophysiology signal acquisition systems. These patent-pending devices contain arrays of low-noise amplifiers with programmable bandwidths and are suitable for a wide variety of biopotential monitoring applications. Innovative circuit architecture combines amplifiers, analog and digital filters, a multiplexed 16-bit analog-to-digital converter (ADC), and a flexible electrode impedance measurement module onto a single silicon chip. In practice, many recording electrodes are connected directly to one side of the chip, and serial digital data exits the other side on a standard SPI bus.

The upper and lower bandwidths of the amplifiers may be dynamically programmed by means of internal registers on each chip. This flexibility allows the chips to be optimized for different types of signals (e.g., 0.1 – 100 Hz for EKG signals, 250 Hz – 7.5 kHz for neural action potentials). Internal capacitors reject DC offset voltages at the input electrodes, eliminating problems with built-in potentials at the electrode-tissue interface.

A low-distortion, high-speed analog multiplexer (MUX) allows many amplifiers to share the on-chip ADC. The ADC can sample each channel up to 30 kSamples/s. Each chip includes three auxiliary input pins for connecting external sensors or other analog voltages which may be sampled using the ADC. Additional on-chip circuitry enables in situ electrode impedance measurements at user-programmable frequencies. By transforming weak electrode signals directly into a digital data stream, the RHD2000 replaces all analog instrumentation circuitry in electrophysiology monitoring and acquisition systems.

RHD2000-series chips are packaged in standard 8mm × 8mm QFN surface mount packages, or available in bare die form. The small footprint and low power consumption of the multi-channel chips enable the miniaturization of front end electronics for miniature headstages and other wearable or portable biopotential recording systems.

### RHD2000 Series Digital Electrophysiology Interface Chips

### Simplified Chip Diagrams

##### RHD2000-SERIES FAMILY

There are three devices in the RHD2000-series electrophysiology interface family: the RHD2216 and RHD2132, which are described in this datasheet, and the RHD2164 which is described in its own datasheet available on the Intan Technologies website. The following table lists the features of these chips:



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>DEVICE</td><td style='text-align: center; word-wrap: break-word;'>AMPLIFIERS PER CHIP</td><td style='text-align: center; word-wrap: break-word;'>AMPLIFIER INPUT PINS</td><td style='text-align: center; word-wrap: break-word;'>PACKAGE SIZE</td><td style='text-align: center; word-wrap: break-word;'>BARE DIE SIZE</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>RHD2216</td><td style='text-align: center; word-wrap: break-word;'>16</td><td style='text-align: center; word-wrap: break-word;'>16  $ \times $ 2 differential amplifier inputs</td><td style='text-align: center; word-wrap: break-word;'>8 mm  $ \times $ 8 mm 56-pin QFN</td><td style='text-align: center; word-wrap: break-word;'>4.8 mm  $ \times $ 4.1 mm</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>RHD2132</td><td style='text-align: center; word-wrap: break-word;'>32</td><td style='text-align: center; word-wrap: break-word;'>32 unipolar amplifier inputs;\n1 common reference input</td><td style='text-align: center; word-wrap: break-word;'>8 mm  $ \times $ 8 mm 56-pin QFN</td><td style='text-align: center; word-wrap: break-word;'>4.8 mm  $ \times $ 4.1 mm</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>RHD2164</td><td style='text-align: center; word-wrap: break-word;'>64</td><td style='text-align: center; word-wrap: break-word;'>64 unipolar amplifier inputs;\n1 common reference input</td><td style='text-align: center; word-wrap: break-word;'>9 mm  $ \times $ 7 mm 104-pin BGA</td><td style='text-align: center; word-wrap: break-word;'>7.3 mm  $ \times $ 4.2 mm</td></tr></table>

The positive and negative amplifier inputs on the RHD2216 have balanced input impedances; this will provide the best rejection of common-mode noise (most commonly, 50/60 Hz interference) if all electrodes, including reference electrodes, are roughly the same impedance. This is usually the case for surface recording.

The RHD2132 and RHD2164 can be used in applications where the reference electrode has a much different impedance than the recording electrodes (e.g., microelectrodes for neural recording with a platinum or Ag/AgCl reference wire) or in cases where common-mode noise will not be severe (e.g., implanted devices). The common reference input on the RHD2132 (ref_elec) is connected to the negative input of all 32 amplifiers, and therefore has an input impedance 32 times lower than the individual amplifier inputs. See the "Electrical Characteristics" section for details.

Simplified functional block diagrams of these chips are shown on the following pages.

#### Package Descriptions

<div style="text-align: center;"><div style="text-align: center;">RHD2132: 56-Pin QFN Package</div> </div>


RHD2216: 56-Pin QFN Package

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//9d6caac7-fe08-446a-b5a0-7ec8ac5f9c89/markdown_1/imgs/img_in_chart_box_145_905_601_1341.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A32Z%2F-1%2F%2F9228cbc0ef36a33b751505226f38aac35ef516d0996c48f85c310af9e742dd4e" alt="Image" width="37%" /></div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//9d6caac7-fe08-446a-b5a0-7ec8ac5f9c89/markdown_1/imgs/img_in_chart_box_616_901_1069_1346.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A32Z%2F-1%2F%2F53f19d54ff5eccba7ee6e62036f77afd78354e3556e1db3fb7cd8f38f11d734c" alt="Image" width="37%" /></div>


### RHD2000 Series Digital Electrophysiology Interface Chips

### RHD2132 Simplified Diagram

The RHD2132 contains an array of 32 amplifiers having unipolar inputs (in0, in1,...) and a common, shared reference line (ref_elec).

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//9d6caac7-fe08-446a-b5a0-7ec8ac5f9c89/markdown_2/imgs/img_in_image_box_144_260_1074_1084.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A33Z%2F-1%2F%2Fbb5094a16af5cf55df2ee98fc718e785e521fd06c8c998b0502b72049f76f728" alt="Image" width="75%" /></div>


### RHD2000 Series Digital Electrophysiology Interface Chips

### RHD2216 Simplified Diagram

The RHD2216 contains an array of 16 amplifiers having independently accessible differential inputs (in0+, in0-, in1+, in1-,...).

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//5d918901-2f22-48c9-b885-caf95358ec92/markdown_0/imgs/img_in_image_box_142_259_1077_1100.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A34Z%2F-1%2F%2Fd755033988d8a57417c68f1567ec91c93d24a527b603055dcff3ffec65dc812c" alt="Image" width="76%" /></div>


### RHD2000 Series Digital Electrophysiology Interface Chips

### Pin Descriptions



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>PIN</td><td style='text-align: center; word-wrap: break-word;'>TYPE</td><td style='text-align: center; word-wrap: break-word;'>FUNCTION</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>VDD, GND</td><td style='text-align: center; word-wrap: break-word;'>power</td><td style='text-align: center; word-wrap: break-word;'>3.3V power supply (3.2V - 3.6V). All VDD pins must be connected to the same potential. All GND pins must be connected to the same potential. (See the &quot;Supply Voltage Levels&quot; section for derating under 3.0V operation.)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>in0, in1, in2,...</td><td style='text-align: center; word-wrap: break-word;'>analog inputs</td><td style='text-align: center; word-wrap: break-word;'>Unipolar amplifier inputs (RHD2132 only).</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ref_elec</td><td style='text-align: center; word-wrap: break-word;'>analog input</td><td style='text-align: center; word-wrap: break-word;'>Amplifier array common reference (negative) input (RHD2132 only).</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>in0+, in0-,...</td><td style='text-align: center; word-wrap: break-word;'>analog inputs</td><td style='text-align: center; word-wrap: break-word;'>Differential (bipolar) amplifier inputs (RHD2216 only).</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>LVDS_en</td><td style='text-align: center; word-wrap: break-word;'>digital input</td><td style='text-align: center; word-wrap: break-word;'>When LVDS_en is pulled high, communication with the SPI data bus is conducted using low-voltage differential signaling (LVDS). When LVDS_en is pulled low, SPI communication uses traditional CMOS-level signaling.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>CS+, CS-</td><td style='text-align: center; word-wrap: break-word;'>digital LVDS input pair</td><td style='text-align: center; word-wrap: break-word;'>Active-low chip select input for SPI data bus. The falling edge of this signal is also used to trigger an ADC sample. If LVDS_en is pulled low, only CS+ is used as a standard CMOS-level input. If LVDS_en is pulled high, both pins are used as an LVDS input pair.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>SCLK+, SCLK-</td><td style='text-align: center; word-wrap: break-word;'>digital LVDS input pair</td><td style='text-align: center; word-wrap: break-word;'>Serial clock input for SPI data bus. The base value of the clock is zero (CPOL = 0). If LVDS_en is pulled low, only SCLK+ is used as a standard CMOS-level input. If LVDS_en is pulled high, both pins are used as an LVDS input pair.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>MOSI+, MOSI-</td><td style='text-align: center; word-wrap: break-word;'>digital LVDS input pair</td><td style='text-align: center; word-wrap: break-word;'>Serial data input (&quot;Master Out, Slave In&quot;) for SPI data bus. The RHD2000 chip always acts as slave in an SPI data link. This line is sampled on the rising edge of SCLK. If LVDS_en is pulled low, only MOSI+ is used as a standard CMOS-level input. If LVDS_en is pulled high, both pins are used as an LVDS input pair.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>MISO+, MISO-</td><td style='text-align: center; word-wrap: break-word;'>digital LVDS output pair</td><td style='text-align: center; word-wrap: break-word;'>Serial data output (&quot;Master In, Slave Out&quot;) for SPI data bus. The RHD2000 chip always acts as slave in an SPI data link. The value of this line changes in response to a falling edge on SCLK. If LVDS_en is pulled low, only MISO+ is used as a standard CMOS-level output. If LVDS_en is pulled high, both pins are used as an LVDS output pair.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>auxin1, auxin2, auxin3</td><td style='text-align: center; word-wrap: break-word;'>analog input</td><td style='text-align: center; word-wrap: break-word;'>Auxiliary analog inputs to the on-chip ADC (0.10V-2.45V range). Alternatively, off-chip resistors may be connected to these pins to set amplifier bandwidth if the on-chip bandwidth registers are not used. If not used, these pins should be tied to VDD to minimize power dissipation.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>auxout</td><td style='text-align: center; word-wrap: break-word;'>digital output</td><td style='text-align: center; word-wrap: break-word;'>This pin is an auxiliary CMOS digital output that is controlled or tristated by setting registers on the chip. If not used, this pin should be left unconnected. This pin should never be tied to ground or VDD, as the operation of this pin is undefined at power-up.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>elec_test</td><td style='text-align: center; word-wrap: break-word;'>analog input</td><td style='text-align: center; word-wrap: break-word;'>Can be used to inject AC current for electrode impedance measurement or DC voltage for electrode activation. If the on-chip electrode impedance test circuits are used, this pin should be left unconnected. Tying this pin to ground will disable all on-chip and off-chip impedance test capabilities.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>VESD</td><td style='text-align: center; word-wrap: break-word;'>power</td><td style='text-align: center; word-wrap: break-word;'>Electrostatic discharge protection power line for amplifier inputs. This line should be tied to ground whenever the amplifiers are used. It may be tied to a higher voltage only during electrode activation. (See the &quot;Amplifier Input Protection&quot; section for more information.)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>ADC_ref</td><td style='text-align: center; word-wrap: break-word;'>analog output</td><td style='text-align: center; word-wrap: break-word;'>An external 10 nF ceramic capacitor to ground must be connected to this pin, and placed in close proximity to the chip to stabilize the on-chip voltage reference generator used by the ADC. A voltage of approximately 1.225V will appear on this pin during operation. See the &quot;Analog-to-Digital Converter&quot; section for more information.</td></tr></table>

### RHD2000 Series Digital Electrophysiology Interface Chips

#### Electrical Characteristics

<div style="text-align: center;"><div style="text-align: center;"> $ T_A = 25^\circ\text{C}, V_{DD} = 3.3\text{V} $ unless otherwise noted.</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>SYMBOL</td><td style='text-align: center; word-wrap: break-word;'>PARAMETER</td><td style='text-align: center; word-wrap: break-word;'>CONDITIONS</td><td style='text-align: center; word-wrap: break-word;'>VALUE</td><td style='text-align: center; word-wrap: break-word;'>UNITS</td><td style='text-align: center; word-wrap: break-word;'>COMMENTS</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>V_{DD}</td><td style='text-align: center; word-wrap: break-word;'>Supply Voltage</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>3.2 - 3.6</td><td style='text-align: center; word-wrap: break-word;'>V</td><td style='text-align: center; word-wrap: break-word;'>Recommended nominal supply voltage is 3.3V. See text for derating under 3.0V operation.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Z_{diginCMOS}</td><td style='text-align: center; word-wrap: break-word;'>CMOS Digital Input Impedance</td><td style='text-align: center; word-wrap: break-word;'>LVDS_en = 0</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>pF</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Z_{diginLVDS}</td><td style='text-align: center; word-wrap: break-word;'>LVDS Digital Input Impedance</td><td style='text-align: center; word-wrap: break-word;'>LVDS_en = 1</td><td style='text-align: center; word-wrap: break-word;'>150</td><td style='text-align: center; word-wrap: break-word;'>k $ \Omega $</td><td style='text-align: center; word-wrap: break-word;'>LVDS inputs are weakly pulled to V_{DD} if unconnected. User must add 100  $ \Omega $ termination.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Z_{auxin}</td><td style='text-align: center; word-wrap: break-word;'>Auxiliary Analog Input Impedance</td><td style='text-align: center; word-wrap: break-word;'>On-chip bandwidth selection enabled</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>pF</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>V_{inLO}</td><td style='text-align: center; word-wrap: break-word;'>CMOS Digital &quot;Low&quot; Input Voltage</td><td style='text-align: center; word-wrap: break-word;'>For all non-LVDS digital inputs to chip</td><td style='text-align: center; word-wrap: break-word;'>-0.4 - +0.7</td><td style='text-align: center; word-wrap: break-word;'>V</td><td style='text-align: center; word-wrap: break-word;'>Nominal &quot;low&quot; input voltage is GND (0 V).</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>V_{inHI}</td><td style='text-align: center; word-wrap: break-word;'>CMOS Digital &quot;High&quot; Input Voltage</td><td style='text-align: center; word-wrap: break-word;'>For all non-LVDS digital inputs to chip</td><td style='text-align: center; word-wrap: break-word;'>2.4 - 3.6</td><td style='text-align: center; word-wrap: break-word;'>V</td><td style='text-align: center; word-wrap: break-word;'>5V signals should never be applied directly to the chips.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>V_{inLVDS-CM}</td><td style='text-align: center; word-wrap: break-word;'>LVDS Input Common-Mode Voltage</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>1.0 - 1.5</td><td style='text-align: center; word-wrap: break-word;'>V</td><td style='text-align: center; word-wrap: break-word;'>Suggested common-mode level is 1.25 V.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>V_{inLVDS-D}</td><td style='text-align: center; word-wrap: break-word;'>LVDS Input Differential Voltage</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>$ \pm 250 $ -  $ \pm 500 $</td><td style='text-align: center; word-wrap: break-word;'>mV</td><td style='text-align: center; word-wrap: break-word;'>Suggested differential voltage is  $ \pm 350 $ mV.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>V_{outLVDS-CM}</td><td style='text-align: center; word-wrap: break-word;'>LVDS Output Common-Mode Voltage</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>1.25</td><td style='text-align: center; word-wrap: break-word;'>V</td><td style='text-align: center; word-wrap: break-word;'>Typical</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>V_{outLVDS-D}</td><td style='text-align: center; word-wrap: break-word;'>LVDS Output Differential Voltage</td><td style='text-align: center; word-wrap: break-word;'>With 100  $ \Omega $ termination</td><td style='text-align: center; word-wrap: break-word;'>$ \pm 350 $</td><td style='text-align: center; word-wrap: break-word;'>mV</td><td style='text-align: center; word-wrap: break-word;'>Typical</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>A_{D}</td><td style='text-align: center; word-wrap: break-word;'>Amplifier Differential Gain</td><td style='text-align: center; word-wrap: break-word;'>In midband region between  $ f_{L} $ and  $ f_{H} $</td><td style='text-align: center; word-wrap: break-word;'>192\n45.7</td><td style='text-align: center; word-wrap: break-word;'>V/V dB</td><td style='text-align: center; word-wrap: break-word;'>This gain yields an ADC step size ( $ V_{LSB} $) of 0.195  $ \mu $V, referred to the electrode.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>A_{O}</td><td style='text-align: center; word-wrap: break-word;'>Amplifier DC Differential Gain</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>V/V</td><td style='text-align: center; word-wrap: break-word;'>Complete DC rejection, unlike amplifiers that have  $ A_{O} = 1 $ V/V.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>V_{LSB}</td><td style='text-align: center; word-wrap: break-word;'>Voltage Step Size of ADC (Least Significant Bit)</td><td style='text-align: center; word-wrap: break-word;'>referred to amplifier input referred to auxiliary ADC input referred to supply voltage sensor</td><td style='text-align: center; word-wrap: break-word;'>0.195\n37.4\n74.8</td><td style='text-align: center; word-wrap: break-word;'>$ \mu $V\n $ \mu $V</td><td style='text-align: center; word-wrap: break-word;'>1-pole roll-off below  $ f_{L} $.\nOn-chip bandwidth selection registers have range of 0.1 Hz-500 Hz.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>f_{L}</td><td style='text-align: center; word-wrap: break-word;'>Amplifier Low-Frequency 3-dB Cutoff Frequency (High-Pass Filter)</td><td style='text-align: center; word-wrap: break-word;'>Set by off-chip resistor or on-chip registers; tunable from 0.02 Hz to 1.0 kHz</td><td style='text-align: center; word-wrap: break-word;'>0.02 - 1000</td><td style='text-align: center; word-wrap: break-word;'>Hz</td><td style='text-align: center; word-wrap: break-word;'>1-pole roll-off below  $ f_{L} $.\nOn-chip bandwidth selection registers have range of 0.1 Hz-500 Hz.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>f_{H}</td><td style='text-align: center; word-wrap: break-word;'>Amplifier High-Frequency 3-dB Cutoff Frequency (Low-Pass Filter)</td><td style='text-align: center; word-wrap: break-word;'>Set by two off-chip resistors or on-chip registers; tunable from 10 Hz to 20 kHz</td><td style='text-align: center; word-wrap: break-word;'>10 - 20000</td><td style='text-align: center; word-wrap: break-word;'>Hz</td><td style='text-align: center; word-wrap: break-word;'>3-pole  $ 3^{{rd}} $-order Butterworth filter roll-off above  $ f_{H} $.\nOn-chip bandwidth selection registers have range of 100 Hz-20 kHz.</td></tr></table>

### RHD2000 Series Digital Electrophysiology Interface Chips

#### Electrical Characteristics

<div style="text-align: center;"><div style="text-align: center;"> $ T_A = 25^\circ\text{C}, V_{DD} = 3.3\text{V} $ unless otherwise noted.</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>SYMBOL</td><td style='text-align: center; word-wrap: break-word;'>PARAMETER</td><td style='text-align: center; word-wrap: break-word;'>CONDITIONS</td><td style='text-align: center; word-wrap: break-word;'>VALUE</td><td style='text-align: center; word-wrap: break-word;'>UNITS</td><td style='text-align: center; word-wrap: break-word;'>COMMENTS</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Vamp-AC</td><td style='text-align: center; word-wrap: break-word;'>Amplifier AC Input Voltage Range</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>$ \pm 5.0 $</td><td style='text-align: center; word-wrap: break-word;'>mV</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Vamp-DC</td><td style='text-align: center; word-wrap: break-word;'>Amplifier Input Voltage Allowable DC Offset</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>$ \pm 0.4 $</td><td style='text-align: center; word-wrap: break-word;'>V</td><td style='text-align: center; word-wrap: break-word;'>ESD diodes conduct to ground as DC offset increases.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Vos</td><td style='text-align: center; word-wrap: break-word;'>Amplifier Input-Referred Offset Voltage</td><td style='text-align: center; word-wrap: break-word;'>DSP offset removal filter disabled</td><td style='text-align: center; word-wrap: break-word;'>$ &lt; \pm 100 $</td><td style='text-align: center; word-wrap: break-word;'>$ \mu V $</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>CMRR</td><td style='text-align: center; word-wrap: break-word;'>Amplifier Common Mode Rejection Ratio</td><td style='text-align: center; word-wrap: break-word;'>f = 50 or 60 Hz\nf = 1 kHz</td><td style='text-align: center; word-wrap: break-word;'>82</td><td style='text-align: center; word-wrap: break-word;'>dB</td><td style='text-align: center; word-wrap: break-word;'>Typical</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>PSRR</td><td style='text-align: center; word-wrap: break-word;'>Amplifier Power Supply Rejection Ratio</td><td style='text-align: center; word-wrap: break-word;'>f = 50 or 60 Hz\nf = 1 kHz</td><td style='text-align: center; word-wrap: break-word;'>75</td><td style='text-align: center; word-wrap: break-word;'>dB</td><td style='text-align: center; word-wrap: break-word;'>Typical</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>I_b</td><td style='text-align: center; word-wrap: break-word;'>Amplifier Crosstalk</td><td style='text-align: center; word-wrap: break-word;'>f = 0.1 Hz to 10 kHz</td><td style='text-align: center; word-wrap: break-word;'>-68</td><td style='text-align: center; word-wrap: break-word;'>dB</td><td style='text-align: center; word-wrap: break-word;'>Typical; measured between adjacent amplifiers on chip.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>I_bREF</td><td style='text-align: center; word-wrap: break-word;'>Amplifier Input Bias Current</td><td style='text-align: center; word-wrap: break-word;'>-0.2 V &lt; V_IN &lt; +0.2 V\n-0.3 V &lt; V_IN &lt; +0.3 V\n-0.4 V &lt; V_IN &lt; +0.4 V</td><td style='text-align: center; word-wrap: break-word;'>&lt; 20\n&lt; 500\n&lt; 20</td><td style='text-align: center; word-wrap: break-word;'>pA\npA\nnA</td><td style='text-align: center; word-wrap: break-word;'>Individual amplifier input (inX, inX+, or inX- pin)\nVoltage referenced to GND.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>C_in</td><td style='text-align: center; word-wrap: break-word;'>Amplifier Reference Input Bias Current</td><td style='text-align: center; word-wrap: break-word;'>-0.2 V &lt; V_REF &lt; +0.2 V\n-0.3 V &lt; V_REF &lt; +0.3 V\n-0.4 V &lt; V_REF &lt; +0.4 V</td><td style='text-align: center; word-wrap: break-word;'>&lt; 120\n&lt; 3\n&lt; 120</td><td style='text-align: center; word-wrap: break-word;'>pA\nnA\nnA</td><td style='text-align: center; word-wrap: break-word;'>Common amplifier reference (ref_elec pin)\nVoltage referenced to GND.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>C_inREF</td><td style='text-align: center; word-wrap: break-word;'>Amplifier Reference Input Capacitance</td><td style='text-align: center; word-wrap: break-word;'>RHD2132</td><td style='text-align: center; word-wrap: break-word;'>325</td><td style='text-align: center; word-wrap: break-word;'>pF</td><td style='text-align: center; word-wrap: break-word;'>Individual amplifier input (inX, inX+, or inX- pin)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>|Z_in|</td><td style='text-align: center; word-wrap: break-word;'>Amplifier Input Impedance</td><td style='text-align: center; word-wrap: break-word;'>f = 10 Hz\nf = 1 kHz</td><td style='text-align: center; word-wrap: break-word;'>1300</td><td style='text-align: center; word-wrap: break-word;'>M $ \Omega $\n13</td><td style='text-align: center; word-wrap: break-word;'>Common amplifier reference (ref_elec pin)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>|Z_inREF|</td><td style='text-align: center; word-wrap: break-word;'>Amplifier Reference Input Impedance</td><td style='text-align: center; word-wrap: break-word;'>f = 10 Hz, RHD2132\nf = 1 kHz, RHD2132</td><td style='text-align: center; word-wrap: break-word;'>50\n0.5</td><td style='text-align: center; word-wrap: break-word;'>M $ \Omega $\n0.5</td><td style='text-align: center; word-wrap: break-word;'>Individual amplifier input (inX, inX+, or inX- pin)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>V_ni</td><td style='text-align: center; word-wrap: break-word;'>Amplifier Input-Referred Noise</td><td style='text-align: center; word-wrap: break-word;'>V_IN = 10 mV_P.P</td><td style='text-align: center; word-wrap: break-word;'>2.4</td><td style='text-align: center; word-wrap: break-word;'>$ \mu V_{rms} $</td><td style='text-align: center; word-wrap: break-word;'>Typical. Variesslightly (&lt; 15%)\nwith amplifier bandwidth.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>THD</td><td style='text-align: center; word-wrap: break-word;'>Amplifier Total Harmonic Distortion (with f_L = 0.1 Hz, f_H = 10 kHz)</td><td style='text-align: center; word-wrap: break-word;'>f = 1 kHz\nV_IN = 4 mV_P.P\nV_IN = 10 mV_P.P</td><td style='text-align: center; word-wrap: break-word;'>0.1\n&lt; 0.8</td><td style='text-align: center; word-wrap: break-word;'>%</td><td style='text-align: center; word-wrap: break-word;'>Includes any nonlinearity in MUX. Distortion may increase near f_L and f_H.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>f_MUX</td><td style='text-align: center; word-wrap: break-word;'>Maximum ADC MUX Switching Frequency</td><td style='text-align: center; word-wrap: break-word;'>1.05</td><td style='text-align: center; word-wrap: break-word;'>MHz</td><td colspan="2">32 amplifiers can be sampled up to 30 kSamples/s each.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Size of Packaged RHD2216 or RHD2132</td><td style='text-align: center; word-wrap: break-word;'>Size of Packaged RHD2216 or RHD2132</td><td style='text-align: center; word-wrap: break-word;'>$ 8.0 \times 8.0 $</td><td style='text-align: center; word-wrap: break-word;'>$ mm^{2} $</td><td colspan="2">56-pin plastic QFN package (0.85 mm thick)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Mass of Packaged RHD2216 or RHD2132</td><td style='text-align: center; word-wrap: break-word;'>Mass of Packaged RHD2216 or RHD2132</td><td style='text-align: center; word-wrap: break-word;'>168</td><td style='text-align: center; word-wrap: break-word;'>mg</td><td colspan="2"></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Size of RHD2216 or RHD2132 Bare Die</td><td style='text-align: center; word-wrap: break-word;'>Size of RHD2216 or RHD2132</td><td style='text-align: center; word-wrap: break-word;'>$ 4.8 \times 4.1 $</td><td style='text-align: center; word-wrap: break-word;'>$ mm^{2} $</td><td colspan="2">Bare silicon die (0.20 mm thick)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Mass of RHD2216 or RHD2132 Bare Die</td><td style='text-align: center; word-wrap: break-word;'>Mass of RHD2216 or RHD2132</td><td style='text-align: center; word-wrap: break-word;'>11</td><td style='text-align: center; word-wrap: break-word;'>mg</td><td colspan="2"></td></tr></table>

#### Measured Performance Characteristics

##### SAMPLING AMPLIFIERS WITH ON-CHIP ADC

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//cbea9953-cf94-4bbb-8c96-29769673c9ac/markdown_1/imgs/img_in_chart_box_179_234_1047_550.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A35Z%2F-1%2F%2F559dfd76665ff42f44feaf5c2909fcb0d407583bd8350d9cea4fd3d06565d372" alt="Image" width="70%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 1. Measurement of  $ \pm5.0 $ mV, 100 Hz triangle wave on amplifier channel 1 with ADC running at 30 kS/s per channel, showing large-signal linearity. Amplifier channel 2, also shown, is grounded, showing low noise and lack of crosstalk.</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//cbea9953-cf94-4bbb-8c96-29769673c9ac/markdown_1/imgs/img_in_chart_box_180_622_1046_931.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A35Z%2F-1%2F%2Febdb0a3377b74b1b41bfb57aa2466cc09477e5a8608fb7612601aef359e27b82" alt="Image" width="70%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 2. Measurement of ±350 µV, 100 Hz triangle wave on amplifier channel 1 with ADC running at 30 kS/s per channel, showing large-signal linearity. Amplifier channel 2, also shown, is grounded, showing low noise and lack of crosstalk.</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//cbea9953-cf94-4bbb-8c96-29769673c9ac/markdown_1/imgs/img_in_chart_box_179_1000_1043_1314.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A35Z%2F-1%2F%2Fb562a794fc50de2c57df00cac3a7c16e356f0926ab4289749d8b778001e13f6b" alt="Image" width="70%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 3. Measurement of  $ \pm50 $  $ \mu $V, 100 Hz triangle wave on amplifier channel 1 with ADC running at 30 kS/s per channel, showing low noise levels. Amplifier channel 2, also shown, is grounded, showing low noise and lack of crosstalk.</div> </div>


#### Measured Performance Characteristics

<div style="text-align: center;"><div style="text-align: center;">BIOPOTENTIALS MEASURED WITH RHD2000-SERIES AMPLIFIERS</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//cbea9953-cf94-4bbb-8c96-29769673c9ac/markdown_2/imgs/img_in_chart_box_179_234_1043_544.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A36Z%2F-1%2F%2Fc7bd8e7134c15eb609f0f2fbb7fde54128a929532435bceab76538e83dc8b382" alt="Image" width="70%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 4. EKG signal recorded with RHD2216 using three Ag/AgCl electrodes (in0+ and in0− on chest, 5 cm apart; ground on elbow). Amplifier was configured with f_L = 0.1 Hz, f_H = 100 Hz, and DSP high-pass filter set to 0.6 Hz. ADC sampling rate was 2 kS/s per channel.</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//cbea9953-cf94-4bbb-8c96-29769673c9ac/markdown_2/imgs/img_in_chart_box_179_638_1042_943.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A36Z%2F-1%2F%2F0e6639f5ed082375ed786e7c9e0ecdcaa6a7d5dceb74e7727ae3abbc3413bdad" alt="Image" width="70%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 5. EMG signal recorded with RHD2216 using three Ag/AgCl electrodes during bicep contractions (in0+ and in0− on bicep, 5 cm apart; ground on elbow). Amplifier was configured with f_L = 2.0 Hz, f_H = 1.0 kHz, and DSP high-pass filter set to 10 Hz. ADC sampling rate was 4 kS/s per channel.</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//cbea9953-cf94-4bbb-8c96-29769673c9ac/markdown_2/imgs/img_in_chart_box_179_1039_1043_1342.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A36Z%2F-1%2F%2F9dc76d2c387eab71b0327d2e1820108332885fc0c76beb555e640aa8433370f8" alt="Image" width="70%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 6. EMG signal recorded with RHD2216 with absmode = 1 using three Ag/AgCl electrodes during bicep contractions (in0+ and in0− on bicep, 5 cm apart; ground on elbow). Amplifier was configured with f_L = 2.0 Hz, f_H = 1.0 kHz, and DSP high-pass filter set to 10 Hz. ADC sampling rate was 4 kS/s per channel. Absolute value calculation is performed on the chip.</div> </div>


#### Measured Performance Characteristics

NEURAL SIGNALS MEASURED WITH RHD2000-SERIES AMPLIFIERS

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//9901eac2-9ef4-4189-b95a-cf0aca126abe/markdown_0/imgs/img_in_chart_box_175_234_1046_507.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A31Z%2F-1%2F%2F8ef106e8e34af09a47724173a56044b1a729dab8a72ce64f24fe08ac5b1ee5b2" alt="Image" width="71%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 7. Neural action potentials (spikes) and local field potentials (LFPs) recorded in SI/barrel cortex of a freely behaving mouse using RHD2132 and tetrodes constructed from 12 µm nichrome wire, gold plated to an approximate impedance of 300 kΩ at 1 kHz. Amplifier was configured with f_L = 1 Hz and f_H = 9.0 kHz, and DSP high-pass filter set to 1 Hz. ADC sampling rate was 30 kS/s per channel. (Data courtesy of Jakob Voigts at MIT, Brown University, and open-ephys.org.)</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//9901eac2-9ef4-4189-b95a-cf0aca126abe/markdown_0/imgs/img_in_chart_box_175_634_1048_910.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A31Z%2F-1%2F%2Ff060039fb65c40944761abc3951c2d5db73e11b7f046a9ff5878bb0f35a381ae" alt="Image" width="71%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 8. The neural data from Fig. 7 above, high-pass filtered at 300 Hz in software to remove LFPs and isolate spikes. This filtering also could have been performed using the on-chip DSP high-pass filter.</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//9901eac2-9ef4-4189-b95a-cf0aca126abe/markdown_0/imgs/img_in_chart_box_392_992_823_1320.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A31Z%2F-1%2F%2F4fe5e32233d425f03a1d9a81f2b55c62e6299ea4df59412356426eda7b74017e" alt="Image" width="35%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Figure 9. Time-aligned neural action potentials from the data shown above in Fig. 8. The time axis has been expanded to show the precise shape of each spike over a 1 ms window.</div> </div>


### RHD2000 Series Digital Electrophysiology Interface Chips

### Digital Signaling Modes

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//9901eac2-9ef4-4189-b95a-cf0aca126abe/markdown_1/imgs/img_in_chart_box_224_194_622_505.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A32Z%2F-1%2F%2Fc945cdb2861cc0f8b4203fa3fcfbc159d8fd308f39611f54157ba785e71de056" alt="Image" width="32%" /></div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//9901eac2-9ef4-4189-b95a-cf0aca126abe/markdown_1/imgs/img_in_chart_box_628_196_1005_504.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A32Z%2F-1%2F%2Fe0a66c7cef25fdf8f2382e8ef95bf01925c24b99b686538ebb0085003a1fc709" alt="Image" width="30%" /></div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//9901eac2-9ef4-4189-b95a-cf0aca126abe/markdown_1/imgs/img_in_chart_box_227_526_613_834.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A32Z%2F-1%2F%2Fad2a46e42e5029a22b8d59171b8df559423238a36d4106cb487ce6aca02b0ecf" alt="Image" width="31%" /></div>


The RHD2000 chips communicate over a standard digital Serial Peripheral Interface (SPI) bus. The bus protocol and data structures used are described in later sections. The voltage levels used to send digital signals over this bus can assume one of two forms: standard CMOS signaling or low-voltage differential signaling (LVDS). The above figure illustrates the differences between a digital value (e.g., MISO) transmitted using these two signaling methods.

##### Standard CMOS Signaling

Standard CMOS signaling (upper left) transmits a digital one or zero by switching the voltage on a single output wire between ground and  $ V_{DD} $. The current drawn from the power supply (lower left) is nearly zero until the output switches state; at this point, a burst of current is pulled from the power supply to charge or discharge the capacitance of the output wire. These bursts of supply current introduce high frequency noise to the on-chip power supply; this noise can adversely affect noise levels. For typical data streams containing similar numbers of ones and zeros, the dynamic power dissipation of a standard CMOS output driving a wire with capacitance  $ C_{wire} $ at R bits/s is

 $$ \begin{array}{r}{P=\frac{1}{2}C_{\mathrm{w i r e}}V_{\mathrm{D D}}^{2}R.}\end{array} $$ 

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//9901eac2-9ef4-4189-b95a-cf0aca126abe/markdown_1/imgs/img_in_chart_box_629_527_997_833.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A33Z%2F-1%2F%2F5c3c29d1a5578a9af8e4a47e4799903ce14d4a5e13a1fde7243a7a29b1084161" alt="Image" width="30%" /></div>


(The actual power dissipation will be slightly higher than this due to secondary effects like the momentary short-circuit current that leaks through CMOS circuits every time they switch state.)

If we operate an RHD2000 at the maximum sampling rate of 1.05 MS/s, the data rate R is 1.05 MHz × 16 bits = 16.8 Mbit/s. Typical coaxial cables have a capacitance of 100 pF/m. The power required to transmit 16.8 Mbit/s over a 2.0 m cable is approximately 18 mW.

Transmitting high-frequency data reliably over long wires is challenging due to the presence of reflections that occur when a propagating signal reaches the high-impedance input of a digital receiver. These reflections interfere with the transmitted signal and corrupt the data stream. The characteristic impedance  $ Z_{0} $ of a cable is given by

 $$ Z_{0}=\sqrt{L/C} $$ 

where L is the cable inductance per unit length and C is the cable capacitance per unit length. For most common cable geometries (e.g., coaxial, twisted pair, ribbon),  $ Z_{0} $ falls in the range of 50 – 200  $ \Omega $. To eliminate reflections, the cable must be terminated with a parallel resistance equal to  $ Z_{0} $.

# RHD2000 Series Digital Electrophysiology Interface Chips

Standard CMOS digital outputs lack the current sourcing capability to drive the high DC currents necessary to support  $ V_{DD} $-level signals (i.e., 3.3V) across such small resistances, so proper cable termination cannot be used in these cases. A series resistor with a value of  $ Z_{0} $ placed near a CMOS digital output can prevent multiple reflections from the high-impedance input at the far end of a cable by absorbing the first reflection, but this is an imperfect solution that fails with high data rates or long cables.

##### LVDS Signaling

LVDS signaling (upper right, previous page) uses a pair of wires (e.g., MISO+ and MISO−) to transmit each digital signal; the wires are terminated with a 100 Ω resistor tied between them near the LVDS receiver. The average voltage on the wire pair is held roughly at 1.25V, and a 3.5 mA current is forced through the wires in one direction or the other, creating a ±350 mV differential voltage across the terminating resistor to signal a digital one or zero.

LVDS signaling offers several advantages over standard CMOS signaling. First, the use of terminated wires drastically reduces reflections, maintaining high signal integrity on long wires and at high data rates. Second, the use of small differential voltages greatly reduces crosstalk to other nearby wires in a cable bundle, especially if twisted pairs are used. Electromagnetic interference and emissions are also minimized using LVDS signaling. Finally, the current drawn from the power supply of the LVDS transmitter is nearly constant (lower right, previous page). This constant current draw does not introduce noise to the on-chip power supply. Thus, LVDS signaling is far better suited for low-noise operation on a chip containing both analog and digital components.

The minimum power dissipation of an LVDS transmitter is given by  $ V_{DD}\cdot(3.5\ mA) = 11.6\ mW $ using a 3.3V power supply. At low frequencies and short wire lengths, standard CMOS signaling can operate at far lower power levels. However, as the calculations in the previous section demonstrate, LVDS can operate at lower power levels when data rates are high and wires are long.

Cables several meters in length can be used with LVDS signaling as long as the geometry of the cable is fairly consistent along its length. Twisted pairs are particularly good structures for LVDS signaling, and many standard cables contain multiple twisted pairs (e.g., USB, HDMI). The DC series resistance of the cable typically has no effect on the performance of the system as long as it is much less than the terminating resistance of 100  $ \Omega $. Signals propagate along standard cables at approximately two-thirds the speed of light, or 20 cm/s, so a five-meter cable will introduce a round-trip delay of around 50 ns. As long as the SPI controller accounts for these delays, long cables may be used to communicate with the RHD2000 chips reliably.

The LVDS inputs and outputs on the RHD2000 use industry-standard LVDS signal levels. Many commercially available FPGAs and microcontrollers have built-in LVDS I/O pins, and can be interfaced directly with the RHD2000. If a controller lacks LVDS I/O, a wide variety of commercially available LVDS-to-standard-CMOS driver and receiver interface chips may be used to translate signal levels (e.g., TI SN65LVDS, SN65LVDT, DS90LV, and DS90C lines; Fairchild FIN10xx line).

##### Selecting Signaling Modes on the RHD2000

If the LVDS_en pin on an RHD2000 is tied to GND, the SPI bus operates with standard CMOS signals, using a single wire for each digital signal. The digital input pins on the RHD2000 interpret any voltage below 0.7V as logic “low” and any voltage above 2.4V as logic “high”, so the chip can be interfaced with standard 2.5V, 3.0V, or 3.3V signals. Digital inputs to the RHD2000 should not go below -0.4V, and should never exceed 3.6V. Digital outputs from the RHD2000 chip are driven to ground for logic “low” and to  $ V_{DD} $ for logic “high”.

If the LVDS_en pin is tied to  $ V_{DD} $, the SPI bus operates in LVDS mode, where every signal in the SPI bus is represented by a differential voltage across a pair of wires (e.g., SCLK+ and SCLK-). The LVDS inputs on the RHD2000 expect a common-mode voltage near 1.25 V and differential signals near  $ \pm350 $ mV, but are fairly tolerant of moderate variations in these values. The LVDS inputs do not include on-chip termination, so a 100  $ \Omega $ resistor should be placed between each LVDS input signal pair near the chip. Connection diagrams on the following pages provide examples of termination schemes.

Enabling LVDS mode on the RHD2000 increases current consumption by approximately 5.7 mA. This includes the 3.5 mA of current driven through the MISO output as well as current to power the three on-chip LVDS receivers for CS, SCLK, and MOSI. (Commercial LVDS interface chips typically consume over 17 mA to perform the same functions as the RHD2000 LVDS I/O system.)

##### Increased Noise Levels with Standard CMOS Signaling

If standard CMOS signaling is used in combination with high ADC sampling rates, the amplifier noise levels on the RHD2000 will rise above its nominal value of 2.4 µV $ _{rms} $. Even if short wires are used, operating the ADC at 350 kS/s with standard CMOS signaling will increase amplifier noise by at least 10%. Operating the ADC at 1.05 MS/s with standard CMOS signaling will increase amplifier noise by at least 30%. Using long, high-capacitance wires will likely increase the amplifier noise level further. If low noise operation is essential, standard CMOS signaling is recommended only for ADC sampling rates of 175 kS/s or less (i.e., 10 kS/s/channel or less with 16 amplifiers; 5 kS/s/channel or less with 32 amplifiers).

### RHD2000 Series Digital Electrophysiology Interface Chips

### Typical Connection Diagram

STANDARD CMOS SPI INTERFACE (LVDS en = 0)

The diagram below shows a typical circuit schematic for a single RHD2132 chip interfaced to a controller that is located in close proximity and uses a standard CMOS four-wire SPI interface. In addition to the chip, only two SMD (surface mount device) capacitors are required for a complete biopotential recording front end.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//3371136c-d0b8-4c0f-a95f-6edbb4442fdf/markdown_0/imgs/img_in_image_box_217_314_1007_944.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A31Z%2F-1%2F%2Fef9dce01e903b9bf24a868c58a963419cb9b1b80342eae023152716a6ac35e25" alt="Image" width="64%" /></div>


Additional RHD2000 chips can be added using only one additional MISO wire per chip, provided that all chips receive the same commands in parallel, as shown below.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//3371136c-d0b8-4c0f-a95f-6edbb4442fdf/markdown_0/imgs/img_in_image_box_318_1042_908_1412.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A31Z%2F-1%2F%2F0e13bf83361546cf09b2067aa278d491fc8b32e3cc15866d5664124760393548" alt="Image" width="48%" /></div>


### RHD2000 Series Digital Electrophysiology Interface Chips

##### LVDS SPI INTERFACE (LVDS en = 1)

The diagram below shows a typical circuit schematic for a single RHD2132 chip interfaced to a controller over a long cable, using an SPI interface with low-voltage differential signaling and  $ 100\,\Omega $ termination resistors.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//3371136c-d0b8-4c0f-a95f-6edbb4442fdf/markdown_1/imgs/img_in_image_box_272_236_952_836.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A32Z%2F-1%2F%2Fc1f03dc2adec085630b9e4bdfca927bf62372d6787135b8891a81994e235ea9b" alt="Image" width="55%" /></div>


Additional RHD2000 chips can be added as shown below. Only one termination resistor should be used for each LVDS pair (assuming all RHD2000 chip will receive the same commands); this resistor should be located within 20 cm of the RHD2000 chips.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//3371136c-d0b8-4c0f-a95f-6edbb4442fdf/markdown_1/imgs/img_in_image_box_321_941_898_1412.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A32Z%2F-1%2F%2Ffb5ef08aaea947a7689f15688fb3d91075934a9a904b9999b708c4fadc960435" alt="Image" width="47%" /></div>


### RHD2000 Series Digital Electrophysiology Interface Chips

#### SPI Bus Signals

RHD2000 chips communicate using a standard SPI interface consisting of four signals: an active-low chip select ( $ \overline{CS} $); a serial data clock (SCLK) with a base value of zero; a “Master Out, Slave In” data line (MOSI) to receive commands from the master device; and a “Master In, Slave Out” data line (MISO) to send pipelined results from prior commands to the master device. The RHD2000 chip always functions as the SPI slave device. During each chip select cycle, 16-bit data words are transferred in each direction, MSB first. As shown below, the RHD2000 samples MOSI on the rising edge of SCLK. The master should sample MISO on the rising edge of SCLK. (The master device SPI interface should be configured with SPI options CPOL=0 and CPHA=0.) The RHD2000 ADC samples the selected analog signal on the falling edge of CS. The CS line must be pulsed high between every 16-bit data transfer, even when the command word does not request an analog-to-digital conversion.

<div style="text-align: center;"><div style="text-align: center;">Timing Diagram</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//3371136c-d0b8-4c0f-a95f-6edbb4442fdf/markdown_2/imgs/img_in_image_box_143_464_1078_786.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A33Z%2F-1%2F%2F0edb8a181c85e03c766427f2ecdf2582acd8abeff9a6a908794a173c9fad38fe" alt="Image" width="76%" /></div>


##### SPI BUS TIMING SPECIFICATIONS

<div style="text-align: center;"><div style="text-align: center;"> $ T_A = 25^\circ\text{C}, V_{DD} = 3.3\text{V} $ unless otherwise noted.</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>SYMBOL</td><td style='text-align: center; word-wrap: break-word;'>PARAMETER</td><td style='text-align: center; word-wrap: break-word;'>MIN</td><td style='text-align: center; word-wrap: break-word;'>MAX</td><td style='text-align: center; word-wrap: break-word;'>UNIT</td><td style='text-align: center; word-wrap: break-word;'>COMMENTS</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>tSCLK</td><td style='text-align: center; word-wrap: break-word;'>SCLK Period</td><td style='text-align: center; word-wrap: break-word;'>40</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>ns</td><td style='text-align: center; word-wrap: break-word;'>Maximum SCLK frequency is 25 MHz</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>tSCLKH</td><td style='text-align: center; word-wrap: break-word;'>SCLK Pulse Width High</td><td style='text-align: center; word-wrap: break-word;'>20</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>ns</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>tSCLKL</td><td style='text-align: center; word-wrap: break-word;'>SCLK Pulse Width Low</td><td style='text-align: center; word-wrap: break-word;'>20</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>ns</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>tCS1</td><td style='text-align: center; word-wrap: break-word;'>CS Low to SCLK High Setup</td><td style='text-align: center; word-wrap: break-word;'>20</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>ns</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>tCS2</td><td style='text-align: center; word-wrap: break-word;'>CS Low to CS High Setup</td><td style='text-align: center; word-wrap: break-word;'>20</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>ns</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>tCSOFF</td><td style='text-align: center; word-wrap: break-word;'>CS High Duration</td><td style='text-align: center; word-wrap: break-word;'>154</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>ns</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>tMOSI</td><td style='text-align: center; word-wrap: break-word;'>MOSI Data Valid to SCLK High Setup</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>ns</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>tMISO</td><td style='text-align: center; word-wrap: break-word;'>SCLK or CS Falling Edge to MISO Data Valid</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>12</td><td style='text-align: center; word-wrap: break-word;'>ns</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>tCYCLE</td><td style='text-align: center; word-wrap: break-word;'>Total Cycle Time Between ADC Samples</td><td style='text-align: center; word-wrap: break-word;'>950</td><td style='text-align: center; word-wrap: break-word;'></td><td style='text-align: center; word-wrap: break-word;'>ns</td><td style='text-align: center; word-wrap: break-word;'>Maximum sample rate is 1.05 MS/s, or 30 kS/s per channel for 35 multiplexed channels.</td></tr></table>

### RHD2000 Series Digital Electrophysiology Interface Chips

#### SPI Command Words

Each RHD2000 chip responds to five basic commands: perform an analog-to-digital conversion on a particular signal; run an ADC self-calibration routine; clear ADC calibration; write to a RAM register; or read from a RAM or ROM register. Each chip contains 18 eight-bit RAM registers that configure various aspects of chip behavior and several eight-bit ROM registers that store basic properties of the chip.

The RHD2000 uses a pipelined communication protocol; each command sent over the MOSI line generates a 16-bit result that is transmitted over the MISO line two commands later. Communication with the chip is illustrated in the following example diagram:

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//5fac5938-ffac-406a-a99e-436b745f52a1/markdown_0/imgs/img_in_image_box_145_359_1081_642.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A30Z%2F-1%2F%2Ff695d76d82c9d271adf103b5f8635f7f6fd82d59311ef90327a047ddc145a1b3" alt="Image" width="76%" /></div>


After receiving a CONVERT(C) command, the on-chip ADC samples channel C on the falling edge of the next  $ \overline{CS} $ pulse. The analog-to-digital conversion is performed during the next 16 SCLK cycles, and the result is relayed to the master over the MISO line during the following 16 SCLK cycles.

The RHD2000 commands are described by the following bit patterns:

<div style="text-align: center;"><div style="text-align: center;">Command: CONVERT(C) – Run analog-to-digital conversion on channel C</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>MSB 15</td><td style='text-align: center; word-wrap: break-word;'>14</td><td style='text-align: center; word-wrap: break-word;'>13</td><td style='text-align: center; word-wrap: break-word;'>12</td><td style='text-align: center; word-wrap: break-word;'>11</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'>9</td><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>LSB 0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>C[5]</td><td style='text-align: center; word-wrap: break-word;'>C[4]</td><td style='text-align: center; word-wrap: break-word;'>C[3]</td><td style='text-align: center; word-wrap: break-word;'>C[2]</td><td style='text-align: center; word-wrap: break-word;'>C[1]</td><td style='text-align: center; word-wrap: break-word;'>C[0]</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>H</td></tr></table>

<div style="text-align: center;"><div style="text-align: center;">Result:</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>MSB</td><td style='text-align: center; word-wrap: break-word;'>15</td><td style='text-align: center; word-wrap: break-word;'>14</td><td style='text-align: center; word-wrap: break-word;'>13</td><td style='text-align: center; word-wrap: break-word;'>12</td><td style='text-align: center; word-wrap: break-word;'>11</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'>9</td><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>LSB 0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>A[15]</td><td style='text-align: center; word-wrap: break-word;'>A[14]</td><td style='text-align: center; word-wrap: break-word;'>A[13]</td><td style='text-align: center; word-wrap: break-word;'>A[12]</td><td style='text-align: center; word-wrap: break-word;'>A[11]</td><td style='text-align: center; word-wrap: break-word;'>A[10]</td><td style='text-align: center; word-wrap: break-word;'>A[9]</td><td style='text-align: center; word-wrap: break-word;'>A[8]</td><td style='text-align: center; word-wrap: break-word;'>A[7]</td><td style='text-align: center; word-wrap: break-word;'>A[6]</td><td style='text-align: center; word-wrap: break-word;'>A[5]</td><td style='text-align: center; word-wrap: break-word;'>A[4]</td><td style='text-align: center; word-wrap: break-word;'>A[3]</td><td style='text-align: center; word-wrap: break-word;'>A[2]</td><td style='text-align: center; word-wrap: break-word;'>A[1]</td><td style='text-align: center; word-wrap: break-word;'>A[0]</td><td style='text-align: center; word-wrap: break-word;'></td></tr></table>

##### Comments:

The CONVERT(C) command executes an analog-to-digital conversion of analog channel C. Channels 0-31 correspond to the 32 biopotential amplifiers sharing the chip with the ADC. (Only channels 0-15 are active in the RHD2216.) A subset of channels 32-62 are used for auxiliary sensors on and off the chip (see later sections). The conversion result A is sent back to the master (MSB first) two commands later, as shown in the figure above.

A special case of the CONVERT command with C = 63 can be used to cycle through successive amplifier channels. The CONVERT(63) command automatically increments the multiplexer to the next amplifier channel. After reaching the end of the amplifier array, the multiplexer rolls back to channel 0. (Note: The state of the chip is undefined at power-up, so at least one CONVERT(0) command should be sent before executing this variant of the command.)

If the LSB (bit H) of a CONVERT(C) command is set to 1 when DSP offset removal is enabled (see "DSP High-Pass Filter for Offset Removal" section), then the output of the digital high-pass filter associated with amplifier channel C is reset to zero. This can be used to rapidly recover from a large transient and settle to baseline.

### RHD2000 Series Digital Electrophysiology Interface Chips

##### Command: CALIBRATE – Initiate ADC self-calibration routine



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>MSB 15</td><td style='text-align: center; word-wrap: break-word;'>14</td><td style='text-align: center; word-wrap: break-word;'>13</td><td style='text-align: center; word-wrap: break-word;'>12</td><td style='text-align: center; word-wrap: break-word;'>11</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'>9</td><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>LSB 0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr></table>

## Result:



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>MSB</td><td style='text-align: center; word-wrap: break-word;'>15</td><td style='text-align: center; word-wrap: break-word;'>14</td><td style='text-align: center; word-wrap: break-word;'>13</td><td style='text-align: center; word-wrap: break-word;'>12</td><td style='text-align: center; word-wrap: break-word;'>11</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'>9</td><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>LSB 0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>*</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr></table>

##### Comments:

The CALIBRATE command initiates an ADC self-calibration routine that should be performed after chip power-up and register configuration. Self-calibration takes many clock cycles to execute; since the ADC clock is derived solely from SCLK, nine "dummy" commands must be sent after a CALIBRATE command (along with the usual SCLK and CS pulses) to generate the necessary clock cycles. The nine commands following a CALIBRATE command are not executed by the RHD2000; the chip ignores other operations until calibration is complete. The CALIBRATE should only be sent once to initiate a calibration sequence; resending this command before calibration is complete will restart calibration from the beginning.

During the entire calibration cycle, the results returned by the RHD2000 consist of all zeros except for the MSB. The MSB will be zero if two's complement mode is enabled (see Register 4 description below); otherwise it will be one.

##### Command: CLEAR – Clear ADC calibration



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>MSB</td><td style='text-align: center; word-wrap: break-word;'>14</td><td style='text-align: center; word-wrap: break-word;'>13</td><td style='text-align: center; word-wrap: break-word;'>12</td><td style='text-align: center; word-wrap: break-word;'>11</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'>9</td><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>LSB 0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr></table>

## Result:



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>MSB</td><td style='text-align: center; word-wrap: break-word;'>15</td><td style='text-align: center; word-wrap: break-word;'>14</td><td style='text-align: center; word-wrap: break-word;'>13</td><td style='text-align: center; word-wrap: break-word;'>12</td><td style='text-align: center; word-wrap: break-word;'>11</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'>9</td><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>LSB 0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>*</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr></table>

##### Comments:

The CLEAR command clears the on-chip calibration parameters acquired by running the CALIBRATE command described above. In the normal operation of the RHD2000, it is not necessary to execute this command.

The result returned by the RHD2000 consists of all zeros except for the MSB. The MSB will be zero if two's complement mode is enabled (see Register 4 description below); otherwise it will be one.

### RHD2000 Series Digital Electrophysiology Interface Chips

##### Command: WRITE(R,D) – Write data D to register R



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>MSB</td><td style='text-align: center; word-wrap: break-word;'>14</td><td style='text-align: center; word-wrap: break-word;'>13</td><td style='text-align: center; word-wrap: break-word;'>12</td><td style='text-align: center; word-wrap: break-word;'>11</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'>9</td><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>LSB 0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>R[5]</td><td style='text-align: center; word-wrap: break-word;'>R[4]</td><td style='text-align: center; word-wrap: break-word;'>R[3]</td><td style='text-align: center; word-wrap: break-word;'>R[2]</td><td style='text-align: center; word-wrap: break-word;'>R[1]</td><td style='text-align: center; word-wrap: break-word;'>R[0]</td><td style='text-align: center; word-wrap: break-word;'>D[7]</td><td style='text-align: center; word-wrap: break-word;'>D[6]</td><td style='text-align: center; word-wrap: break-word;'>D[5]</td><td style='text-align: center; word-wrap: break-word;'>D[4]</td><td style='text-align: center; word-wrap: break-word;'>D[3]</td><td style='text-align: center; word-wrap: break-word;'>D[2]</td><td style='text-align: center; word-wrap: break-word;'>D[1]</td><td style='text-align: center; word-wrap: break-word;'>D[0]</td></tr></table>

## Result:



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>MSB 15</td><td style='text-align: center; word-wrap: break-word;'>14</td><td style='text-align: center; word-wrap: break-word;'>13</td><td style='text-align: center; word-wrap: break-word;'>12</td><td style='text-align: center; word-wrap: break-word;'>11</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'>9</td><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>LSB 0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>D[7]</td><td style='text-align: center; word-wrap: break-word;'>D[6]</td><td style='text-align: center; word-wrap: break-word;'>D[5]</td><td style='text-align: center; word-wrap: break-word;'>D[4]</td><td style='text-align: center; word-wrap: break-word;'>D[3]</td><td style='text-align: center; word-wrap: break-word;'>D[2]</td><td style='text-align: center; word-wrap: break-word;'>D[1]</td><td style='text-align: center; word-wrap: break-word;'>D[0]</td></tr></table>

##### Comments:

The WRITE(R,D) command writes an eight-bit data byte D to chip register R. The data byte D is echoed back to the master in the lower byte of the result so that correct reception of the data byte can be confirmed. The upper byte consists of all ones.

Any attempt to write to a read-only register (or non-existent register) will produce the same result, but in this case D will not be written to the register.

##### Command: READ(R) – Read contents of register R



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>MSB</td><td rowspan="2">14</td><td rowspan="2">13</td><td rowspan="2">12</td><td rowspan="2">11</td><td rowspan="2">10</td><td rowspan="2">9</td><td rowspan="2">8</td><td rowspan="2">7</td><td rowspan="2">6</td><td rowspan="2">5</td><td rowspan="2">4</td><td rowspan="2">3</td><td rowspan="2">2</td><td rowspan="2">1</td><td style='text-align: center; word-wrap: break-word;'>LSB</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>15</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>R[5]</td><td style='text-align: center; word-wrap: break-word;'>R[4]</td><td style='text-align: center; word-wrap: break-word;'>R[3]</td><td style='text-align: center; word-wrap: break-word;'>R[2]</td><td style='text-align: center; word-wrap: break-word;'>R[1]</td><td style='text-align: center; word-wrap: break-word;'>R[0]</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr></table>

## Result:



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>MSB 15</td><td style='text-align: center; word-wrap: break-word;'>14</td><td style='text-align: center; word-wrap: break-word;'>13</td><td style='text-align: center; word-wrap: break-word;'>12</td><td style='text-align: center; word-wrap: break-word;'>11</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'>9</td><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>LSB 0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>D[7]</td><td style='text-align: center; word-wrap: break-word;'>D[6]</td><td style='text-align: center; word-wrap: break-word;'>D[5]</td><td style='text-align: center; word-wrap: break-word;'>D[4]</td><td style='text-align: center; word-wrap: break-word;'>D[3]</td><td style='text-align: center; word-wrap: break-word;'>D[2]</td><td style='text-align: center; word-wrap: break-word;'>D[1]</td><td style='text-align: center; word-wrap: break-word;'>D[0]</td></tr></table>

##### Comments:

The READ(R) command reads the contents of chip register R. The data byte D is sent to the master in the lower byte of the result. The upper byte consists of all zeros.

##### Unknown Commands:

If an invalid command is sent (i.e., any command beginning with '01' that does not correspond to ADC calibration commands), the results returned by the chip will consist of all zeros except for the MSB. The MSB will be zero if two's complement mode is enabled (see Register 4 description below); otherwise it will be one.

# RHD2000 Series Digital Electrophysiology Interface Chips

#### On-Chip Registers

Each RHD2000 chip is capable of addressing up to 64 eight-bit registers, in any combination of writable (RAM) registers and read-only (ROM) registers. Upon power-up, all RAM registers contain indeterminate data and should be promptly configured by the SPI master device. Initialization of registers should be completed at least 100  $ \mu $s before ADC calibration as some registers set parameters that optimize ADC operation.

Individual bits in a register can be changed only by rewriting the entire eight-bit contents. Therefore, it is recommended that the SPI master device maintain a copy of RHD2000 register contents in its memory so bitwise operations can be performed there before writing the updated byte to the chip using a WRITE command on the SPI bus.

The RAM registers present in each RHD2132 and RHD2216 are described below. The detailed functions of some programmable variables are described later in the datasheet. Note: All multi-bit variables have their most significant bits (MSBs) on the left in the diagrams below, towards the direction of the register MSB D[7]. Bits marked X have no function but should be set to zero for compatibility with any future chip versions.

<div style="text-align: center;"><div style="text-align: center;">Register 0: ADC Configuration and Amplifier Fast Settle</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>bit</td><td style='text-align: center; word-wrap: break-word;'>D[7]</td><td style='text-align: center; word-wrap: break-word;'>D[6]</td><td style='text-align: center; word-wrap: break-word;'>D[5]</td><td style='text-align: center; word-wrap: break-word;'>D[4]</td><td style='text-align: center; word-wrap: break-word;'>D[3]</td><td style='text-align: center; word-wrap: break-word;'>D[2]</td><td style='text-align: center; word-wrap: break-word;'>D[1]</td><td style='text-align: center; word-wrap: break-word;'>D[0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Register 0</td><td colspan="2">ADC reference BW [1:0]</td><td style='text-align: center; word-wrap: break-word;'>amp fast settle</td><td style='text-align: center; word-wrap: break-word;'>amp Vref enable</td><td colspan="2">ADC comparator bias [1:0]</td><td colspan="2">ADC comparator select [1:0]</td></tr></table>

ADC reference BW [1:0]: This variable configures the bandwidth of an internal ADC reference generator feedback circuit. This variable should always be set to 3.

amp fast settle: Setting this bit to one closes a switch in each amplifier that drives its analog output to the baseline "zero" level. This can be used to quickly recover from large transient events that may drive the amplifiers to their rails. The switch should be closed for a certain amount of time to settle the amplifiers (see "Fast Settle Function" section for details) and then this register should be reset to zero to resume normal amplifier operation.

amp Vref enable: In normal operation, this bit should be set to one to power up voltage references used by the biopotential amplifiers. This bit can be set to zero to reduce power supply current consumption by 180  $ \mu $A when the amplifiers will not be used for an extended period of time. After setting this bit to one, at least 100  $ \mu $s must elapse before ADC samples are valid, or before ADC calibration is executed.

ADC comparator bias [1:0]: This variable configures the bias current of the ADC comparator. This variable should always be set to 3 for normal operation and ADC calibration. This variable can be set to zero to reduce power supply current consumption by 80  $ \mu $A when the ADC will not be used for an extended period of time.

ADC comparator select [1:0]: This variable selects between four different comparators that can be used by the ADC. This variable should always be set to 2.

<div style="text-align: center;"><div style="text-align: center;">Register 1: Supply Sensor and ADC Buffer Bias Current</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>bit</td><td style='text-align: center; word-wrap: break-word;'>D[7]</td><td style='text-align: center; word-wrap: break-word;'>D[6]</td><td style='text-align: center; word-wrap: break-word;'>D[5]</td><td style='text-align: center; word-wrap: break-word;'>D[4]</td><td style='text-align: center; word-wrap: break-word;'>D[3]</td><td style='text-align: center; word-wrap: break-word;'>D[2]</td><td style='text-align: center; word-wrap: break-word;'>D[1]</td><td style='text-align: center; word-wrap: break-word;'>D[0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Register 1</td><td style='text-align: center; word-wrap: break-word;'>X</td><td style='text-align: center; word-wrap: break-word;'>VDD sense enable</td><td colspan="6">ADC buffer bias [5:0]</td></tr></table>

VDD sense enable: Setting this bit to one enables the on-chip supply voltage sensor, whose output may be sampled by the ADC on channel 48 (see “Supply Voltage Sensor” section for details). If the supply voltage is not sampled, this bit can be set to zero to reduce current consumption by 10  $ \mu $A.

ADC buffer bias [5:0]: This variable configures the bias current of an internal reference buffer in the ADC. The optimum value for this variable is a function of ADC sampling rate and is listed in a table in the “Analog-to-Digital Converter” section later in the datasheet.

### RHD2000 Series Digital Electrophysiology Interface Chips

<div style="text-align: center;"><div style="text-align: center;">Register 2: MUX Bias Current</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>bit</td><td style='text-align: center; word-wrap: break-word;'>D[7]</td><td style='text-align: center; word-wrap: break-word;'>D[6]</td><td style='text-align: center; word-wrap: break-word;'>D[5]</td><td style='text-align: center; word-wrap: break-word;'>D[4]</td><td style='text-align: center; word-wrap: break-word;'>D[3]</td><td style='text-align: center; word-wrap: break-word;'>D[2]</td><td style='text-align: center; word-wrap: break-word;'>D[1]</td><td style='text-align: center; word-wrap: break-word;'>D[0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Register 2</td><td style='text-align: center; word-wrap: break-word;'>X</td><td style='text-align: center; word-wrap: break-word;'>X</td><td colspan="6">MUX bias [5:0]</td></tr></table>

MUX bias [5:0]: This variable configures the bias current of the MUX that routes the selected analog signal to the ADC input. The optimum value for this variable is a function of ADC sampling rate and is listed in a table in the “Analog-to-Digital Converter” section later in the datasheet.

<div style="text-align: center;"><div style="text-align: center;">Register 3: MUX Load, Temperature Sensor, and Auxiliary Digital Output</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>bit</td><td style='text-align: center; word-wrap: break-word;'>D[7]</td><td style='text-align: center; word-wrap: break-word;'>D[6]</td><td style='text-align: center; word-wrap: break-word;'>D[5]</td><td style='text-align: center; word-wrap: break-word;'>D[4]</td><td style='text-align: center; word-wrap: break-word;'>D[3]</td><td style='text-align: center; word-wrap: break-word;'>D[2]</td><td style='text-align: center; word-wrap: break-word;'>D[1]</td><td style='text-align: center; word-wrap: break-word;'>D[0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Register 3</td><td colspan="3">MUX load [2:0]</td><td style='text-align: center; word-wrap: break-word;'>tempS2</td><td style='text-align: center; word-wrap: break-word;'>tempS1</td><td style='text-align: center; word-wrap: break-word;'>tempen</td><td style='text-align: center; word-wrap: break-word;'>digout HiZ</td><td style='text-align: center; word-wrap: break-word;'>digout</td></tr></table>

MUX load [2:0]: This variable configures the total capacitance at the input of the ADC. This variable should always be set to 0.

tempS1 and tempS2: These bits control switches in the on-chip temperature sensor, whose output may be sampled by the ADC on channel 49. The detailed operation of the temperature sensor is described in the "Temperature Sensor" section later in the datasheet. When the temperature sensor is not in use, these bits should each be set to zero to save power.

tempen: Setting this bit to one enables the on-chip temperature sensor. Current consumption may be reduced by approximately 70  $ \mu $A by setting this bit to zero to disable the sensor.

digout HiZ: The RHD2000 chips have an auxiliary digital output pin auxout that may be used to activate off-chip circuitry (e.g., MOSFET switches, LEDs, stimulation circuits). Setting this bit to one puts the digital output into high impedance (HiZ) mode.

digout: This bit is driven out of the auxiliary CMOS digital output pin auxout, provided that the digout HiZ bit is set to zero. See the "Auxiliary Digital Output" section for details.

<div style="text-align: center;"><div style="text-align: center;">Register 4: ADC Output Format and DSP Offset Removal</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>bit</td><td style='text-align: center; word-wrap: break-word;'>D[7]</td><td style='text-align: center; word-wrap: break-word;'>D[6]</td><td style='text-align: center; word-wrap: break-word;'>D[5]</td><td style='text-align: center; word-wrap: break-word;'>D[4]</td><td style='text-align: center; word-wrap: break-word;'>D[3]</td><td style='text-align: center; word-wrap: break-word;'>D[2]</td><td style='text-align: center; word-wrap: break-word;'>D[1]</td><td style='text-align: center; word-wrap: break-word;'>D[0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Register 4</td><td style='text-align: center; word-wrap: break-word;'>weak MISO</td><td style='text-align: center; word-wrap: break-word;'>twoscomp</td><td style='text-align: center; word-wrap: break-word;'>absmode</td><td style='text-align: center; word-wrap: break-word;'>DSPen</td><td colspan="4">DSP cutoff freq [3:0]</td></tr></table>

weak MISO: If this bit is set to zero, the MISO line goes to high impedance mode (HiZ) when CS is pulled high, allowing multiple chips to share the same MISO line so long as only one of their chip select lines is activated at any time. If only one RHD2000 chip will be using a MISO line, this bit may be set to one, and when CS is pulled high the MISO line will be driven weakly by the chip. This can prevent the line from drifting to indeterminate values between logic high and logic low.

twoscomp: If this bit is set to one, amplifier conversions from the ADC are reported using a "signed" two's complement representation where the amplifier baseline is reported as zero and values below baseline are reported as negative numbers. If this bit is set to zero, amplifier conversions from the ADC are reported using "unsigned" offset binary notation where the baseline level is represented as 100000000000000. ADC conversions from non-amplifier channels (i.e., C > 31) are always reported as unsigned binary numbers.

absmode: Setting this bit to one passes all amplifier ADC conversions through an absolute value function. This is equivalent to performing full-wave rectification on the signals, and may be useful for implementing symmetric positive/negative thresholds or envelope estimation algorithms. This bit has no effect on ADC conversions from non-amplifier channels (i.e., C > 31). See the "Absolute Value Mode" section for more information.

DSPen: When this bit is set to one, the RHD2000 performs digital signal processing (DSP) offset removal from all 32 amplifier channels using a first-order high-pass IIR filter. See the “DSP High-Pass Filter for Offset Removal” section for details.

DSP cutoff freq [3:0]: This variable sets the cutoff frequency of the DSP filter used to for offset removal. See the “DSP High-Pass Filter for Offset Removal” section for details.

### RHD2000 Series Digital Electrophysiology Interface Chips

<div style="text-align: center;"><div style="text-align: center;">Register 5: Impedance Check Control</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>bit</td><td style='text-align: center; word-wrap: break-word;'>D[7]</td><td style='text-align: center; word-wrap: break-word;'>D[6]</td><td style='text-align: center; word-wrap: break-word;'>D[5]</td><td style='text-align: center; word-wrap: break-word;'>D[4]</td><td style='text-align: center; word-wrap: break-word;'>D[3]</td><td style='text-align: center; word-wrap: break-word;'>D[2]</td><td style='text-align: center; word-wrap: break-word;'>D[1]</td><td style='text-align: center; word-wrap: break-word;'>D[0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Register 5</td><td style='text-align: center; word-wrap: break-word;'>X</td><td style='text-align: center; word-wrap: break-word;'>ZcheckDAC power</td><td style='text-align: center; word-wrap: break-word;'>Zcheck load</td><td colspan="2">Zcheck scale [1:0]</td><td style='text-align: center; word-wrap: break-word;'>Zcheckconn all</td><td style='text-align: center; word-wrap: break-word;'>Zchecksel pol</td><td style='text-align: center; word-wrap: break-word;'>Zcheck en</td></tr></table>

Zcheck DAC power: Setting this bit to one activates the on-chip digital-to-analog converter (DAC) used to generate waveforms for electrode impedance measurement. If impedance testing is not being performed, this bit can be set to zero to reduce current consumption by 120  $ \mu $A. See the “On-Chip AC Current Waveform Generator” section for more information.

Zcheck load: Setting this bit to one adds a capacitor load to the impedance checking network. This mode is only used for chip testing at Intan Technologies. This bit should always be set to zero for normal operation.

Zcheck scale [1:0]: This variable selects the series capacitor used to convert the voltage waveform generated by the on-chip DAC into an AC current waveform that stimulates a selected electrode for impedance testing: 00 = 0.1 pF; 01 = 1.0 pF; 11 = 10 pF. See the “On-Chip AC Current Waveform Generator” section for more information.

Zcheck conn all: Setting this bit to one connects all electrodes together to the elec_test input pin. This is only used for applying DC voltages to electrolyte electrodes. In normal operation this bit should be set to zero. See the "Electrode Activation" section for details.

Zcheck sel pol: This bit is only used on the RHD2216 where the biopotential amplifiers have separate positive and negative inputs (instead of a reference input common to all amplifiers). Setting this bit to zero selects impedance testing of the positive input of the selected amplifier. Setting the bit to one test the negative input. See the "Electrode Impedance Test" section for details.

Zcheck en: Setting this bit to one activates impedance testing mode, and connects the on-chip waveform generator (and pin elec_test) to the amplifier selected by the Zcheck select variable in Register 7. See the "Electrode Impedance Test" section for details.

<div style="text-align: center;"><div style="text-align: center;">Register 6: Impedance Check DAC</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>bit</td><td style='text-align: center; word-wrap: break-word;'>D[7]</td><td style='text-align: center; word-wrap: break-word;'>D[6]</td><td style='text-align: center; word-wrap: break-word;'>D[5]</td><td style='text-align: center; word-wrap: break-word;'>D[4]</td><td style='text-align: center; word-wrap: break-word;'>D[3]</td><td style='text-align: center; word-wrap: break-word;'>D[2]</td><td style='text-align: center; word-wrap: break-word;'>D[1]</td><td style='text-align: center; word-wrap: break-word;'>D[0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Register 6</td><td colspan="8">Zcheck DAC [7:0]</td></tr></table>

Zcheck DAC [7:0]: This variable sets the output voltage of an 8-bit DAC used to generate waveforms for impedance checking. This variable must be updated at regular intervals to create the desired waveform. Note that this DAC must be enabled by setting Zcheck DAC power in Register 5. If impedance testing is not in progress, the value of this register should remain unchanged to minimize noise (although writing the same value to the register is acceptable). See the "On-Chip AC Current Waveform Generator" section for more information.

<div style="text-align: center;"><div style="text-align: center;">Register 7: Impedance Check Amplifier Select</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>bit</td><td style='text-align: center; word-wrap: break-word;'>D[7]</td><td style='text-align: center; word-wrap: break-word;'>D[6]</td><td style='text-align: center; word-wrap: break-word;'>D[5]</td><td style='text-align: center; word-wrap: break-word;'>D[4]</td><td style='text-align: center; word-wrap: break-word;'>D[3]</td><td style='text-align: center; word-wrap: break-word;'>D[2]</td><td style='text-align: center; word-wrap: break-word;'>D[1]</td><td style='text-align: center; word-wrap: break-word;'>D[0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Register 7</td><td style='text-align: center; word-wrap: break-word;'>X</td><td style='text-align: center; word-wrap: break-word;'>X</td><td colspan="6">Zcheck select [5:0]</td></tr></table>

Zcheck select [5:0]: This variable selects the amplifier whose electrode will be connected to the on-chip impedance testing circuitry if Zcheck en is set to one. In 16- and 32-amplifier chips, the MSB of this six-bit register is ignored. See the “Electrode Impedance Test” section for details.

### RHD2000 Series Digital Electrophysiology Interface Chips

<div style="text-align: center;"><div style="text-align: center;">Registers 8-13: On-Chip Amplifier Bandwidth Select</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>bit</td><td style='text-align: center; word-wrap: break-word;'>D[7]</td><td style='text-align: center; word-wrap: break-word;'>D[6]</td><td style='text-align: center; word-wrap: break-word;'>D[5]</td><td style='text-align: center; word-wrap: break-word;'>D[4]</td><td style='text-align: center; word-wrap: break-word;'>D[3]</td><td style='text-align: center; word-wrap: break-word;'>D[2]</td><td style='text-align: center; word-wrap: break-word;'>D[1]</td><td style='text-align: center; word-wrap: break-word;'>D[0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Register 8</td><td style='text-align: center; word-wrap: break-word;'>offchip\nRH1</td><td style='text-align: center; word-wrap: break-word;'>X</td><td colspan="6">RH1 DAC1 [5:0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Register 9</td><td style='text-align: center; word-wrap: break-word;'>ADC aux1\nen</td><td style='text-align: center; word-wrap: break-word;'>X</td><td style='text-align: center; word-wrap: break-word;'>X</td><td colspan="5">RH1 DAC2 [4:0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Register 10</td><td style='text-align: center; word-wrap: break-word;'>offchip\nRH2</td><td style='text-align: center; word-wrap: break-word;'>X</td><td colspan="6">RH2 DAC1 [5:0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Register 11</td><td style='text-align: center; word-wrap: break-word;'>ADC aux2\nen</td><td style='text-align: center; word-wrap: break-word;'>X</td><td style='text-align: center; word-wrap: break-word;'>X</td><td colspan="5">RH2 DAC2 [4:0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Register 12</td><td style='text-align: center; word-wrap: break-word;'>offchip\nRL</td><td colspan="7">RL DAC1 [6:0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Register 13</td><td style='text-align: center; word-wrap: break-word;'>ADC aux3\nen</td><td style='text-align: center; word-wrap: break-word;'>RL DAC3</td><td colspan="6">RL DAC2 [5:0]</td></tr></table>

offchip RH1, offchipRH2, and offchip RL: Setting these bits to one switches from using on-chip programmable resistors for setting amplifier upper and lower bandwidths to using external resistors  $ R_{H1} $,  $ R_{H2} $, and  $ R_{L} $ (connected to pins auxin1, auxin2, and/or auxin3) to set amplifier bandwidth. Tables later in the datasheet provide appropriate values for bandwidth-setting resistors.

RH1 DAC1 [5:0], RH1 DAC2 [4:0], RH2 DAC1 [5:0], and RH2 DAC2 [4:0]: These variables set the upper cutoff frequency of the biopotential amplifiers. A table later in the datasheet provides appropriate register values for setting the upper cutoff frequency in the range of 100 Hz to 20 kHz.

RL DAC1 [6:0], RL DAC2 [5:0], and RL DAC3: These variables set the lower cutoff frequency of the biopotential amplifiers. A table later in the datasheet provides appropriate register values for setting the lower cutoff frequency in the range of 0.1 Hz to 500 Hz.

ADC aux1 en, ADC aux2 en, and ADC aux3 en: Setting these bits to one when on-chip bandwidth resistors are selected activates buffers that allow the pins auxin1, auxin2, and auxin3 to be used as auxiliary ADC inputs. These auxiliary ADC inputs have a range of 0.10V to 2.45V, and correspond to channels 32, 33, and 34. See the "Auxiliary ADC Inputs" section for more information.

<div style="text-align: center;"><div style="text-align: center;">Registers 14-17: Individual Amplifier Power</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>bit</td><td style='text-align: center; word-wrap: break-word;'>D[7]</td><td style='text-align: center; word-wrap: break-word;'>D[6]</td><td style='text-align: center; word-wrap: break-word;'>D[5]</td><td style='text-align: center; word-wrap: break-word;'>D[4]</td><td style='text-align: center; word-wrap: break-word;'>D[3]</td><td style='text-align: center; word-wrap: break-word;'>D[2]</td><td style='text-align: center; word-wrap: break-word;'>D[1]</td><td style='text-align: center; word-wrap: break-word;'>D[0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Register 14</td><td style='text-align: center; word-wrap: break-word;'>apwr[7]</td><td style='text-align: center; word-wrap: break-word;'>apwr[6]</td><td style='text-align: center; word-wrap: break-word;'>apwr[5]</td><td style='text-align: center; word-wrap: break-word;'>apwr[4]</td><td style='text-align: center; word-wrap: break-word;'>apwr[3]</td><td style='text-align: center; word-wrap: break-word;'>apwr[2]</td><td style='text-align: center; word-wrap: break-word;'>apwr[1]</td><td style='text-align: center; word-wrap: break-word;'>apwr[0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Register 15</td><td style='text-align: center; word-wrap: break-word;'>apwr[15]</td><td style='text-align: center; word-wrap: break-word;'>apwr[14]</td><td style='text-align: center; word-wrap: break-word;'>apwr[13]</td><td style='text-align: center; word-wrap: break-word;'>apwr[12]</td><td style='text-align: center; word-wrap: break-word;'>apwr[11]</td><td style='text-align: center; word-wrap: break-word;'>apwr[10]</td><td style='text-align: center; word-wrap: break-word;'>apwr[9]</td><td style='text-align: center; word-wrap: break-word;'>apwr[8]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Register 16</td><td style='text-align: center; word-wrap: break-word;'>apwr[23]</td><td style='text-align: center; word-wrap: break-word;'>apwr[22]</td><td style='text-align: center; word-wrap: break-word;'>apwr[21]</td><td style='text-align: center; word-wrap: break-word;'>apwr[20]</td><td style='text-align: center; word-wrap: break-word;'>apwr[19]</td><td style='text-align: center; word-wrap: break-word;'>apwr[18]</td><td style='text-align: center; word-wrap: break-word;'>apwr[17]</td><td style='text-align: center; word-wrap: break-word;'>apwr[16]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Register 17</td><td style='text-align: center; word-wrap: break-word;'>apwr[31]</td><td style='text-align: center; word-wrap: break-word;'>apwr[30]</td><td style='text-align: center; word-wrap: break-word;'>apwr[29]</td><td style='text-align: center; word-wrap: break-word;'>apwr[28]</td><td style='text-align: center; word-wrap: break-word;'>apwr[27]</td><td style='text-align: center; word-wrap: break-word;'>apwr[26]</td><td style='text-align: center; word-wrap: break-word;'>apwr[25]</td><td style='text-align: center; word-wrap: break-word;'>apwr[24]</td></tr></table>

<div style="text-align: center;"><div style="text-align: center;">apwr [31:0]: Setting these bits to zero powers down individual biopotential amplifiers, saving power if there are channels that don't need to be observed. Each amplifier consumes power in proportion to its upper cutoff frequency. Current consumption is approximately 7.6 µA/kHz per amplifier. Under normal operation, these bits should be set to one.</div> </div>


### RHD2000 Series Digital Electrophysiology Interface Chips

#### On-Chip Read-Only Registers

Each RHD2000 chip contains the following ROM registers that provide information on the identity and capabilities of the particular chip.

##### Registers 40-44: Company Designation

The read-only registers 40-44 contain the characters INTAN in ASCII. The contents of these registers can be read to verify the fidelity of the SPI interface.

##### Register 60: Die Revision



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>bit</td><td style='text-align: center; word-wrap: break-word;'>D[7]</td><td style='text-align: center; word-wrap: break-word;'>D[6]</td><td style='text-align: center; word-wrap: break-word;'>D[5]</td><td style='text-align: center; word-wrap: break-word;'>D[4]</td><td style='text-align: center; word-wrap: break-word;'>D[3]</td><td style='text-align: center; word-wrap: break-word;'>D[2]</td><td style='text-align: center; word-wrap: break-word;'>D[1]</td><td style='text-align: center; word-wrap: break-word;'>D[0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Register 60</td><td colspan="8">die revision [7:0]</td></tr></table>

die revision [7:0]: This read-only variable encodes a die revision number which is set by Intan Technologies to encode various versions of a chip.

<div style="text-align: center;"><div style="text-align: center;">Register 61: Unipolar/Bipolar Amplifiers</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>bit</td><td style='text-align: center; word-wrap: break-word;'>D[7]</td><td style='text-align: center; word-wrap: break-word;'>D[6]</td><td style='text-align: center; word-wrap: break-word;'>D[5]</td><td style='text-align: center; word-wrap: break-word;'>D[4]</td><td style='text-align: center; word-wrap: break-word;'>D[3]</td><td style='text-align: center; word-wrap: break-word;'>D[2]</td><td style='text-align: center; word-wrap: break-word;'>D[1]</td><td style='text-align: center; word-wrap: break-word;'>D[0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Renister 61</td><td colspan="8">unipolar [7:0]</td></tr></table>

unipolar [7:0]: This read-only variable is set to zero if the on-chip biopotential amplifiers have independent differential (bipolar) inputs like the RHD2216 chip. It is set to one if the amplifiers have unipolar inputs and a common reference, like the RHD2132 chip.

<div style="text-align: center;"><div style="text-align: center;">Register 62: Number of Amplifiers</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>bit</td><td style='text-align: center; word-wrap: break-word;'>D[7]</td><td style='text-align: center; word-wrap: break-word;'>D[6]</td><td style='text-align: center; word-wrap: break-word;'>D[5]</td><td style='text-align: center; word-wrap: break-word;'>D[4]</td><td style='text-align: center; word-wrap: break-word;'>D[3]</td><td style='text-align: center; word-wrap: break-word;'>D[2]</td><td style='text-align: center; word-wrap: break-word;'>D[1]</td><td style='text-align: center; word-wrap: break-word;'>D[0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Register 62</td><td colspan="8">number of amps [7:0]</td></tr></table>

number of amps [7:0]: This read-only variable encodes the total number of biopotential amplifiers on the chip (e.g., 16, 32).

<div style="text-align: center;"><div style="text-align: center;">Register 63: Intan Technologies Chip ID</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>bit</td><td style='text-align: center; word-wrap: break-word;'>D[7]</td><td style='text-align: center; word-wrap: break-word;'>D[6]</td><td style='text-align: center; word-wrap: break-word;'>D[5]</td><td style='text-align: center; word-wrap: break-word;'>D[4]</td><td style='text-align: center; word-wrap: break-word;'>D[3]</td><td style='text-align: center; word-wrap: break-word;'>D[2]</td><td style='text-align: center; word-wrap: break-word;'>D[1]</td><td style='text-align: center; word-wrap: break-word;'>D[0]</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>Register 63</td><td colspan="8">chip ID [7:0]</td></tr></table>

chip ID [7:0]: This read-only variable encodes a unique Intan Technologies ID number indicating the type of chip. The chip ID for the RHD2132 is 1. The chip ID for the RHD2216 is 2.

# RHD2000 Series Digital Electrophysiology Interface Chips

#### Amplifier Bandwidth

At the core of each RHD2000 chip is an array of low-noise amplifiers with integrated analog filters that can be configured to isolate frequencies of interest and minimize aliasing by attenuating signals above the Nyquist rate (i.e., half the ADC per-channel sampling rate). Each amplifier has a pass band extending from a low-frequency cutoff  $ f_L $ to a high-frequency cutoff  $ f_H $. The upper end of the pass band has a 3rd-order Butterworth low-pass filter at the 3-dB frequency  $ f_H $. The lower end of the pass band has a 1st-order high-pass filter characteristic at the 3-dB frequency  $ f_L $.

<div style="text-align: center;"><div style="text-align: center;">The  $ 3^{rd} $-order Butterworth low-pass filter characteristic at  $ f_{H} $ has a maximally flat pass band region with -60 dB/decade (-18 dB/octave) of attenuation beyond  $ f_{H} $. The table below lists filter gains for several frequencies above and below  $ f_{H} $.</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td rowspan="2">SIGNAL FREQUENCY</td><td colspan="2">NORMALIZED GAIN</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>V/V</td><td style='text-align: center; word-wrap: break-word;'>dB</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0.5  $ \cdot $ f $ _{H} $</td><td style='text-align: center; word-wrap: break-word;'>0.99</td><td style='text-align: center; word-wrap: break-word;'>-0.07 dB</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0.8  $ \cdot $ f $ _{H} $</td><td style='text-align: center; word-wrap: break-word;'>0.89</td><td style='text-align: center; word-wrap: break-word;'>-1.0 dB</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>f $ _{H} $</td><td style='text-align: center; word-wrap: break-word;'>0.707</td><td style='text-align: center; word-wrap: break-word;'>-3.0 dB</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1.2  $ \cdot $ f $ _{H} $</td><td style='text-align: center; word-wrap: break-word;'>0.50</td><td style='text-align: center; word-wrap: break-word;'>-6.0 dB</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2  $ \cdot $ f $ _{H} $</td><td style='text-align: center; word-wrap: break-word;'>0.12</td><td style='text-align: center; word-wrap: break-word;'>-18 dB</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>10  $ \cdot $ f $ _{H} $</td><td style='text-align: center; word-wrap: break-word;'>0.001</td><td style='text-align: center; word-wrap: break-word;'>-60 dB</td></tr></table>

The diagram below illustrates the analog frequency response of the RHD2000 amplifiers:

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//782192ab-4589-4790-9dc5-e884b9f1c542/markdown_2/imgs/img_in_chart_box_143_895_586_1070.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A32Z%2F-1%2F%2Fe9772325d4f501396504b79155835ff1e06210a98530683845d7de376fc1166b" alt="Image" width="36%" /></div>


An additional pole of high-pass filtering can be applied using the optional DSP filter module (see below).

#### Setting Upper Bandwidth

Registers 8-11 are used to configure on-chip resistors that set the upper bandwidth of the amplifiers ( $ f_{H} $) in the range of 100 Hz to 20 kHz. Register values for common bandwidths are listed in a table on the following pages. For bandwidths not listed on this table, contact Intan Technologies for recommended values.

Alternatively, two off-chip resistors,  $ R_{H1} $ and  $ R_{H2} $, may be tied to the pins auxin1 and auxin2, respectively, to set the upper bandwidth of the amplifiers. Using off-chip resistors permits a wider range of  $ f_{H} $ to be achieved: 10 Hz to 20 kHz. Standard 1% resistor values are given in the table on the following pages. Any resistor with a power rating of 0.01 W or greater may be used. For bandwidths not listed on this table, interpolate or contact Intan Technologies for recommended resistor values.

If off-chip resistors are used,  $ R_{H1} $ and  $ R_{H2} $ should be tied from the auxin1 and auxin2 pins to chip ground. Care should be taken to minimize parasitic capacitance (such as stray capacitance resulting from long circuit board traces) at the auxin1 and auxin2 pins. Resistors should be kept close to the RHD2000 chip on the printed circuit board, particularly when resistor values exceed 1 MΩ.

#### Setting Lower Bandwidth

Registers 12-13 are used to configure an on-chip resistor that sets the lower bandwidth of the amplifiers (fL) in the range of 0.1 Hz to 500 Hz. Register values for common bandwidths are listed in a table on the following pages. For bandwidths not listed on this table, contact Intan Technologies for recommended values.

Alternatively, an off-chip resistor  $ R_{L} $ may be tied to the pin auxin3 to set the lower bandwidth of the amplifiers. Using an off-chip resistor permits a wider range of  $ f_{L} $ to be achieved: 0.02 Hz to 1.0 kHz. Standard 1% resistor values are given in the table on the following pages. For bandwidths not listed on this table, interpolate or contact Intan Technologies for recommended resistor values.

If an off-chip resistor is used,  $ R_L $ should be tied between auxin3 and chip ground. As with  $ R_{H1} $ and  $ R_{H2} $, care should be taken in minimize parasitic capacitance on the auxin3 pin. This resistor should be kept close to the RHD2000 chip on the printed circuit board, particularly when the resistor value exceeds 1 M $ \Omega $.

#### Fast Settle Function

Due to the potentially long time constant associated with the low cutoff frequency  $ f_L $, it may be useful to reset the amplifiers if a large input signal causes the output signals to saturate. To settle the amplifiers, the amp fast settle bit in Register 0 should be set high momentarily and then returned to zero. It is recommended (though not required) to hold amp fast settle high momentarily after powering up the chip if low values of  $ f_L $ (< 1 Hz) are used. The recommended duration of a fast settle pulse is 2.5/f_H; as the upper bandwidth of the amplifiers is lowered, settling takes more time. Using this guideline, if  $ f_H $ is set to 10 kHz then setting amp fast settle high for 250  $ \mu $s, and then low, is sufficient to settle the amplifiers to baseline.

## Setting Upper Bandwidth: On-Chip Register Values

The following settings for variables in Registers 8-11 are used to configure the upper bandwidth  $ (f_{H}) $ of the amplifiers.



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>UPPER BANDWIDTH
 $ f_{{H}} $</td><td style='text-align: center; word-wrap: break-word;'>RH1
DAC1</td><td style='text-align: center; word-wrap: break-word;'>RH1
DAC2</td><td style='text-align: center; word-wrap: break-word;'>RH2
DAC1</td><td style='text-align: center; word-wrap: break-word;'>RH2
DAC2</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>20 kHz</td><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>15 kHz</td><td style='text-align: center; word-wrap: break-word;'>11</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>10 kHz</td><td style='text-align: center; word-wrap: break-word;'>17</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>16</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7.5 kHz</td><td style='text-align: center; word-wrap: break-word;'>22</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>23</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>5.0 kHz</td><td style='text-align: center; word-wrap: break-word;'>33</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>37</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3.0 kHz</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>13</td><td style='text-align: center; word-wrap: break-word;'>1</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2.5 kHz</td><td style='text-align: center; word-wrap: break-word;'>13</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>25</td><td style='text-align: center; word-wrap: break-word;'>1</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2.0 kHz</td><td style='text-align: center; word-wrap: break-word;'>27</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>44</td><td style='text-align: center; word-wrap: break-word;'>1</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1.5 kHz</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>23</td><td style='text-align: center; word-wrap: break-word;'>2</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1.0 kHz</td><td style='text-align: center; word-wrap: break-word;'>46</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>30</td><td style='text-align: center; word-wrap: break-word;'>3</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>750 Hz</td><td style='text-align: center; word-wrap: break-word;'>41</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>36</td><td style='text-align: center; word-wrap: break-word;'>4</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>500 Hz</td><td style='text-align: center; word-wrap: break-word;'>30</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>43</td><td style='text-align: center; word-wrap: break-word;'>6</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>300 Hz</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>9</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>11</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>250 Hz</td><td style='text-align: center; word-wrap: break-word;'>42</td><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>13</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>200 Hz</td><td style='text-align: center; word-wrap: break-word;'>24</td><td style='text-align: center; word-wrap: break-word;'>13</td><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>16</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>150 Hz</td><td style='text-align: center; word-wrap: break-word;'>44</td><td style='text-align: center; word-wrap: break-word;'>17</td><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>21</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>100 Hz</td><td style='text-align: center; word-wrap: break-word;'>38</td><td style='text-align: center; word-wrap: break-word;'>26</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>31</td></tr></table>

## Setting Upper Bandwidth: Off-Chip Resistor Values

The following resistor values can be used to set amplifier upper bandwidth  $ f_{H} $ if off-chip resistors are used.



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>UPPER BANDWIDTH\n $ f_{{H}} $</td><td style='text-align: center; word-wrap: break-word;'>$ R_{{H1}} $</td><td style='text-align: center; word-wrap: break-word;'>$ R_{{H2}} $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>20 kHz</td><td style='text-align: center; word-wrap: break-word;'>6.80 kΩ</td><td style='text-align: center; word-wrap: break-word;'>11.5 kΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>15 kHz</td><td style='text-align: center; word-wrap: break-word;'>9.10 kΩ</td><td style='text-align: center; word-wrap: break-word;'>15.0 kΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>10 kHz</td><td style='text-align: center; word-wrap: break-word;'>12.4 kΩ</td><td style='text-align: center; word-wrap: break-word;'>21.0 kΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7.5 kHz</td><td style='text-align: center; word-wrap: break-word;'>15.8 kΩ</td><td style='text-align: center; word-wrap: break-word;'>26.7 kΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>5.0 kHz</td><td style='text-align: center; word-wrap: break-word;'>22.0 kΩ</td><td style='text-align: center; word-wrap: break-word;'>37.4 kΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3.0 kHz</td><td style='text-align: center; word-wrap: break-word;'>34.0 kΩ</td><td style='text-align: center; word-wrap: break-word;'>57.6 kΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2.5 kHz</td><td style='text-align: center; word-wrap: break-word;'>39.2 kΩ</td><td style='text-align: center; word-wrap: break-word;'>66.5 kΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2.0 kHz</td><td style='text-align: center; word-wrap: break-word;'>47.5 kΩ</td><td style='text-align: center; word-wrap: break-word;'>80.6 kΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1.5 kHz</td><td style='text-align: center; word-wrap: break-word;'>61.9 kΩ</td><td style='text-align: center; word-wrap: break-word;'>102 kΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1.0 kHz</td><td style='text-align: center; word-wrap: break-word;'>88.7 kΩ</td><td style='text-align: center; word-wrap: break-word;'>147 kΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>750 Hz</td><td style='text-align: center; word-wrap: break-word;'>115 kΩ</td><td style='text-align: center; word-wrap: break-word;'>191 kΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>500 Hz</td><td style='text-align: center; word-wrap: break-word;'>169 kΩ</td><td style='text-align: center; word-wrap: break-word;'>274 kΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>300 Hz</td><td style='text-align: center; word-wrap: break-word;'>270 kΩ</td><td style='text-align: center; word-wrap: break-word;'>432 kΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>250 Hz</td><td style='text-align: center; word-wrap: break-word;'>324 kΩ</td><td style='text-align: center; word-wrap: break-word;'>511 kΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>200 Hz</td><td style='text-align: center; word-wrap: break-word;'>402 kΩ</td><td style='text-align: center; word-wrap: break-word;'>634 kΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>150 Hz</td><td style='text-align: center; word-wrap: break-word;'>523 kΩ</td><td style='text-align: center; word-wrap: break-word;'>820 kΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>100 Hz</td><td style='text-align: center; word-wrap: break-word;'>787 kΩ</td><td style='text-align: center; word-wrap: break-word;'>1.20 MΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>75 Hz</td><td style='text-align: center; word-wrap: break-word;'>1.05 MΩ</td><td style='text-align: center; word-wrap: break-word;'>1.58 MΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>50 Hz</td><td style='text-align: center; word-wrap: break-word;'>1.60 MΩ</td><td style='text-align: center; word-wrap: break-word;'>2.32 MΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>30 Hz</td><td style='text-align: center; word-wrap: break-word;'>2.70 MΩ</td><td style='text-align: center; word-wrap: break-word;'>3.83 MΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>25 Hz</td><td style='text-align: center; word-wrap: break-word;'>3.30 MΩ</td><td style='text-align: center; word-wrap: break-word;'>4.64 MΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>20 Hz</td><td style='text-align: center; word-wrap: break-word;'>4.12 MΩ</td><td style='text-align: center; word-wrap: break-word;'>5.76 MΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>15 Hz</td><td style='text-align: center; word-wrap: break-word;'>5.62 MΩ</td><td style='text-align: center; word-wrap: break-word;'>7.68 MΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>10 Hz</td><td style='text-align: center; word-wrap: break-word;'>8.87 MΩ</td><td style='text-align: center; word-wrap: break-word;'>12 MΩ</td></tr></table>

## Setting Lower Bandwidth: On-Chip Register Values

The following settings for variables in Registers 12-13 are used to configure the lower bandwidth (fL) of the amplifiers.



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>LOWER BANDWIDTH
fL</td><td style='text-align: center; word-wrap: break-word;'>RL
DAC1</td><td style='text-align: center; word-wrap: break-word;'>RL
DAC2</td><td style='text-align: center; word-wrap: break-word;'>RL
DAC3</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>500 Hz</td><td style='text-align: center; word-wrap: break-word;'>13</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>300 Hz</td><td style='text-align: center; word-wrap: break-word;'>15</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>250 Hz</td><td style='text-align: center; word-wrap: break-word;'>17</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>200 Hz</td><td style='text-align: center; word-wrap: break-word;'>18</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>150 Hz</td><td style='text-align: center; word-wrap: break-word;'>21</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>100 Hz</td><td style='text-align: center; word-wrap: break-word;'>25</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>75 Hz</td><td style='text-align: center; word-wrap: break-word;'>28</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>50 Hz</td><td style='text-align: center; word-wrap: break-word;'>34</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>30 Hz</td><td style='text-align: center; word-wrap: break-word;'>44</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>25 Hz</td><td style='text-align: center; word-wrap: break-word;'>48</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>20 Hz</td><td style='text-align: center; word-wrap: break-word;'>54</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>15 Hz</td><td style='text-align: center; word-wrap: break-word;'>62</td><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>10 Hz</td><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7.5 Hz</td><td style='text-align: center; word-wrap: break-word;'>18</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>5.0 Hz</td><td style='text-align: center; word-wrap: break-word;'>40</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3.0 Hz</td><td style='text-align: center; word-wrap: break-word;'>20</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2.5 Hz</td><td style='text-align: center; word-wrap: break-word;'>42</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2.0 Hz</td><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1.5 Hz</td><td style='text-align: center; word-wrap: break-word;'>9</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1.0 Hz</td><td style='text-align: center; word-wrap: break-word;'>44</td><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0.75 Hz</td><td style='text-align: center; word-wrap: break-word;'>49</td><td style='text-align: center; word-wrap: break-word;'>9</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0.50 Hz</td><td style='text-align: center; word-wrap: break-word;'>35</td><td style='text-align: center; word-wrap: break-word;'>17</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0.30 Hz</td><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>40</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0.25 Hz</td><td style='text-align: center; word-wrap: break-word;'>56</td><td style='text-align: center; word-wrap: break-word;'>54</td><td style='text-align: center; word-wrap: break-word;'>0</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0.10 Hz</td><td style='text-align: center; word-wrap: break-word;'>16</td><td style='text-align: center; word-wrap: break-word;'>60</td><td style='text-align: center; word-wrap: break-word;'>1</td></tr></table>

## Setting Lower Bandwidth: Off-Chip Resistor Values

The following resistor values can be used to set amplifier lower bandwidth ( $ f_{L} $) if an off-chip resistor is used.



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>LOWER BANDWIDTH
fL</td><td style='text-align: center; word-wrap: break-word;'>RL</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1.0 kHz</td><td style='text-align: center; word-wrap: break-word;'>5.36 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>750 Hz</td><td style='text-align: center; word-wrap: break-word;'>5.49 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>500 Hz</td><td style='text-align: center; word-wrap: break-word;'>5.76 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>300 Hz</td><td style='text-align: center; word-wrap: break-word;'>6.20 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>250 Hz</td><td style='text-align: center; word-wrap: break-word;'>6.34 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>200 Hz</td><td style='text-align: center; word-wrap: break-word;'>6.65 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>150 Hz</td><td style='text-align: center; word-wrap: break-word;'>7.15 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>100 Hz</td><td style='text-align: center; word-wrap: break-word;'>7.87 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>75 Hz</td><td style='text-align: center; word-wrap: break-word;'>8.45 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>50 Hz</td><td style='text-align: center; word-wrap: break-word;'>9.53 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>30 Hz</td><td style='text-align: center; word-wrap: break-word;'>11.3 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>25 Hz</td><td style='text-align: center; word-wrap: break-word;'>12.0 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>20 Hz</td><td style='text-align: center; word-wrap: break-word;'>13.0 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>15 Hz</td><td style='text-align: center; word-wrap: break-word;'>14.3 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>10 Hz</td><td style='text-align: center; word-wrap: break-word;'>16.9 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7.5 Hz</td><td style='text-align: center; word-wrap: break-word;'>19.1 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>5.0 Hz</td><td style='text-align: center; word-wrap: break-word;'>23.2 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3.0 Hz</td><td style='text-align: center; word-wrap: break-word;'>32.4 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2.5 Hz</td><td style='text-align: center; word-wrap: break-word;'>36.5 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2.0 Hz</td><td style='text-align: center; word-wrap: break-word;'>43.0 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1.5 Hz</td><td style='text-align: center; word-wrap: break-word;'>56.0 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1.0 Hz</td><td style='text-align: center; word-wrap: break-word;'>86.6 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0.75 Hz</td><td style='text-align: center; word-wrap: break-word;'>127 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0.50 Hz</td><td style='text-align: center; word-wrap: break-word;'>226 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0.30 Hz</td><td style='text-align: center; word-wrap: break-word;'>511 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0.25 Hz</td><td style='text-align: center; word-wrap: break-word;'>698 k $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0.20 Hz</td><td style='text-align: center; word-wrap: break-word;'>1.05 M $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0.15 Hz</td><td style='text-align: center; word-wrap: break-word;'>1.74 M $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0.10 Hz</td><td style='text-align: center; word-wrap: break-word;'>3.74 M $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0.075 Hz</td><td style='text-align: center; word-wrap: break-word;'>6.65 M $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0.050 Hz</td><td style='text-align: center; word-wrap: break-word;'>15 M $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0.030 Hz</td><td style='text-align: center; word-wrap: break-word;'>33 M $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0.025 Hz</td><td style='text-align: center; word-wrap: break-word;'>50 M $ \Omega $</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0.020 Hz</td><td style='text-align: center; word-wrap: break-word;'>100 M $ \Omega $</td></tr></table>

### Supply Voltage Levels

RHD2000 chips require a regulated voltage supply (VDD) between 3.2V and 3.6V for operation meeting all performance specifications. A nominal supply voltage of 3.3V is recommended for most applications. All VDD pins should be kept at identical potentials.

The following pins should be connected to ground: all GND pins and VESD. All of these pins must be kept at the same potential, and the DC level of electrophysiological signals connected to the amplifier inputs and reference should be kept at this same ground potential.

In all applications using these chips, it is necessary to tie the biological tissue under observation to chip ground. The DC electrode potentials always should be near chip ground, although small positive or negative electrode tissue potentials can be present. Electrode potentials should be held within  $ \pm400 $ mV of chip ground. In this input voltage range, DC currents into the input pins are less than  $ \pm20 $ nA.

##### Power Supply Decoupling Capacitors

A ceramic 100 nF (0.1 µF) power supply bypass capacitor should be connected between VDD and GND pins, and should be located less than 1 cm from the bottom side of the chip (i.e. pins 15-28) on the printed circuit board. This capacitor should have an X5R or X7R dielectric, should be no smaller than a 0402 SMD device, and should be rated for at least 16V. (While the capacitor will only be exposed to 3.3V, small SMD capacitors are known to dramatically decrease in capacitance as the voltage across the device approaches the maximum rated voltage. It is best to use a capacitor with a voltage rating several times higher than the expected voltage.)

If LVDS signaling is used, a single 100 nF capacitor near the bottom edge of the chip is sufficient to smooth the power supply for the RHD2000. If standard CMOS signaling is used, an additional 100 nF capacitor should be placed within 1 cm of the right side of the chip (i.e., pins 29-42).

## 3.0V Operation

RHD2000 chips can be operated at a lower supply voltage of 3.0V with derated performance in certain areas. Specifically, the lower supply voltage limits the speed of the MUX to switch voltages near the high end of the ADC range. Under 3.3V operation, the amplifiers have a linear input range of  $ \pm5.0 $ mV and the auxiliary inputs have a linear input range of 2.45 V (see the "Auxiliary ADC Inputs" section for details). The following table lists derated input ranges under 2.9V - 3.1 V operation at a variety of ADC sampling rates.

<div style="text-align: center;"><div style="text-align: center;">INPUT DERATING WITH 3.0 V SUPPLY VOLTAGE</div> </div>




<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>ADC sampling rate</td><td style='text-align: center; word-wrap: break-word;'>amplifier linear input range</td><td style='text-align: center; word-wrap: break-word;'>maximum auxiliary input level</td><td style='text-align: center; word-wrap: break-word;'>temp sensor accurate?</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>35 kS/s</td><td style='text-align: center; word-wrap: break-word;'>$ \pm 4.5 $ mV</td><td style='text-align: center; word-wrap: break-word;'>2.10 V</td><td style='text-align: center; word-wrap: break-word;'>Yes</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>70 kS/s</td><td style='text-align: center; word-wrap: break-word;'>$ \pm 4.0 $ mV</td><td style='text-align: center; word-wrap: break-word;'>2.00 V</td><td style='text-align: center; word-wrap: break-word;'>Yes</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>175 kS/s</td><td style='text-align: center; word-wrap: break-word;'>$ \pm 4.0 $ mV</td><td style='text-align: center; word-wrap: break-word;'>2.00 V</td><td style='text-align: center; word-wrap: break-word;'>Yes</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>350 kS/s</td><td style='text-align: center; word-wrap: break-word;'>$ \pm 3.5 $ mV</td><td style='text-align: center; word-wrap: break-word;'>1.90 V</td><td style='text-align: center; word-wrap: break-word;'>Yes</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>700 kS/s</td><td style='text-align: center; word-wrap: break-word;'>$ \pm 2.5 $ mV</td><td style='text-align: center; word-wrap: break-word;'>1.70 V</td><td style='text-align: center; word-wrap: break-word;'>No</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>875 kS/s</td><td style='text-align: center; word-wrap: break-word;'>$ \pm 2.2 $ mV</td><td style='text-align: center; word-wrap: break-word;'>1.65 V</td><td style='text-align: center; word-wrap: break-word;'>No</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1.05 MS/s</td><td style='text-align: center; word-wrap: break-word;'>$ \pm 2.0 $ mV</td><td style='text-align: center; word-wrap: break-word;'>1.60 V</td><td style='text-align: center; word-wrap: break-word;'>No</td></tr></table>

At sampling rates above 350 kS/s, the on-chip temperature sensor is no longer accurate under 3.0V power supply operation.

#### Analog-to-Digital Converter

The RHD2000 contains a 16-bit successive-approximation ADC with an integrated analog MUX, allowing it to sample voltage signals from the amplifier array as well as various sensors and auxiliary inputs across the chip. In most applications, the SPI master device will sample all 32 amplifiers (in the case of the RHA2132) in round-robin fashion and then include perhaps three additional commands for sampling auxiliary sensors or sending commands related to impedance measurement. In this case, the per-channel sampling rate will be 35 times lower than the total ADC sampling rate. (See the "SPI Command Sequences" section for details.)

The ADC may be operated at speeds up to 1.05 MS/s, which permits 35 channels to be sampled at 30 kS/s each. The variables ADC buffer bias and MUX bias in Registers 1 and 2 should be set to the following values based on the total ADC sampling rate:



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>ADC sampling rate</td><td style='text-align: center; word-wrap: break-word;'>ADC buffer bias</td><td style='text-align: center; word-wrap: break-word;'>MUX bias</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>≤ 120 kS/s</td><td style='text-align: center; word-wrap: break-word;'>32</td><td style='text-align: center; word-wrap: break-word;'>40</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>140 kS/s</td><td style='text-align: center; word-wrap: break-word;'>16</td><td style='text-align: center; word-wrap: break-word;'>40</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>175 kS/s</td><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>40</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>220 kS/s</td><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>32</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>280 kS/s</td><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>26</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>350 kS/s</td><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>18</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>440 kS/s</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>16</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>525 kS/s</td><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>7</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>≥ 700 kS/s</td><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>4</td></tr></table>

# RHD2000 Series Digital Electrophysiology Interface Chips

The ADC contains a temperature- and supply-independent voltage reference that requires an off-chip 10 nF ceramic capacitor to be placed near the chip (within 1 cm) and tied from ADC_ref to ground. This capacitor should have an X5R, X7R, C0G, or NP0 dielectric and should be rated for at least 16V. (See the "Supply Voltage Levels" section for an explanation of this requirement.) When the chip is active and amp Vref enable in Register 0 is set to one, a DC voltage of approximately 1.225 V should appear on this capacitor.

If multiple RHD2000 chips are used, each chip must have its own 10 nF capacitor. The ADC_ref pins of different chips should not be connected.

#### Amplifier Input Protection

All CMOS integrated circuits are susceptible to damage by exposure to electrostatic discharge (ESD) from charged bodies. Electrostatic charges of greater than 1000 V can accumulate on the human body or test equipment and can discharge without detection. All RHD2000 chips incorporate protection circuitry to guard against mild ESD events. However, permanent damage may occur on devices subjected to high energy electrostatic discharges. It is important for users to understand the nature of the ESD protection circuitry used on the chip.

The figure below illustrates the on-chip passive elements (diodes and resistors) used for ESD protection at the input to each amplifier. Diodes are connected to GND and VESD, and are used to bleed off charge quickly to prevent the voltage on the series capacitors from exceeding damaging levels. Small series resistors (370 Ω and 200 Ω) create voltage drops in response to large ESD currents, further protecting the amplifiers.

The DC level of all amplifier input pins should be within  $ \pm400 $ mV of ground. This prevents the ESD diodes from becoming significantly forward biased and passing current. As long as the voltage across the diodes does not exceed 400 mV, the resulting current will be less than 20 nA. The reference electrode on the RHD2132 has six times more ESD diodes than the amplifier input pins, so input bias current due to excursions away from ground will be six times larger on this pin.

The VESD pin should normally be tied to ground for safety and noise reasons. A high-energy ESD event could potentially short out any ESD diode. If VESD is tied to ground, then severe damage to any diode will only short the associated electrode to ground. Since any tissue contacted by electrodes should be grounded, no DC current will flow into the tissue. If, instead, VESD is tied to a voltage above ground, no significant current will flow under normal conditions since the corresponding diode will be reverse biased. However, if that diode is damaged in an ESD event, the voltage at VESD will be tied directly to the electrode, possibly resulting in high DC currents and tissue damage.

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//45c95700-0dbe-41a4-b960-f23fd779e720/markdown_0/imgs/img_in_image_box_368_854_869_1417.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A31Z%2F-1%2F%2Fcbfccaab3de2c4a9a7fc39f4bc4d9c5c8685a516af5f1dc34e7e56646def1192" alt="Image" width="40%" /></div>


# RHD2000 Series Digital Electrophysiology Interface Chips

The voltage on VESD is capacitively coupled to the amplifier input through the capacitance of the reverse-biased ESD diode, so any voltage on this pin should be kept free of AC noise. Otherwise, noise will be injected directly into the amplifier input (and the electrode). For these reasons, it is strongly recommended to tie the VESD pin to ground.

The only time it may be useful to tie VESD to a higher potential is during electrode activation (see the “Electrode Activation” section for more information). VESD should never be tied to voltages higher than  $ V_{DD} $.

##### Additional Off-Chip Components for ESD Protection

Series resistors may be added between electrodes and the input of each amplifier to improve ESD robustness. However, series resistors also add thermal noise that increases the total electrode-referred noise on each channel. The rms noise added by a series resistor R is given by

 $$ v_{n,\mathrm{r m s}}=\sqrt{4k T R\cdot\mathrm{B W}} $$ 

where BW is the amplifier bandwidth and kT = 4.12×10^{-21} J at 25°C.

This noise adds to the inherent amplifier noise in a sum-of-squares manner. The following table lists series resistor values that may be used with various amplifier bandwidth settings if a 10% increase in amplifier noise (above the baseline of  $ 2.4\ \mu V_{rms} $) can be tolerated.



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>amplifier bandwidth\n( $ f_{{H}} - f_{{L}} $)</td><td style='text-align: center; word-wrap: break-word;'>maximum R for 10%\nincrease in noise</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>200 Hz</td><td style='text-align: center; word-wrap: break-word;'>180 kΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>500 Hz</td><td style='text-align: center; word-wrap: break-word;'>68 kΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1.0 kHz</td><td style='text-align: center; word-wrap: break-word;'>33 kΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2.0 kHz</td><td style='text-align: center; word-wrap: break-word;'>18 kΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>5.0 kHz</td><td style='text-align: center; word-wrap: break-word;'>6.8 kΩ</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>10 kHz</td><td style='text-align: center; word-wrap: break-word;'>3.3 kΩ</td></tr></table>

The resistor values listed in this table assume that series resistors are added to both the positive and negative inputs (or reference input) of each amplifier.

ESD protection may be further strengthened through the use of external transient voltage suppressors manufactured by a variety of semiconductor companies (e.g., Vishay, Littelfuse, STMicroelectronics).

#### Electrode Impedance Test

All RHD2000 chips have built-in circuitry that provides selectable, direct access to any of the amplifier input pins for the purpose of measuring the impedance of electrodes connected to the chip. Additional on-chip circuitry is provided to generate an AC current waveform needed to measure electrode impedance. Also, an input pin (elec_test) is provided for connecting external current or voltage generators to any selected amplifier input pin.

The figure on the next page shows a detailed schematic of the amplifier array input circuitry on the RHD2132; input circuitry for the RHD2216 is similar. Transistor switches S0 through S31 can be closed to connect one selected amplifier to the on-chip current generator as well as the auxiliary input pin elec_test. If the register Zcheck en is set to zero, all switches remain open. This is the normal mode of operation for the chip.

If Zcheck en is set to one, then the switch corresponding to the amplifier that is selected by the Zcheck select register is closed, and that amplifier's input is connected to the on-chip current generator and the elec_test pin. This mode of operation should be used for measuring the impedance of individual electrodes. If an AC current waveform (with no DC current component) is generated on chip or applied to the elec_test pin from an external source, then the resulting voltage waveform will pass through an amplifier and may be observed by the ADC. The impedance of the electrode may then be calculated as the ratio of peak voltage to peak current.

Note that this technique requires small currents, as the RHD2000 amplifiers saturate for input voltages larger than  $ \pm5.0 $ mV. For example, a 5 nA peak current will elicit a 5 mV peak voltage with an electrode impedance of 1 M $ \Omega $.

Note that any impedance measurement will include the capacitance of the on-chip amplifiers (10 pF), the ESD protection diodes (0.4 pF), and approximately 1.6 pF of parasitic capacitance associated with the bond pad and QFN package. This 12 pF of capacitance has an impedance magnitude of 13 MΩ at 1 kHz, and should only affect impedance measurements for relatively high-impedance electrodes. The ESD protection resistors have very small values, and are unlikely to significantly affect impedance measurements of typical electrodes.

The RHD2216 has two independent input pins for each amplifier, so an extra register called Zcheck pol sel is provided to select between the positive and negative amplifier input pins during electrode impedance testing. When Zcheck pol sel is set to zero, Zcheck en connects the on-chip current generator and elec_test to the positive input terminal (inX+) of the selected amplifier. When Zcheck pol sel is set to one, the impedance testing circuitry is connected to the negative input terminal (inX-).

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//45c95700-0dbe-41a4-b960-f23fd779e720/markdown_2/imgs/img_in_image_box_150_133_1078_861.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A32Z%2F-1%2F%2F579655747b7619f332657c1b37a7f38565a215acf08d7e09f377f5095333149e" alt="Image" width="75%" /></div>


## On-Chip AC Current Waveform Generator

RHD2000 chips include circuitry for generating user-specified AC current waveforms that may be directed to any selected electrode for the purposes of impedance testing. The waveform generator consists of an 8-bit digital-to-analog converter (DAC) followed by a two-pole 10 kHz low-pass filter to smooth the “stairstep” edges of the DAC waveform. The DAC is enabled by setting the Zcheck DAC power bit to one. The voltage produced by the DAC varies from a minimum of 0 V to a maximum of  $ (255/256) \times 1.225 $ V = 1.220 V, and is set by the register Zcheck DAC. Incrementing this register by one increases the DAC output voltage by  $ (1/256) \times 1.225 $ V = 4.785 mV.

The resulting “test waveform” is connected to the selected electrode via a series capacitor  $ C_S $ that transforms the AC voltage into an AC current. The value of this capacitor is selectable by means of the Zcheck scale register and can have a value of 0.1 pF, 1.0 pF, or 10 pF.

If the DAC/filter produces a voltage waveform  $ v_{DAC}(t) $, the resulting current  $ i_{DAC}(t) $ injected to the electrode under test is given by

 $$ \begin{array}{r}{i_{\mathrm{D A C}}(t)=C_{\mathrm{S}}\frac{d v_{\mathrm{D A C}}(t)}{d t}.}\end{array} $$ 

If the DAC output is unchanging then  $ i_{DAC} = 0 $, so the SPI master must regularly update the output DAC to create an AC voltage waveform in order to produce an AC current waveform through the series capacitor. For example, the DAC could be used to approximate a sine wave with an amplitude  $ V_A $ and a DC offset of  $ V_{off} $ (which is needed since the DAC output cannot go below zero), described as

 $$ v_{\mathrm{D A C}}(t)=V_{\mathrm{A}}\sin(2\pi f t)+V_{\mathrm{o f f}}. $$ 

The resulting current injected into the electrode under test will be a cosine wave with zero offset and amplitude given by:

 $$ i_{\mathrm{D A C}}(t)=2\pi f C_{\mathrm{S}}V_{\mathrm{A}}\cos(2\pi f t). $$ 

For example, if we regularly update the DAC to approximate a 1 kHz sine wave with the maximum possible

# RHD2000 Series Digital Electrophysiology Interface Chips

amplitude of 1.225V / 2 = 0.6125V (and an offset of 0.6125V), then the following table shows the current amplitude produced by all possible series capacitor settings:



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>Cs</td><td style='text-align: center; word-wrap: break-word;'>CURRENT AMPLITUDE WITH 1 kHz SINE WAVE (MAX. AMPLITUDE)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0.1 pF</td><td style='text-align: center; word-wrap: break-word;'>0.38 nA</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1 pF</td><td style='text-align: center; word-wrap: break-word;'>3.8 nA</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>10 pF</td><td style='text-align: center; word-wrap: break-word;'>38 nA</td></tr></table>

If we chose a series capacitor value of 1 pF and connected the 3.8 nA amplitude AC current waveform to a 1 MΩ electrode, the resulting electrode voltage would have an amplitude of 3.8 nA × 1 MΩ = 3.8 mV, which is within the ±5.0 mV range of the amplifiers.

If the frequency of the test waveform were reduced to 100 Hz then the test current would also drop by a factor of ten. However, switching Cs from 1 pF to 10 pF would boost the current back to its original value.

By adjusting the series capacitor value and the amplitude of the waveform produced by the DAC, the AC test current amplitude can be adjusted to measure a wide range of electrode impedances at a number of different frequencies.

#### Electrode Activation

The on-chip switches S0 through S31 may also be used to apply DC voltages to selected amplifier input pins in order to activate or electroplate various types of electrodes after they have been connected to the chip. DC voltages must be applied through the elec_test pin. During this process, VESD will need to be connected temporarily to a higher voltage (such as  $ V_{DD} $) to prevent forward biasing of the ESD protection diodes. Note that the “on” resistance of each on-chip transistor switch (nominally around 400  $ \Omega $) increases significantly as the applied DC voltage rises above ground.

If negative voltages need to be applied to the electrodes (relative to some electrolyte) then the electrolyte must temporarily be held at a potential above chip ground. The DC voltage applied to elec_test must remain between chip ground and VESD at all times. See the Intan Technologies RHA2000 Series datasheet for more information on electrode activation and electroplating. The concepts described there can be applied to the RHD2000 chips.

If both the Zcheck en and Zcheck conn all bits of Register 5 are set to one, all switches are closed simultaneously. This connects all amplifier inputs to the elec_test pin in parallel. This mode of connectivity may be used to activate or electroplate all electrodes in an array concurrently. This mode cannot be used to test the impedance of all electrodes simultaneously; rather, it shorts all electrodes together, so any impedance measurements would return the impedance of all electrodes in parallel.

#### Temperature Sensor

The RHD2000 chip includes an on-chip temperature sensor that can be read using the ADC. Making temperature measurements is a multi-step process that requires making several analog-to-digital conversions and performing some simple arithmetic to process the results.

The temperature sensor is controlled by several bits in Register 3: tempen, tempS1, and tempS2. If the temperature sensor is not used, tempen, tempS1, and tempS2 can each be set to zero to reduce power consumption by 70 µA. Before performing a temperature measurement the bit tempen should be set to one to enable the temperature sensor module. After setting this bit, at least 200 µs should elapse before a temperature reading is made to allow time for the sensor circuitry to reach equilibrium. (All other operations may be performed on the chip during this time.)

The procedure for taking a temperature measurement involves several steps:

1. Set tempS1 = 1 and tempS2 = 0, and wait at least 100  $ \mu $s.

2. Set tempS1 = 1 and tempS2 = 1, and wait at least 100  $ \mu $s.

3. Sample the output of the temperature sensor (channel 49) with the ADC. We will call this number "resultA".

4. Set tempS1 = 0 and tempS2 = 1, and wait at least 100 us.

5. Sample the output of the temperature sensor (channel 49) with the ADC. We will call this number "resultB".

6. Calculate "resultB – resultA". We will call this number "result". This will always be a positive number.

Steps 1-6 should be repeated four times, and the four results should be averaged. (The temperature sensor automatically cycles through four distinct configurations as the tempS1 and tempS2 bits are toggled.) From the final averaged value of "result", the temperature is calculated as follows:

 $$ T(^{\circ}C)=(result/98.9)-273.15 $$ 

Note all that other chip operations may be performed during the waiting periods specified in steps 1, 2, and 4 above, so temperature sensor operations may be interleaved between normal amplifier sampling (see the "SPI Command Sequences" section for examples). It is

# RHD2000 Series Digital Electrophysiology Interface Chips

recommended that no “power up/down” operations be performed while a temperature reading is in progress, as any change in overall power consumption may cause the chip temperature to change.

After a temperature reading is complete, set tempS1 = 0 and tempS2 = 0 to minimize power consumption. If another temperature reading will not be needed for some time, set tempen = 0.

Temperature readings may vary up to  $ \pm2^{\circ} $C from chip to chip. If precise temperature measurements are required, each chip should be calibrated at a known temperature.

#### Supply Voltage Sensor

The supply voltage of the chip (V_{DD}) may be measured by sampling channel 48 of the ADC. (The VDD sense enable bit in Register 1 must be set to one before sampling.) An on-chip voltage divider scales the supply voltage down by a factor of two to accommodate the ADC range of 2.45 V. The supply voltage may be calculated from the ADC result as:

 $$ V_{D D}(V)=0.0000748\times result $$ 

This feature is useful when a chip is operated over a long cable, to make sure that the resistance of the power and ground wires do not cause the local power supply voltage to drop below acceptable levels. (See the “Supply Voltage Levels” section for more information on low supply voltage operation.)

#### Auxiliary ADC Inputs

If on-chip registers are used to set the amplifier bandwidth then the auxin1, auxin2, and auxin3 pins may be used as auxiliary inputs to the ADC. This allows external analog sensors (e.g., an ADXL335 3-axis accelerometer) to be easily interfaced to a RHD2000-based system. The MSBs of Registers 8, 10, and 12 must be set to zero to select on-chip bandwidth setting resistors, and the MSBs of Registers 9, 11, and 13 must be set to one to enable buffers that drive the auxiliary signals to the ADC.

The auxin1, auxin2, and auxin3 pins may be sampled on ADC channels 32, 33, and 34, respectively. The voltage range of these input pins is 0.10 V to 2.45 V, so any voltage that would exceed this level should be scaled down using off-chip voltage dividers or other circuitry. (The chip will not be damaged as long as the voltage on these pins stays between -0.4V and +3.6V, but the ADC value will saturate.) The voltage on an auxiliary input pin may be calculated from the ADC result as:

 $$ auxin(V)=0.0000374\times result $$ 

Each auxiliary input has a buffer with a high-impedance CMOS input that draws nearly zero current. These buffers will introduce a small random offset voltage, typically in the range of  $ \pm5 $ mV.

#### Auxiliary Digital Output

All RHD2000 chips have a single user-programmable digital output pin auxout which may be used to control an external device via SPI commands. Register 3 contains two control registers that configure the state of this signal: setting digout HiZ to zero enables the auxout pin; if digout HiZ is set to one then the auxout pin assumes a high-impedance state. The digout register controls the value of the auxout pin. If digout is set to zero then auxout is driven to ground; if digout is set to one then auxout is driven to  $ V_{DD} $. The auxout pin can supply a maximum of  $ \pm2 $ mA while maintaining proper logic levels. If additional drive current is needed, the user must add external circuitry.

For example, the auxiliary digital output could be used to control the gate of an external MOSFET that optionally shorts ref_elec to ground, or enables an LED or laser diode for optogenetic stimulation. It is important to remember that the values of the digout HiZ and digout registers are indeterminate when the chip is first turned on, so care should be taken to ensure that any device connected to this pin does not cause trouble if the auxout pin assumes an unexpected value when the chip is initially powered up.

## DSP High-Pass Filter for Offset Removal

RHD2000 chips include a custom digital module that performs digital signal processing (DSP) to implement single-pole high-pass filters on each sampled amplifier channel. This feature can be used to remove the residual DC offset voltages associated with the analog amplifiers, which can range from  $ \pm100 $  $ \mu $V (referred to the electrode). The DSP module can also be used to add an additional pole of high-pass filtering to the single pole inherent in the amplifier circuits. The chip uses an IIR filter architecture; the magnitude and phase characteristics of this filter are similar to those of an analog high-pass filter implemented with a capacitor and resistor.

The DSP high-pass filter module is enabled by setting the DSPen bit in Register 4 to one. The DSP module only affects amplifier channels (ADC channels 0-31); auxiliary ADC inputs, temperature sensor readings, and supply voltage readings are not filtered.

# RHD2000 Series Digital Electrophysiology Interface Chips

The cutoff frequency of the DSP high-pass filter is determined by two factors: the rate at which each amplifier channel is sampled ( $ f_{sample} $), and the four-bit DSP cutoff freq variable in Register 4. The cutoff frequency  $ f_{c} $ is calculated using the following equation:

 $$ f_{\mathrm{c}}=k_{\mathrm{freq}}\cdot f_{\mathrm{sample}}=\frac{\ln\left(\frac{2^{N}}{2^{N}-1}\right)}{2\pi}\cdot f_{\mathrm{sample}} $$ 

where N is the value of the DSP cutoff freq variable, ranging from 1 to 15. Calculated values of  $ k_{freq} $ are presented in the table below for convenience:



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>DSP cutoff freq [3:0]</td><td style='text-align: center; word-wrap: break-word;'>$ k_{freq} $\n( $ f_c = k_{freq} \cdot f_{sample} $)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>0</td><td style='text-align: center; word-wrap: break-word;'>differentiator; see below</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>1</td><td style='text-align: center; word-wrap: break-word;'>0.1103</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>2</td><td style='text-align: center; word-wrap: break-word;'>0.04579</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>3</td><td style='text-align: center; word-wrap: break-word;'>0.02125</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>4</td><td style='text-align: center; word-wrap: break-word;'>0.01027</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>5</td><td style='text-align: center; word-wrap: break-word;'>0.005053</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>6</td><td style='text-align: center; word-wrap: break-word;'>0.002506</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>7</td><td style='text-align: center; word-wrap: break-word;'>0.001248</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>8</td><td style='text-align: center; word-wrap: break-word;'>0.0006229</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>9</td><td style='text-align: center; word-wrap: break-word;'>0.0003112</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>10</td><td style='text-align: center; word-wrap: break-word;'>0.0001555</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>11</td><td style='text-align: center; word-wrap: break-word;'>0.00007773</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>12</td><td style='text-align: center; word-wrap: break-word;'>0.00003886</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>13</td><td style='text-align: center; word-wrap: break-word;'>0.00001943</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>14</td><td style='text-align: center; word-wrap: break-word;'>0.000009714</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>15</td><td style='text-align: center; word-wrap: break-word;'>0.000004857</td></tr></table>

Note that  $ f_{sample} $ is the sampling frequency of each channel; not the overall ADC sampling frequency.

For example, if we sample each amplifier channel at 30 kSamples/s and set the DSP cutoff freq variable to 12, the resulting DSP high-pass cutoff frequency will be  $ 0.00003886 \times 30 $ kHz = 1.2 Hz, which is a good value for removing offsets while preserving low frequency biological signals such as cortical local field potentials (LFPs). Alternatively, if we sample at 30 kSamples/s/channel and set the DSP cutoff freq variable to 4, the resulting DSP high-pass cutoff frequency will be 308 Hz, which is a good value for removing LFP fluctuations so that neural action potentials can be subjected to amplitude thresholds.

If the DSP cutoff freq variable is set to zero, the DSP filter acts like a perfect differentiator; the output of the filter is the current ADC result minus the previous ADC result for a particular channel.

Since the DSP filter has perfect linearity while the analog amplifier circuits have imperfect linearity, it is good practice to set the DSP cutoff frequency  $ f_{c} $ higher than the analog amplifier lower cutoff frequency  $ f_{L} $ to minimize the distortion of large signals.

If a large signal is applied to an amplifier channel with the DSP filter enabled, the sampled output will "hard limit" at the numerical minimum or maximum permitted by the 16 bit representation; it will not "roll over" due to numerical overflow or underflow.

When using the DSP filter module, it is important to sample amplifiers at a steady and consistent rate. The filter state variables for each channel are updated only when that particular channel is sampled. If each channel is not sampled at exactly the same rate during the time the DSP filter is enabled, the filter output will not be accurate.

The time constant associated with the DSP high-pass filter is given by  $ 1/(2\pi f_{c}) $. If a step input is applied to the filter, the output will exponentially decay back to zero with this time constant. If a relatively low value of  $ f_{c} $ is used (e.g., less than 1 Hz), the time constant can become quite long and result in long recovery times from large transient signals. Each channel's DSP high-pass filter can be instantly reset to zero by setting the LSB of the ADC convert command to one. This operation clears the digital state variable associated with the selected amplifier channel.

#### Absolute Value Mode

If the absmode bit in Register 4 is set to one, the output result from all amplifier channels (channels 0-31) is passed through an absolute value function: all negative results are sign inverted so that the output of each channel is a strictly positive "full wave rectified" waveform. This destroys some information in the waveform (e.g., both -100 and +100 are reported as +100), but this function may be useful if only the amplitude or "energy" of a signal is required for a particular application. (See Fig. 6 in the "Measured Performance Characteristics" section for an example.)

For example, in a system that detects and counts neural spikes using a simple threshold algorithm, enabling absolute value mode allows the controller to check only one threshold instead of checking both a positive and negative threshold. Also, many EMG-based prosthetic limb controllers estimate the energy or envelope of the EMG signal, and computing the absolute value of the raw EMG waveform is often the first step in this estimation. The ability of the RHD2000 to perform this operation automatically can relieve some of the computational burden on the controller in an electrophysiology acquisition system.

### RHD2000 Series Digital Electrophysiology Interface Chips

It is recommended that absolute value mode be used with the DSP high-pass filter enabled so that the amplifier offsets are removed and the baseline level of each channel will be precisely zero.

#### Power Dissipation

Total power dissipation of a RHD2000 chip depends on how it is configured and operated. Following is a list of guidelines for estimating total supply current under various operating conditions.

Baseline amplifier array current: The amplifier array on each RHD2000 pulls 200  $ \mu $A of quiescent current to power various voltage references and bias current generators.

Amplifiers: Each amplifier consumes current in proportion to its upper cutoff frequency, approximately 7.6  $ \mu $A/kHz per amplifier.

Baseline ADC current: Each ADC pulls 510  $ \mu $A of quiescent current to power various voltage references and bias current generators. (This baseline level may be reduced by 180  $ \mu $A by setting amp Vref enable to zero, and by another 80  $ \mu $A by setting ADC comparator bias to zero, but the ADC will be unusable with these settings.)

ADC and MUX dynamic current: The ADC/MUX assembly consumes additional current in proportion to the total sampling rate, approximately 2.14 µA/(kS/s).

DSP high-pass filter: The DSP offset removal filter does not consume significant power.

LVDS I/O: If LVDS_en is pulled high to enable on-chip LVDS driver and receivers, the chip pulls an additional 5700 µA with 3.3V VDD (4740 µA with 3.0V VDD). Current draw with standard CMOS signaling is proportional to SPI data rate and MISO wire capacitance; for low data rates and short wires, it is very small.

Impedance measurement module: With Zcheck DAC power set to one, the DAC used for impedance testing consumes 120  $ \mu $A.

Temperature sensor: Under normal operation, the temperature sensor consumes roughly 70  $ \mu $A.

Supply voltage sensor and auxiliary ADC inputs: When enabled, each of these extra inputs to the ADC consumes roughly 10 µA, though this number is somewhat proportional to ADC sampling rate.

Using these guidelines, we can now estimate whole-chip power dissipation for various electrophysiology recording applications. In the examples listed here, we assume that in addition to the 16 or 32 amplifiers, an additional 3 auxiliary sensors are sampled every sampling period.

Example: Wideband neural recording headstage
RHD2132
f_H = 10 kHz
sample rate = 35 × 30 kS/s/channel = 1.05 MS/s
Baseline amplifier array current: 200 µA
Amplifiers: 32 × 7.6 µA/kHz × 10 kHz = 2432 µA
Baseline ADC current: 510 µA
ADC/MUX: 2.14 µA/(kS/s) × 1.05 MS/s = 2247 µA
LVDS I/O: 5700 µA
Impedance measurement: 120 µA
Temperature sensor: 70 µA
Supply voltage, auxiliary inputs: 4 × 10 µA = 40 µA
Total supply current: 11.3 mA
Total power dissipation: 11.3 mA × 3.3 V = 37.3 mW
Note: This example represents the maximum power dissipation of the RHD2132 chip.

##### Example: ECoG recording front-end

##### RHD2132

sample rate = 35 x 2 kS/s/channel = 70 kS/s

Baseline amplifier array current: 200 µA
Amplifiers: 32 × 7.6 µA/kHz × 1 kHz = 243 µA
Baseline ADC current: 510 µA
ADC/MUX: 2.14 µA/(kS/s) × 70 kS/s = 150 µA
LVDS I/O: off (assume nearby microcontroller)
Impedance measurement: 120 µA
Temperature sensor: 70 µA
Supply voltage, auxiliary inputs: 4 × 10 µA = 40 µA
Total supply current: 1.33 mA
Total power dissipation: 1.33 mA × 3.3 V = 4.4 mW

##### Example: EMG-based prosthetic limb controller

##### RHD2216

sample rate = 19 x 2 kS/s/channel = 38 kS/s

Baseline amplifier array current: 200 µA
Amplifiers: 16 × 7.6 µA/kHz × 1 kHz = 122 µA
Baseline ADC current: 510 µA
ADC/MUX: 2.14 µA/(kS/s) × 38 kS/s = 81 µA
LVDS I/O: off (assume nearby microcontroller)
Impedance measurement: 120 µA
Temperature sensor: off
Supply voltage, auxiliary inputs: 4 × 10 µA = 40 µA
Total supply current: 1.07 mA
Total power dissipation: 1.07 mA × 3.3 V = 3.5 mV

# RHD2000 Series Digital Electrophysiology Interface Chips

#### SPI Command Sequences

The rate and timing of SPI commands sent to the chip determines the ADC  $ \overline{sampling} $ rate; sample times are set by the falling edge of  $ \overline{CS} $. In most applications, all 16 or 32 amplifiers on the chips will be sampled in round-robin fashion. This can be accomplished by repeating the following command sequence:

CONVERT(0)

CONVERT(1)

CONVERT(2)

CONVERT(30)

CONVERT(31)

If a per-channel sampling rate of R is desired, then SPI commands are sent at a rate of 32R.

The problem with simply repeating 16 or 32 CONVERT commands is that additional commands (e.g., to change a register value or sample an auxiliary sensor) must be substituted for regular CONVERT commands (which results in a missing sample on one channel) or else the sequence must be interrupted by an inserted command, which makes the per-channel sampling rate irregular.

The simplest solution to this problem is to always insert a fixed number (typically 1-3) of extra “auxiliary” commands into the round-robin command sequence:

CONVERT(0)

CONVERT(1)

CONVERT(2)

・・・

CONVERT(30)

CONVERT(31)

auxiliary command 1

auxiliary command 2

auxiliary command 3

Now having a list of 35 commands, the SPI commands are sent at a rate of 35R to achieve a per-channel sampling rate of R. Extra commands (e.g., to update the impedance check DAC, to control the temperature sensor, or to sample an auxiliary sensor) may be inserted into one of the auxiliary command "slots", and these extra commands will not interrupt the steady, constant-rate sampling of the amplifiers on the chip. Dummy commands (e.g., reading a ROM register) can be inserted into these slots as place holders when no auxiliary actions are required.

#### Circuit Board Design

Careful printed circuit board (PCB) design is critical for achieving the specified performance of the RHD2000. The chip is designed to work with a single ground and a single  $ V_{DD} $; it is not necessary (or recommended) to use separate "analog" and "digital" power lines. Rather, it is important to use a good ground plane and power plane underneath the chip. This requires the use of a four-layer PCB, at minimum. If a four-layer board is used, the top (first) and bottom (fourth) layers should be used for signal routing. The second layer should be a ground plane and the third layer should be a  $ V_{DD} $ plane.

A 100 nF (0.1 µF) ceramic capacitor between  $ V_{DD} $ and ground should be placed as close as possible to the bottom of the chip (i.e., pins 15-28). See the “Supply Voltage Levels” section for guidance selecting the proper type of capacitor. If standard CMOS signaling will be used, place an additional 100 nF decoupling capacitor near the right side of the chip.

A 10 nF ceramic capacitor should be tied from ADC_ref to ground and placed close to the bottom or right side of the chip, near the ADC_ref pin. See the "Analog-to-Digital Converter" section above for guidance selecting the proper type of capacitor.

If LVDS signaling is used, 100 Ω termination resistors for CS, SCLK, and MOSI should be placed within 20 cm of the chip. The 100 Ω termination resistor for MISO should be placed near the controller and will likely not reside on the same board as the RHD2000. (Many LVDS receivers and FPGAs have built-in termination resistors, so this device may not be necessary.)

A recommended PCB footprint for QFN-packaged RHD2000 chips is shown on the following page. The center pad of the QFN package is not connected internally, but should be tied to ground for electrical shielding. If a solder paste mask is used for reflow assembly, the paste mask for the center pad should be made smaller than the pad so excess solder is not deposited. When the QFN component is placed on the PCB, excess solder paste from the center pad can short to peripheral pins.

In some size-critical applications, users may wish to use bare die for chip-on-board (COB) assembly. Intan Technologies can supply bond pad diagrams for RHD2000 chips to aid in the development of COB PCBs.

### RHD2000 Series Digital Electrophysiology Interface Chips

#### Example Chip Initialization Procedure

Following is a series of SPI commands that can be sent to RHD2000 chips after power-up to initialize the chip for an application where 32 channels will be sampled at a rate of 30 kS/s, along with comments. The details of these commands can be modified to suit particular uses. Consult the register descriptions on the preceding pages for more information on each operation.



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>SPI command</td><td style='text-align: center; word-wrap: break-word;'>Comment</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>READ(63)\nREAD(63)</td><td style='text-align: center; word-wrap: break-word;'>It is always good practice to send one or two “dummy” SPI commands immediately following chip power-up to ensure that the on-chip digital controller in the proper state. Reading from ROM is a fine choice.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>WRITE(0, 0xDE)</td><td style='text-align: center; word-wrap: break-word;'>Set ADC configuration and disable fast settle.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>WRITE(1, 0x42)\nWRITE(2, 0x04)</td><td style='text-align: center; word-wrap: break-word;'>Configure the ADC and MUX for a total ADC sampling rate of 960 kS/s (i.e.,  $ 32 \times 30 $ kS/s). These values will work fine for slower sampling rates, but power can be minimized by using specific values provided in this datasheet.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>WRITE(3, 0x00)</td><td style='text-align: center; word-wrap: break-word;'>Disable temperature sensor and set digout pin to zero.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>WRITE(4, 0x80)</td><td style='text-align: center; word-wrap: break-word;'>Configure ADC output format and disable DSP offset removal filter. Alternatively, you could set this register to 0x9C to set the enable the DSP and set the cutoff frequency to 1.17 Hz (i.e., 0.00003886  $ \times $ 30 kS/s), assuming each channel is sampled at 30 kS/s.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>WRITE(5, 0x40)\nWRITE(6, 0x80)\nWRITE(7, 0x00)</td><td style='text-align: center; word-wrap: break-word;'>Set up impedance check circuitry. You can set Register 5 to 0x00 if you will not perform impedance testing.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>WRITE(8, 0x16)\nWRITE(9, 0x80)\nWRITE(10, 0x17)\nWRITE(11, 0x80)</td><td style='text-align: center; word-wrap: break-word;'>Set upper cutoff frequency of amplifiers to 7.5 kHz.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>WRITE(12, 0x2C)\nWRITE(13, 0x86)</td><td style='text-align: center; word-wrap: break-word;'>Set lower cutoff frequency of amplifiers to 1.0 Hz.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>WRITE(14, 0xFF)\nWRITE(15, 0xFF)\nWRITE(16, 0xFF)\nWRITE(17, 0xFF)</td><td style='text-align: center; word-wrap: break-word;'>Power up amplifier channels 0-31.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>WRITE(18, 0xFF)\nWRITE(19, 0xFF)\nWRITE(20, 0xFF)\nWRITE(21, 0xFF)</td><td style='text-align: center; word-wrap: break-word;'>Power up amplifier channels 32-63. (These commands are required only when using the 64-channel RHD2164 chip.)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>CALIBRATE</td><td style='text-align: center; word-wrap: break-word;'>Initiate ADC self-calibration routine.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>READ(63)\nREAD(63)</td><td rowspan="6">Every CALIBRATE command must be followed by nine “dummy” commands. These commands are not executed by the RHD2000 chip.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>READ(63)\nREAD(63)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>READ(63)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>READ(63)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>READ(63)</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>READ(63)</td></tr></table>

### RHD2000 Series Digital Electrophysiology Interface Chips

The chip is now initialized. Additional commands that may be useful for diagnostics include a series of READ commands to verify the contents of all RAM registers. A series of READ commands to ROM registers could be issued to verify the integrity of the SPI interface and adjust the timing of MISO sampling, for example. This may be essential if the round-trip SPI bus delay is not known (e.g., due to the use of variable-length interface cables).

Following is a series of 35 commands that could be repeated in an infinite loop to sample all 32 amplifiers on the chip and perform other ancillary tasks:



<table border=1 style='margin: auto; word-wrap: break-word;'><tr><td style='text-align: center; word-wrap: break-word;'>SPI command</td><td style='text-align: center; word-wrap: break-word;'>Comment</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>CONVERT(0)</td><td style='text-align: center; word-wrap: break-word;'>Perform ADC conversions in all 31 channels.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>...</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>CONVERT(31)</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>CONVERT(?)</td><td style='text-align: center; word-wrap: break-word;'>Three open slots for miscellaneous tasks: using the ADC to sample an auxin pin (channels 32-34) or modifying various RAM registers while maintaining a steady sampling rate.</td></tr><tr><td style='text-align: center; word-wrap: break-word;'>WRITE(?, ?)</td><td style='text-align: center; word-wrap: break-word;'></td></tr><tr><td style='text-align: center; word-wrap: break-word;'>WRITE(?, ?)</td><td style='text-align: center; word-wrap: break-word;'></td></tr></table>

The SPI commands should be sent at a rate that sets the overall per-channel sampling rate to the desired frequency. The RHD2000 chips have no internal clock. The ADC sampling rate is entirely set by the rate at which CONVERT commands are sent over the SPI bus to the chip.

#### Using the Chips with Microcontrollers

In December 2023, Intan released a complete firmware framework for interfacing an RHD2132 or RHD2216 chip with the popular STM32 microcontroller family from STMicroelectronics. This open-source C code demonstrates using an SPI port on the STM32U5 micropower MCU to acquire data smoothly and rapidly from all amplifier channels at sampling rates up to 20 kHz per channel. Our code uses STM32 interrupts, timers, and DMA (direct memory access) to communicate with Intan RHD chips at a steady, user-defined sampling rate while using only a small fraction of the total processing capacity of the MCU.

All example code was developed on the inexpensive NUCLEO-U5A5ZJ-Q development board, which is available from many electronics distributors. (Intan does not sell any MCU development boards.) All the code, plus a detailed datasheet describing the structure and function of this code, can be found at www.intantech.com/downloads.html?tabSelect=Firmware.

### RHD2000 Series Digital Electrophysiology Interface Chips

#### Package Dimensions

All dimensions are in millimeters.

<div style="text-align: center;"><div style="text-align: center;">56-Pin QFN Package</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ab1200ca-a107-4f43-9354-b63d328ddc2d/markdown_1/imgs/img_in_chart_box_168_263_1049_723.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A31Z%2F-1%2F%2F989c4e14687b260075b4db7aa0f4ca6aa3dd630fa86f401e2bce3ff1a679791d" alt="Image" width="71%" /></div>


### Printed Circuit Board Layout

<div style="text-align: center;"><div style="text-align: center;">56-Pin QFN Package</div> </div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ab1200ca-a107-4f43-9354-b63d328ddc2d/markdown_1/imgs/img_in_chart_box_266_830_958_1369.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A31Z%2F-1%2F%2F90919427e8ce794da8ca50b1e1136aebab365648b06c5f2ec8bfb6807a08741c" alt="Image" width="56%" /></div>


<div style="text-align: center;"><div style="text-align: center;">Note: The center pad is not internally connected but should be soldered for mechanical integrity and tied to ground (GND) for electrical shielding.</div> </div>


#### Pricing Information

See www.intantech.com for current pricing. All price information is subject to change without notice. Quantities may be limited. All orders are subject to current pricing at time of acceptance by Intan Technologies. Additional charges may apply for international purchases and shipping.

#### Contact Information

This datasheet is meant to acquaint engineers and scientists with the general characteristics of the RHD2000 series of digital electrophysiology interface chips developed at Intan Technologies. We value feedback from potential end users.

For more information, contact Intan Technologies at:

<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ab1200ca-a107-4f43-9354-b63d328ddc2d/markdown_2/imgs/img_in_image_box_648_194_1080_568.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A32Z%2F-1%2F%2F18c46d2a78e357627194e4fb291f69856472936da3b7e4dfe189392b0e9d6ef7" alt="Image" width="35%" /></div>


<div style="text-align: center;"><img src="https://pplines-online.bj.bcebos.com/deploy/official/paddleocr/pp-ocr-vl-16-online//ab1200ca-a107-4f43-9354-b63d328ddc2d/markdown_2/imgs/img_in_image_box_142_673_462_786.jpg?authorization=bce-auth-v1%2FALTAKDN8mY5KlNI7zaRpLmOqrw%2F2026-09-11T14%3A52%3A32Z%2F-1%2F%2Fe9a2bcae54cdac292a9ec1ac953b68fceca1d860774867483b0721bc1ed74148" alt="Image" width="26%" /></div>


www.intantech.com support@intantech.com

© 2012-2023 Intan Technologies, LLC

Information furnished by Intan Technologies is believed to be accurate and reliable. However, no responsibility is assumed by Intan Technologies for its use, nor for any infringements of patents or other rights of third parties that may result from its use. Specifications subject to change without notice. Intan Technologies assumes no liability for applications assistance or customer product design. Customers are responsible for their products and applications using Intan Technologies components. To minimize the risks associated with customer products and applications, customers should provide adequate design and operating safeguards.

Intan Technologies' products are not authorized for use as critical components in life support devices or systems. A critical component is any component of a life support device or system whose failure to perform can be reasonably expected to cause the failure of the life support device or system, or to affect its safety or effectiveness.

### RHD2000 Series Digital Electrophysiology Interface Chips

### Document Revision History

11 December 2012:

☑ Original document released.

28 May 2013:

Added Figures 7-9 showing neural data.

5 September 2013:

Added information on RHD2164; see Intan Technologies website for complete RHD2164 datasheet.

16 August 2022:

Added Example Chip Initialization Procedure section.

8 December 2023:

Increased maximum SPI SCLK frequency from 24 MHz to 25 MHz.

Added Using the Chips with Microcontrollers section.


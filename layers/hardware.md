# Hardware

Open device designs, sensor boards, reference designs and sensor drivers you can build on.

514 projects in 27 groups. Generated from [`data/projects/hardware.jsonl`](../data/projects/hardware.jsonl); to add one, see [CONTRIBUTING](../CONTRIBUTING.md). [Back to the index](../README.md).

[Sensor drivers](#sensor-drivers) · [Watches](#watches) · [Research platforms](#research-platforms) · [Biopotential boards](#biopotential-boards) · [ECG](#ecg) · [Pulse oximeters](#pulse-oximeters) · [EMG](#emg) · [Motion and gait](#motion-and-gait) · [Rings](#rings) · [EEG](#eeg) · [Bioimpedance](#bioimpedance) · [Bands and straps](#bands-and-straps) · [Blood pressure](#blood-pressure) · [Patches and pods](#patches-and-pods) · [Respiration and sleep](#respiration-and-sleep) · [Temperature](#temperature) · [EDA](#eda) · [Glucose](#glucose) · [Stethoscopes](#stethoscopes) · [Test equipment](#test-equipment) · [Sensor boards](#sensor-boards) · [BLE heart rate](#ble-heart-rate) · [Electrodes](#electrodes) · [Glasses](#glasses) · [Prototypes](#prototypes) · [Safety](#safety) · [Telemedicine](#telemedicine)

## Sensor drivers

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ST STMems_Standard_C_drivers](https://github.com/STMicroelectronics/STMems_Standard_C_drivers) | ST's official platform-independent C drivers and examples for its MEMS sensors, incl. LSM6DSO/DSOX, LSM6DSV, LIS2DW12, LIS3DH and LPS22HH. | accelerometer, gyroscope, steps, activity | BSD-3-Clause | 891 | 2026-12 |
| [SparkFun MAX3010x Sensor Library](https://github.com/sparkfun/SparkFun_MAX3010x_Sensor_Library) (quiet) | The widely copied Arduino library for Maxim MAX30101/30102/30105 PPG sensors: FIFO reads, LED setup, simple beat detector and Maxim's SpO2 routine. | heart-rate, ppg-raw, spo2 | MIT | 290 | 2024-08 |
| [lewisxhe SensorLib](https://github.com/lewisxhe/SensorLib) | Multi-platform sensor library used by LilyGo watches: BMA423/BMA422/BMA456H, BHI260AP/BHI360 and QMI8658 IMUs, plus PMICs and RTCs. | LilyGo T-Watch | MIT | 260 | 2026-11 |
| [PulseSensorPlayground](https://github.com/WorldFamousElectronics/PulseSensorPlayground) | Arduino library and example projects for the PulseSensor optical heart-rate sensor. | PulseSensor | MIT | 236 | 2026-11 |
| [Arduino-MAX30100 (MAX30100lib)](https://github.com/oxullo/Arduino-MAX30100) (quiet) | The standard Arduino library for the Maxim MAX30100: raw IR/red samples plus beat detection and SpO2 calculation. | heart-rate, ppg-raw, spo2 | GPL-3.0 | 216 | 2021-08 |
| [SparkFun ICM-20948 Arduino Library](https://github.com/sparkfun/SparkFun_ICM-20948_ArduinoLibrary) | Arduino library for the TDK ICM-20948 9-axis IMU, including optional DMP firmware for on-chip orientation and step counting. | accelerometer, gyroscope, steps | MIT | 209 | 2025-05 |
| [SiFli-SDK sensor drivers](https://github.com/OpenSiFli/SiFli-SDK) | SiFli's SDK for its watch chips, with vendor drivers for heart-rate sensors including VCare VC32S and VC52S and PixArt PAH8007. | heart-rate, ppg-raw | Apache-2.0 | 192 | 2026-12 |
| [MikroE mikroSDK click drivers (health clicks)](https://github.com/MikroElektronika/mikrosdk_click_v2) | MikroE's portable C drivers for its click boards, incl. Heart Rate, Oximeter, ECG, GSR and IR thermo clicks built on MAX30100/30102/30105 and other AFEs. | heart-rate, ppg-raw, ecg, spo2, skin-temperature, eda | MIT | 182 | 2026-12 |
| [Bosch BMI270 SensorAPI](https://github.com/boschsensortec/BMI270_SensorAPI) | Bosch's official C driver for the BMI270 IMU: loads feature config and exposes step counter, wrist gestures and wrist-wear wake-up. | accelerometer, gyroscope, steps, activity | BSD-3-Clause | 162 | 2025-06 |
| [OpenBCI Cyton Library](https://github.com/OpenBCI/OpenBCI_Cyton_Library) | OpenBCI's firmware library for the Cyton board, driving the TI ADS1299 over SPI for 8/16-channel biopotential data. | OpenBCI Cyton | MIT | 129 | 2025-07 |
| [ST st-mems-rust-drivers](https://github.com/STMicroelectronics/st-mems-rust-drivers) | ST's official Rust no_std drivers for MEMS sensors such as LSM6DSV16X, LIS2DUX12 and LPS22HH, each published as a crate. | accelerometer, gyroscope | mixed | 129 | 2026-10 |
| [finani ICM42688](https://github.com/finani/ICM42688) (quiet) | Arduino library for the TDK ICM-42688-P IMU over I2C or SPI, with FIFO collection and wake-on-motion. | accelerometer, gyroscope | MIT | 121 | 2024-08 |
| [ADI ad5940-examples](https://github.com/analogdevicesinc/ad5940-examples) (quiet) | Analog Devices' AD5940 application examples, including EDA (skin conductance), body impedance, 2-wire BioZ and ECG measurement apps. | ecg, eda, respiration | proprietary | 111 | 2024-04 |
| [LibDriver MAX30102](https://github.com/libdriver/max30102) | Portable, MISRA-checked C driver for the Maxim MAX30102 with an interface layer and ready projects for STM32F407 and Raspberry Pi 4. | MAX30102 | MIT | 109 | 2026-10 |
| [Bosch BMP3 SensorAPI](https://github.com/boschsensortec/BMP3_SensorAPI) (quiet) | Bosch's official C driver for BMP388 and BMP390 barometric pressure sensors, with FIFO and self-test examples. |  | BSD-3-Clause | 88 | 2022-07 |
| [MAX30102-MicroPython-driver](https://github.com/n-elia/MAX30102-MicroPython-driver) | MicroPython port of SparkFun's MAX30102 driver for ESP32 and similar boards, reading raw red/IR samples with a heart-rate example. | MAX30102 | MIT | 87 | 2026-05 |
| [Adafruit LIS3DH Arduino library](https://github.com/adafruit/Adafruit_LIS3DH) | Adafruit's Arduino driver for the ST LIS3DH accelerometer with tap and click detection. | accelerometer | BSD-3-Clause | 79 | 2025-11 |
| [stm32-max30102](https://github.com/eepj/stm32-max30102) (quiet) | STM32 HAL driver for the MAX30102 pulse oximeter. | MAX30102 | MIT | 78 | 2024-08 |
| [max30102-tutorial-raspberrypi](https://github.com/vrano714/max30102-tutorial-raspberrypi) (quiet) | Raspberry Pi Python port of MAX30102 heart-rate and SpO2 example code. | MAX30102 | unknown | 68 | 2020-09 |
| [Adafruit LSM6DS Arduino library](https://github.com/adafruit/Adafruit_LSM6DS) (quiet) | Adafruit's Arduino driver for ST LSM6DSOX, LSM6DSO32, LSM6DS3TR-C and ISM330 IMUs, with pedometer support. | accelerometer, gyroscope, steps | BSD-3-Clause | 64 | 2024-12 |
| [arduino-nRF5-smartwatches (PAH8001)](https://github.com/micooke/arduino-nRF5-smartwatches) (quiet) | Arduino board variants for cheap nRF5 smartwatches, with PixArt PAH8001 heart-rate sensor support. | ppg-raw | MIT | 63 | 2019-11 |
| [Melexis mlx90632-library](https://github.com/melexis/mlx90632-library) | Melexis' official portable C library for the MLX90632 infrared thermometer, implementing the calibration maths for object and ambient temperature. | skin-temperature | Apache-2.0 | 56 | 2025-02 |
| [ADI ad5940lib](https://github.com/analogdevicesinc/ad5940lib) | Analog Devices' firmware library for the AD594x and ADuCM355 impedance front ends: sequencer, DFT, waveform generator and calibration. | ecg, eda | proprietary | 55 | 2026-12 |
| [max30102](https://github.com/doug-burrell/max30102) (quiet) | Raspberry Pi code for the MAX30102 pulse oximetry sensor. | MAX30102 | unknown | 52 | 2022-05 |
| [ProtoCentral MAX30003 Arduino library](https://github.com/Protocentral/protocentral_max30003) | Arduino library for the Maxim MAX30003 single-lead ECG front end with on-chip R-to-R heart-rate detection. | heart-rate, ecg | MIT | 52 | 2025-09 |
| [LMP91000](https://github.com/LinnesLab/LMP91000) (quiet) | Arduino library for the LMP91000 potentiostat front end used in electrochemical sensing. | LMP91000 | unknown | 51 | 2023-03 |
| [TDK motion.arduino.ICM42670P](https://github.com/tdk-invn-oss/motion.arduino.ICM42670P) | TDK InvenSense's official Arduino library for the ICM-42670-P IMU, with APEX pedometer, tilt and wake-on-motion sketches. | accelerometer, gyroscope, steps | BSD-3-Clause | 49 | 2026-07 |
| [Bosch BHI260/BHA260 SensorAPI](https://github.com/boschsensortec/BHI2xy_SensorAPI) | Bosch's official C host driver for the BHI260AP/AB and BHA260AB programmable smart sensors, with firmware images and virtual-sensor parsing. | accelerometer, gyroscope, steps, activity | BSD-3-Clause | 43 | 2025-04 |
| [ST st-mems-android-linux-drivers-iio](https://github.com/STMicroelectronics/st-mems-android-linux-drivers-iio) | ST's out-of-tree Linux IIO drivers for its MEMS sensors, often newer than mainline, incl. LSM6DSOX and LSM6DSV families. | accelerometer, gyroscope, steps | GPL-2.0 | 38 | 2026-11 |
| [STM32duino LSM6DSOX](https://github.com/stm32duino/LSM6DSOX) | ST-maintained Arduino library for the LSM6DSOX IMU built on ST's C driver, with pedometer, tilt, 6D and wake-up functions. | accelerometer, gyroscope, steps | BSD-3-Clause | 37 | 2026-09 |
| [Adafruit CircuitPython LSM6DS](https://github.com/adafruit/Adafruit_CircuitPython_LSM6DS) | CircuitPython driver for ST LSM6DSOX, LSM6DSO32, LSM6DS3 and ISM330DHCX IMUs with pedometer step count. | accelerometer, gyroscope, steps | MIT | 35 | 2026-04 |
| [Pulse-Oximeter-with-MAX3010X](https://github.com/GCY/Pulse-Oximeter-with-MAX3010X) | MAX3010x pulse oximeter library for STM32F4. | MAX3010x | MIT | 32 | 2024-12 |
| [SparkFun Bio Sensor Hub Library](https://github.com/sparkfun/SparkFun_Bio_Sensor_Hub_Library) (quiet) | Arduino library for the MAX32664 biometric sensor hub paired with a MAX30101, returning heart rate, SpO2, confidence and finger status. | MAX32664 | Beerware | 32 | 2024-07 |
| [ST st-mems-machine-learning-core](https://github.com/STMicroelectronics/st-mems-machine-learning-core) | ST's examples and configs for the on-sensor machine learning core in LSM6DSOX/LSM6DSV IMUs: activity and gesture classifiers. | accelerometer, activity | BSD-3-Clause | 32 | 2026-11 |
| [Bosch BMA400 SensorAPI](https://github.com/boschsensortec/BMA400_SensorAPI) (quiet) | Bosch's official portable C driver for the BMA400 accelerometer, with step counter, activity and tap features plus examples. | accelerometer, steps, activity | BSD-3-Clause | 31 | 2024-05 |
| [SparkFun BMI270 Arduino Library](https://github.com/sparkfun/SparkFun_BMI270_Arduino_Library) (quiet) | Arduino library wrapping Bosch's BMI270 API, with step counter, wrist gesture, significant motion and FIFO examples. | accelerometer, gyroscope, steps | MIT | 30 | 2024-06 |
| [ProtoCentral ADS1292R Arduino library](https://github.com/Protocentral/protocentral-ads1292r-arduino) | Arduino library for the TI ADS1292R: ECG plus impedance-pneumography respiration, lead-off detection and small HR/respiration-rate algorithms. | heart-rate, ecg, respiration | MIT | 27 | 2026-10 |
| [ADI adpd-drivers](https://github.com/analogdevicesinc/adpd-drivers) (quiet) | Analog Devices' photometric device drivers and examples for ADPD10xx and ADPD40xx optical front ends, with a Python plot script. | ppg-raw | proprietary | 22 | 2021-03 |
| [Bosch BMA456 SensorAPI](https://github.com/boschsensortec/BMA456_SensorAPI) (quiet) | Bosch's official C driver for the BMA456 accelerometer family, including the wearable (bma456w) step counter and wrist-wear wake-up. | accelerometer, steps, activity | BSD-3-Clause | 22 | 2024-02 |
| [LibDriver MAX30205](https://github.com/libdriver/max30205) | Portable C driver for the Maxim MAX30205 body temperature sensor with STM32 and Raspberry Pi example projects. | skin-temperature | MIT | 22 | 2026-10 |
| [ProtoCentral Pulse Express library](https://github.com/Protocentral/protocentral-pulse-express) | Arduino driver for the MAX32664D sensor hub with MAX30102: raw PPG, HR, SpO2, HRV, blood-pressure trending calibration and firmware flashing. | MAX32664 | MIT | 22 | 2026-08 |
| [Pimoroni max30105-python](https://github.com/pimoroni/max30105-python) | Python library for the Maxim MAX30105 on Raspberry Pi, reading raw red/IR/green samples with a heart-rate helper (PyPI: max30105). | heart-rate, ppg-raw | MIT | 20 | 2026-08 |
| [Adafruit CircuitPython LIS3DH](https://github.com/adafruit/Adafruit_CircuitPython_LIS3DH) | CircuitPython driver for the ST LIS3DH accelerometer, with tap and shake detection. | accelerometer | MIT | 19 | 2026-04 |
| [health-monitoring-system](https://github.com/vikrantdeveloper/health-monitoring-system) (quiet) | STM32 drivers for body sensors: an AD8232 ECG front end, heartbeat and an LM35 temperature sensor. | heart-rate, ecg | GPL-3.0 | 19 | 2020-08 |
| [icm20948-async (Rust)](https://github.com/peterkrull/icm20948-async) | Async no_std Rust driver for the TDK ICM-20948 9-axis IMU and its magnetometer. | accelerometer, gyroscope | MIT | 18 | 2026-03 |
| [max3010x-rs](https://github.com/eldruin/max3010x-rs) (quiet) | Platform-agnostic Rust embedded-hal driver for the Maxim MAX30102 pulse oximeter: LED, sample-rate and FIFO control with raw sample reads. | ppg-raw | Apache-2.0 | 18 | 2024-12 |
| [wearadian](https://github.com/Circadiaware/wearadian) (quiet) | Open, non-invasive wearable sensors for telemonitoring circadian rhythm and sleep cycles, built on Arduino. | sleep | CC-BY-SA-4.0 | 18 | 2024-04 |
| [bmi160-rs](https://github.com/eldruin/bmi160-rs) (quiet) | Platform-agnostic Rust driver for the Bosch BMI160 6-axis IMU. | accelerometer, gyroscope | Apache-2.0 | 16 | 2024-05 |
| [devxplained MAX3010x Sensor Library](https://github.com/devxplained/MAX3010x-Sensor-Library) (quiet) | Arduino library covering the whole MAX3010x family (MAX30100, 30101, 30102, 30105) with heart-rate and SpO2 examples explained in a tutorial series. | heart-rate, ppg-raw, spo2 | MIT | 16 | 2023-05 |
| [drv_ads1299](https://github.com/Borchevkin/drv_ads1299) (quiet) | Small bare-metal C driver for the TI ADS1299 biopotential ADC, portable across MCUs. | ecg, eeg | BSD-2-Clause | 16 | 2018-07 |
| [MAX86150 ECG and PPG dev board](https://github.com/Mic-Tsai/Sensor_ECG_PPG_MAX86150_Dev-Board) (quiet) | Arduino-based development board project with the MAX86150 sensor for ECG and PPG readings. | MAX86150 | MIT | 16 | 2020-08 |
| [ProtoCentral MAX30001 Arduino library](https://github.com/Protocentral/protocentral_max30001_arduino_library) | Arduino driver for the ADI/Maxim MAX30001: single-lead ECG, BioZ respiration, hardware R-to-R detection and lead-off. | heart-rate, ecg, respiration | MIT | 15 | 2026-11 |
| [ProtoCentral ADS1293 Arduino library](https://github.com/Protocentral/protocentral-ads1293-arduino) | Arduino driver for the TI ADS1293 three-channel ECG front end, covering 3/5-lead routing, Wilson terminal, lead-off and pace channels. | ecg | MIT | 14 | 2026-10 |
| [icm42670 (Rust)](https://github.com/jessebraham/icm42670) (quiet) | Rust embedded-hal driver for the TDK ICM-42670 6-axis IMU. | accelerometer, gyroscope | Apache-2.0 | 12 | 2024-08 |
| [lis3dh-rs](https://github.com/BenBergman/lis3dh-rs) | Rust embedded-hal driver for the ST LIS3DH accelerometer implementing the generic accelerometer traits. | accelerometer | Apache-2.0 | 12 | 2026-09 |
| [soldiers-health-monitoring](https://github.com/parithoshpoojary/soldiers-health-monitoring-and-position-tracking-system) (quiet) | Arduino system tracking a soldier's GPS position with pulse and temperature sensors. | heart-rate, gps | Apache-2.0 | 12 | 2021-12 |
| [TDK motion.mcu.icm42670p.driver](https://github.com/tdk-invn-oss/motion.mcu.icm42670p.driver) | TDK InvenSense's official portable C reference driver for the ICM-42670-P IMU, with APEX pedometer, tilt, SMD and wake-on-motion examples. | accelerometer, gyroscope, steps | BSD-3-Clause | 12 | 2026-04 |
| [bmi2 (Rust)](https://github.com/qrasmont/bmi2) | Rust embedded-hal driver for Bosch BMI270 and BMI260 IMUs, including the config-file upload these chips need. | accelerometer, gyroscope | MIT | 11 | 2026-03 |
| [Bosch BHI360 SensorAPI](https://github.com/boschsensortec/BHI360_SensorAPI) | Bosch's official C host driver for the BHI360 smart sensor hub with step counter, activity, wrist gesture and wear wake-up examples. | accelerometer, gyroscope, steps, activity | BSD-3-Clause | 11 | 2026-08 |
| [MAX86141_Arduino](https://github.com/joshbrew/MAX86141_Arduino) (quiet) | Arduino SPI library for the Maxim MAX86141 dual-channel optical PPG front end, with a test sketch and docs. | ppg-raw | MIT | 11 | 2023-01 |
| [ProtoCentral AFE4490 Arduino library](https://github.com/Protocentral/protocentral-afe4490-arduino) | Arduino library for the TI AFE4490 pulse-oximetry front end, reading red/IR PPG and computing SpO2 and heart rate. | heart-rate, ppg-raw, spo2 | MIT | 11 | 2026-10 |
| [STM32duino LIS2DW12](https://github.com/stm32duino/LIS2DW12) (quiet) | ST-maintained Arduino library for the LIS2DW12 low-power accelerometer with wake-up and inactivity detection. | accelerometer | BSD-3-Clause | 11 | 2023-11 |
| [SparkFun LSM6DSO Arduino Library](https://github.com/sparkfun/SparkFun_Qwiic_6DoF_LSM6DSO_Arduino_Library) (quiet) | Arduino library for the ST LSM6DSO 6-axis IMU with FIFO and hardware/software interrupt examples. | accelerometer, gyroscope | MIT | 10 | 2024-02 |
| [SparkFun TMP117 Arduino Library](https://github.com/sparkfun/SparkFun_TMP117_Arduino_Library) (quiet) | Arduino library for the TI TMP117 high-accuracy temperature sensor with offset, conversion mode and alert settings. | skin-temperature | MIT | 10 | 2023-05 |
| [DFRobot BloodOxygen_S library](https://github.com/DFRobot/DFRobot_BloodOxygen_S) | Arduino library for DFRobot's MAX30102-plus-MCU module that outputs computed heart rate and SpO2 over I2C or UART. | heart-rate, spo2 | MIT | 9 | 2026-11 |
| [SparkFun MLX90632 Arduino Library](https://github.com/sparkfun/SparkFun_MLX90632_Arduino_Library) (quiet) | Arduino library for the Melexis MLX90632 infrared thermometer, computing object and sensor temperature from EEPROM calibration. | skin-temperature | MIT | 9 | 2024-06 |
| [Adafruit TMP117 Arduino library](https://github.com/adafruit/Adafruit_TMP117) | Adafruit's Arduino driver for the TI TMP117 high-accuracy temperature sensor. | skin-temperature | BSD-3-Clause | 8 | 2026-03 |
| [ADS119X](https://github.com/chepo92/ADS119X) (quiet) | Arduino-compatible driver for Texas Instruments ADS119x ADC chips used in ECG front ends. | ecg | GPL-3.0 | 8 | 2021-03 |
| [pulse-sensor heart-rate logger](https://github.com/tejasai97/IOT-HeartRate-Monitor) (quiet) | Arduino and NodeMCU pulse-sensor build that sends heart rate to ThingSpeak. | Pulse sensor, NodeMCU | unknown | 8 | 2017-04 |
| [icm426xx (Rust)](https://github.com/ProfFan/icm426xx) | Rust driver for TDK ICM-426xx IMUs such as the ICM-42688-P. | accelerometer, gyroscope | MIT OR Apache-2.0 | 7 | 2026-02 |
| [ads129xx (Rust)](https://github.com/tweedegolf/ads129xx) (quiet) | Rust embedded-hal driver for the TI ADS1292 two-channel ECG analog front end. | ecg | MIT | 6 | 2020-02 |
| [afe4400 (Rust)](https://github.com/ReeceStevens/afe4400) (quiet) | Rust embedded-hal driver for the TI AFE4400 pulse-oximetry analog front end. | ppg-raw | MIT | 6 | 2020-03 |
| [AFE4404 Arduino library](https://github.com/rakshithbk/AFE4404-Library) (quiet) | Arduino library for the AFE4404 optical front end, reading heart-rate and SpO2 signals. | AFE4404 | MIT | 6 | 2019-08 |
| [bpm](https://github.com/HeartfeltBP/bpm) (quiet) | Firmware for the Heartfelt cardiac monitor, with a MAX86150 sensor driver and Wi-Fi and Bluetooth links. | Heartfelt Cardiac Monitor, MAX86150 | unknown | 6 | 2023-04 |
| [KX023-1025-IMU Arduino library](https://github.com/dlyckelid/KX023-1025-IMU) (quiet) | Arduino library for the Kionix KX023-1025 accelerometer, the part used in Bangle.js 1 and 2. | accelerometer | GPL-3.0 | 6 | 2022-07 |
| [SparkFun BMA400 Arduino Library](https://github.com/sparkfun/SparkFun_BMA400_Arduino_Library) (quiet) | Arduino library wrapping Bosch's BMA400 API, with FIFO, activity, tap and step-counter examples. | accelerometer, steps, activity | MIT | 6 | 2024-06 |
| [ZSWatch Zephyr-MAX32664C](https://github.com/ZSWatch/Zephyr-MAX32664C) | Out-of-tree Zephyr driver for the MAX32664C sensor hub: wrist HR, SpO2, respiration rate, activity class and skin contact, with BLE HR sample. | ZSWatch, ZSWatch WatchDK | GPL-3.0 | 6 | 2026-10 |
| [ads1299-linux](https://github.com/stephan-biomedical-engineer/ads1299-linux) | Out-of-tree Linux IIO driver for TI ADS1299/-6/-4, derived from mainline ti-ads1298, with lead-off, bias and test-signal control. | ADS1299 | GPL-2.0 | 5 | 2026-10 |
| [AI_Vital](https://github.com/Einsbernnn/AI_Vital) | Arduino and ESP32 build reading ECG, SpO2, temperature and pulse sensors into a logging dashboard. | AD8232, MAX30100 | unknown | 5 | 2026-03 |
| [bma400-rs](https://github.com/cfrenette/bma400-rs) | Platform-agnostic Rust driver for the Bosch BMA400 accelerometer, including its step counter and activity recognition. | accelerometer, steps, activity | Apache-2.0 | 5 | 2025-11 |
| [COVID patient surveillance ESP8266](https://github.com/hafidhh/Patient-Surveillance-ESP8266) | ESP8266 patient tracker combining a SAM-M8Q GPS module with a MAX30102 heart-rate sensor. | MAX30102, SAM-M8Q | unknown | 5 | 2026-05 |
| [Max86141 (MakerLab, nRF52840)](https://github.com/MakerLabLPI/Max86141) (quiet) | Arduino library for Maxim MAX86140 and MAX86141 optical front ends on nRF52840 boards. | ppg-raw | LGPL-2.1-or-later | 5 | 2022-03 |
| [ProtoCentral MAX30001 Zephyr driver](https://github.com/Protocentral/protocentral_max30001_zephyr_driver) (quiet) | Out-of-tree Zephyr sensor driver for the MAX30001 single-lead ECG/BioZ chip, pulled in as a west module. | heart-rate, ecg, respiration | MIT | 5 | 2024-09 |
| [SparkFun LSM6DSV16X Arduino Library](https://github.com/sparkfun/SparkFun_LSM6DSV16X_Arduino_Library) (quiet) | Arduino library for the ST LSM6DSV16X IMU built on ST's C driver, with FIFO and sensor-fusion examples. | accelerometer, gyroscope | MIT | 5 | 2023-11 |
| [ST st1vafe3bx-pid](https://github.com/STMicroelectronics/st1vafe3bx-pid) | ST's official C driver for the ST1VAFE3BX biosensor: 3-axis accelerometer plus a vertical analog front end (vAFE) bio channel. | ecg, accelerometer | BSD-3-Clause | 5 | 2026-11 |
| [wasp-os bma42x-upy](https://github.com/wasp-os/bma42x-upy) | MicroPython C module wrapping Bosch's BMA42x API for BMA421/BMA423/BMA425 accelerometers, with step counter and motion interrupt examples. | PineTime, P8 | MIT | 5 | 2026-11 |
| [Adafruit CircuitPython TMP117](https://github.com/adafruit/Adafruit_CircuitPython_TMP117) | CircuitPython driver for the TI TMP117 high-accuracy temperature sensor. | skin-temperature | MIT | 4 | 2026-07 |
| [AFE4950 Arduino library](https://github.com/jjlondonoc/AFE4950-Arduino-Library) | Arduino library for the TI AFE4950 combined PPG and ECG analog front end. | ppg-raw, ecg | MIT | 4 | 2025-05 |
| [bma423-rs](https://github.com/pyaillet/bma423-rs) (quiet) | Rust embedded-hal driver for the Bosch BMA423 accelerometer used in LilyGo T-Watch style devices. | accelerometer | Apache-2.0 | 4 | 2024-10 |
| [skatebuddy (VC31 in Rust)](https://github.com/ftilde/skatebuddy) | Work-in-progress Rust firmware for the SMA Q3 and Bangle.js 2 with its own VC31 heart-rate sensor code. | Bangle.js 2, SMA Q3 | MPL-2.0 | 4 | 2025-06 |
| [AFE4404 (Rust)](https://github.com/pulse-loop/AFE4404) (quiet) | Rust embedded-hal driver for the TI AFE4404 optical heart-rate and SpO2 front end. | ppg-raw | MIT | 3 | 2023-04 |
| [lsm6dso (Rust)](https://github.com/cameronkinsella/lsm6dso) | Platform-agnostic Rust driver for the ST LSM6DSO 6-axis IMU. | accelerometer, gyroscope | MIT | 3 | 2025-03 |
| [Sensirion arduino-i2c-sts4x](https://github.com/Sensirion/arduino-i2c-sts4x) (quiet) | Sensirion's official Arduino library for the STS4x digital temperature sensors. | skin-temperature | BSD-3-Clause | 3 | 2024-05 |
| [Sensirion embedded-i2c-sts4x](https://github.com/Sensirion/embedded-i2c-sts4x) | Sensirion's official portable C driver for the STS4x digital temperature sensors. | skin-temperature | BSD-3-Clause | 3 | 2025-11 |
| [Adafruit MLX90632 Arduino library](https://github.com/adafruit/Adafruit_MLX90632) | Adafruit's Arduino driver for the Melexis MLX90632 infrared thermometer. | skin-temperature | MIT | 2 | 2026-08 |
| [ADI MAX32630FTHR_msbl_flasher](https://github.com/analogdevicesinc/MAX32630FTHR_msbl_flasher) (quiet) | Utility and firmware to flash MAX32664 sensor-hub algorithm images (.msbl) using a MAX32630FTHR board. | heart-rate, spo2 | unknown | 2 | 2023-12 |
| [ADPD4101 Arduino demo](https://github.com/szaboz19/ADPD4101_arduino_demo) (quiet) | ADI's ADPD4101 optical front-end demo code ported to Arduino, with register map and app config. | ppg-raw | unknown | 2 | 2023-11 |
| [AFE4300Control](https://github.com/EIT-team/AFE4300Control) (quiet) | Arduino firmware plus MATLAB and Python tools to drive the TI AFE4300 body-composition impedance front end. | eda | GPL-3.0 | 2 | 2017-03 |
| [Arduino_AFE44XX](https://github.com/uutzinger/Arduino_AFE44XX) | Comprehensive Arduino driver for TI AFE44xx pulse-oximetry front ends (AFE4400/AFE4490 class): amplifier, LED current, timing and diagnostics. | ppg-raw | MIT | 2 | 2026-10 |
| [tmp117-rs](https://github.com/xgroleau/tmp117-rs) | Rust embedded-hal driver for the TI TMP117 high-accuracy temperature sensor, blocking and async. | skin-temperature | MIT OR Apache-2.0 | 2 | 2026-07 |
| [Adafruit CircuitPython MLX90632](https://github.com/adafruit/Adafruit_CircuitPython_MLX90632) | CircuitPython driver for the Melexis MLX90632 infrared thermometer. | skin-temperature | MIT | 1 | 2026-04 |
| [Arduino_MAX30001G](https://github.com/uutzinger/Arduino_MAX30001G) | Arduino library for the ADI MAX30001G: ECG, continuous BioZ and validated bioimpedance spectroscopy scans. | ecg, eda, respiration | MIT | 1 | 2026-08 |
| [AS7038RB partial driver](https://github.com/Chasbrot/AS7038RB) (quiet) | Partial Arduino/nRF52 C driver for the ams AS7038RB vital-sign sensor (PPG and ECG front end). | ppg-raw, ecg | unknown | 1 | 2023-01 |
| [lis2dw12 (Rust)](https://github.com/ninjasource/lis2dw12) (quiet) | no_std Rust driver for the ST LIS2DW12 low-power accelerometer. | accelerometer | Apache-2.0 | 1 | 2024-11 |
| [PixArt PAH8011 Qualcomm ADSP driver](https://github.com/PixartOpen/pah8011-qcom-adsp-driver) (quiet) | C driver for the PixArt PAH8011 optical heart-rate sensor (PixArt copyright), written for Qualcomm's ADSP sensor framework, with register tables. | ppg-raw | BSD-3-Clause | 1 | 2016-08 |
| [ProtoCentral AS6221 Arduino library](https://github.com/Protocentral/protocentral_as6221_arduino) | Arduino library for the ams-OSRAM AS6221 wearable body temperature sensor. | skin-temperature | MIT | 1 | 2026-06 |
| [ProtoCentral MAX32664 updater for Zephyr](https://github.com/Protocentral/pc_max32664_updater_zephyr) | Zephyr module that flashes MAX32664 sensor-hub firmware (.msbl) over I2C from the host MCU. | heart-rate, spo2 | MIT | 1 | 2025-06 |
| [ST st1vafe6ax-pid](https://github.com/STMicroelectronics/st1vafe6ax-pid) | ST's official C driver for the ST1VAFE6AX biosensor: 6-axis IMU plus vAFE biopotential channel, with wrist activity MLC example. | ecg, accelerometer, gyroscope, activity | BSD-3-Clause | 1 | 2026-10 |
| [ads1292 ESP-IDF component](https://github.com/carlos-lorenzo/ads1292) | ESP-IDF component driver for the TI ADS1291, ADS1292 and ADS1292R ECG front ends with docs and examples. | ecg, respiration | MIT | 0 | 2026-12 |
| [as6221 (Rust)](https://github.com/beeelias/as6221) | no_std Rust driver, sync and async, for the ams-OSRAM AS6221 skin-temperature sensor. | skin-temperature | MIT | 0 | 2026-04 |
| [esp-idf-lib icm42670](https://github.com/esp-idf-lib/icm42670) | ESP-IDF component driver for the TDK ICM-42670-P IMU, part of the community esp-idf-lib collection. | accelerometer, gyroscope | ISC | 0 | 2026-11 |
| [hrs3300-rs](https://github.com/eldruin/hrs3300-rs) (quiet) | Platform-agnostic Rust embedded-hal driver for the HRS3300 heart-rate sensor found in the PineTime. | PineTime | Apache-2.0 | 0 | 2024-05 |
| [max30205 (Rust)](https://github.com/dragazo/max30205) | Rust I2C driver for the Maxim MAX30205 human body temperature sensor. | skin-temperature | Apache-2.0 | 0 | 2025-03 |
| [MAX86141-nRF52 (Zephyr)](https://github.com/thisisneymar123/MAX86141-nRF52) | Clean-room Zephyr / nRF Connect SDK driver for the Maxim MAX86141 PPG front end, with datasheet traceability and tests. | ppg-raw | MIT | 0 | 2026-08 |
| [MAX86150_Lib_NCS](https://github.com/HosseinKasaei/MAX86150_Lib_NCS) (quiet) | Small nRF Connect SDK (Zephyr) C library for the Maxim MAX86150 combined PPG and ECG sensor. | ppg-raw, ecg | MIT | 0 | 2023-10 |
| [MAXREFDES104 MAX86176 on Raspberry Pi Pico](https://github.com/dauhoangganh/Raspberry_pico_MAXREFDES104_MAX86176) | MicroPython code driving the MAXREFDES104 health platform (MAX32674C hub with MAX86176 PPG/ECG AFE) plus MAX30208 and MAX31889 temps from a Pico. | heart-rate, ppg-raw, skin-temperature | unknown | 0 | 2025-10 |
| [ProtoCentral MAX30205 MicroPython driver](https://github.com/Protocentral/protocentral-micropython-max30205) | MicroPython and Raspberry Pi Python driver for the Maxim MAX30205 body temperature sensor. | skin-temperature | MIT | 0 | 2026-06 |
| [ProtoCentral ST1VAFE3BX Arduino library](https://github.com/Protocentral/protocentral_st1vafe3bx_arduino) | Arduino library for the ST ST1VAFE3BX biosensor: accelerometer plus vAFE biopotential channel for ECG-type signals. | ecg, accelerometer | MIT | 0 | 2026-06 |
| [SparkFun BMA456 Arduino Library](https://github.com/sparkfun/SparkFun_BMA456_Arduino_Library) | Arduino library wrapping Bosch's BMA456 API, with step counter, activity, tap, significant-motion and FIFO examples. | accelerometer, steps, activity | MIT | 0 | 2026-10 |
| [vitachrona AS7058 Zephyr driver](https://github.com/sbilkus1/vitachrona-firmware) | Out-of-tree Zephyr drivers for the ams AS7058 (raw 20-bit PPG FIFO), MAX86176, AD5940 and ADS1299. | ppg-raw, ecg | Apache-2.0 | 0 | 2026-08 |
| [wasp-os BMA423-Sensor-API (preserved Bosch copy)](https://github.com/wasp-os/BMA423-Sensor-API) (quiet) | Preserved copy of Bosch's BMA423 SensorAPI C driver, with step counter, activity, any-motion and tap features. | accelerometer, steps, activity | BSD-3-Clause | 0 | 2024-06 |
| [ADI no-OS AD5933 driver](https://github.com/analogdevicesinc/no-OS/tree/main/drivers/impedance-analyzer/ad5933) | Analog Devices' bare-metal C driver for the AD5933 impedance converter, running frequency sweeps and returning real/imaginary data. | eda | BSD-3-Clause |  |  |
| [ADI no-OS AD5940 driver](https://github.com/analogdevicesinc/no-OS/tree/main/drivers/afe/ad5940) | Analog Devices' BSD-licensed bare-metal C driver for the AD5940/AD5941 impedance and electrochemical analog front end. | eda | BSD-3-Clause |  |  |
| [ADI no-OS ADAS1000 driver](https://github.com/analogdevicesinc/no-OS/tree/main/drivers/ecg/adas1000) | Analog Devices' bare-metal C driver for the ADAS1000 multi-lead ECG analog front end. | ecg, respiration | BSD-3-Clause |  |  |
| [ADI no-OS ADPD410x driver](https://github.com/analogdevicesinc/no-OS/tree/main/drivers/photo-electronic/adpd410x) | Analog Devices' bare-metal C driver for the ADPD4100/ADPD4101 multimodal optical sensor front end (PPG time slots, LEDs, FIFO). | ppg-raw | BSD-3-Clause |  |  |
| [ADI no-OS MAX30009 driver](https://github.com/analogdevicesinc/no-OS/tree/main/drivers/afe/max30009) | Analog Devices' bare-metal C driver for the MAX30009 low-power bioimpedance front end. | eda, respiration | BSD-3-Clause |  |  |
| [ADI no-OS MAXM86161 driver](https://github.com/analogdevicesinc/no-OS/tree/main/drivers/health/maxm86161) | Analog Devices' bare-metal C and IIO driver for the MAXM86161 wearable PPG module built on the MAX86161 front end. | ppg-raw | BSD-3-Clause |  |  |
| [ads129xx](https://crates.io/crates/ads129xx) | Driver for the TI ADS1292 two-channel analogue front end used for body ECG sensing. | TI ADS1292 | unknown |  |  |
| [esp-iot-solution lis2dh12 component](https://github.com/espressif/esp-iot-solution/tree/master/components/sensors/imu/lis2dh12) | Espressif's ESP-IDF component driver for the ST LIS2DH12 accelerometer (LIS3DH-class part). | accelerometer | Apache-2.0 |  |  |
| [Espruino VC31/VC31B heart-rate driver](https://github.com/espruino/Espruino/blob/master/libs/misc/hrm_vc31.c) | C driver for the VCare VC31/VC31A/VC31B optical heart-rate sensor in Bangle.js 2, giving raw PPG with auto gain/LED control. | Bangle.js 2 | MPL-2.0 |  |  |
| [HealthyPi Move Zephyr sensor drivers](https://github.com/Protocentral/healthypi-move-fw/tree/main/drivers/sensor) | Zephyr drivers from the HealthyPi Move watch for MAX32664C and MAX32664D hubs, MAX30001 ECG, MAX30208 temperature and BMI323. | HealthyPi Move | MIT |  |  |
| [hrs3300](https://crates.io/crates/hrs3300) | Platform-agnostic Rust driver for the HRS3300 heart-rate sensor. | HRS3300 | MIT OR Apache-2.0 |  |  |
| [InfiniTime BMA421/BMA425 driver](https://github.com/InfiniTimeOrg/InfiniTime/blob/main/src/drivers/Bma421.cpp) | C++ driver for the Bosch BMA421/BMA425 accelerometer in the PineTime, using Bosch's BMA423 API for steps and motion. | PineTime | GPL-3.0 |  |  |
| [InfiniTime HRS3300 driver](https://github.com/InfiniTimeOrg/InfiniTime/blob/main/src/drivers/Hrs3300.cpp) | C++ driver for the Tianyihexin HRS3300 optical heart-rate sensor in the PineTime, reading raw HRS and ambient-light counts over I2C. | PineTime | GPL-3.0 |  |  |
| [Linux IIO ad5933 driver (staging)](https://github.com/torvalds/linux/blob/master/drivers/staging/iio/impedance-analyzer/ad5933.c) | Linux staging IIO driver for the ADI AD5933/AD5934 impedance converters, giving real and imaginary sweep results. | eda | GPL-2.0 |  |  |
| [Linux IIO afe4403 driver](https://github.com/torvalds/linux/blob/master/drivers/iio/health/afe4403.c) | Mainline Linux IIO driver for the TI AFE4403 pulse-oximetry analog front end over SPI. | ppg-raw | GPL-2.0 |  |  |
| [Linux IIO afe4404 driver](https://github.com/torvalds/linux/blob/master/drivers/iio/health/afe4404.c) | Mainline Linux IIO driver for the TI AFE4404 optical heart-rate analog front end over I2C, with LED current and gain controls. | ppg-raw | GPL-2.0 |  |  |
| [Linux IIO bma400 driver](https://github.com/torvalds/linux/blob/master/drivers/iio/accel/bma400_core.c) | Mainline Linux IIO driver for the Bosch BMA400 accelerometer, including its step counter and activity events. | accelerometer, steps, activity | GPL-2.0 |  |  |
| [Linux IIO bmi160 driver](https://github.com/torvalds/linux/tree/master/drivers/iio/imu/bmi160) | Mainline Linux IIO driver for the Bosch BMI160 6-axis IMU over I2C or SPI. | accelerometer, gyroscope | GPL-2.0 |  |  |
| [Linux IIO bmi270 driver](https://github.com/torvalds/linux/tree/master/drivers/iio/imu/bmi270) | Mainline Linux IIO driver for the Bosch BMI270 IMU with its step counter and motion features. | accelerometer, gyroscope, steps | GPL-2.0 |  |  |
| [Linux IIO bmp280 driver](https://github.com/torvalds/linux/blob/master/drivers/iio/pressure/bmp280-core.c) | Mainline Linux IIO driver for Bosch BMP180, BMP280, BME280, BMP380/388/390 and BMP580/581 pressure sensors. |  | GPL-2.0 |  |  |
| [Linux IIO inv_icm42600 driver](https://github.com/torvalds/linux/tree/master/drivers/iio/imu/inv_icm42600) | Mainline Linux IIO driver for TDK ICM-42600 series IMUs including ICM-42688-P and ICM-42605. | accelerometer, gyroscope | GPL-2.0 |  |  |
| [Linux IIO max30100 driver](https://github.com/torvalds/linux/blob/master/drivers/iio/health/max30100.c) | Mainline Linux IIO driver for the Maxim MAX30100 pulse oximeter, buffering raw red and IR samples. | ppg-raw | GPL-2.0 |  |  |
| [Linux IIO max30102 driver](https://github.com/torvalds/linux/blob/master/drivers/iio/health/max30102.c) | Mainline Linux IIO driver for Maxim MAX30102, MAX30101 and MAX30105 PPG sensors, streaming red/IR(/green) FIFO samples. | ppg-raw | GPL-2.0 |  |  |
| [Linux IIO max30208 driver](https://github.com/torvalds/linux/blob/master/drivers/iio/temperature/max30208.c) | Mainline Linux IIO driver for the Maxim MAX30208 0.1 C accuracy digital temperature sensor aimed at body temperature. | skin-temperature | GPL-2.0 |  |  |
| [Linux IIO mlx90632 driver](https://github.com/torvalds/linux/blob/master/drivers/iio/temperature/mlx90632.c) | Mainline Linux IIO driver for the Melexis MLX90632 infrared thermometer (object and ambient temperature). | skin-temperature | GPL-2.0 |  |  |
| [Linux IIO st_accel driver](https://github.com/torvalds/linux/blob/master/drivers/iio/accel/st_accel_core.c) | Mainline Linux IIO driver for ST accelerometers including LIS3DH, LIS2DH12 and LIS2DW12. | accelerometer | GPL-2.0 |  |  |
| [Linux IIO st_lsm6dsx driver](https://github.com/torvalds/linux/tree/master/drivers/iio/imu/st_lsm6dsx) | Mainline Linux IIO driver covering ST LSM6DS3, LSM6DSO/DSOX, LSM6DSV and related IMUs with hardware FIFO. | accelerometer, gyroscope | GPL-2.0 |  |  |
| [Linux IIO ti-ads1298 driver](https://github.com/torvalds/linux/blob/master/drivers/iio/adc/ti-ads1298.c) | Mainline Linux IIO driver for the TI ADS1298 family of biopotential ADCs used for ECG and EEG. | ecg | GPL-2.0 |  |  |
| [Linux IIO tmp117 driver](https://github.com/torvalds/linux/blob/master/drivers/iio/temperature/tmp117.c) | Mainline Linux IIO driver for the TI TMP117 high-accuracy digital temperature sensor. | skin-temperature | GPL-2.0 |  |  |
| [max30102](https://crates.io/crates/max30102) | Blocking and async Rust driver for the MAX30102 pulse oximeter and heart-rate sensor. | MAX30102 | MIT OR Apache-2.0 |  |  |
| [max30102-i2c-nostd](https://crates.io/crates/max30102-i2c-nostd) | Async no_std I2C driver for the MAX30102 pulse-oximeter and heart-rate sensor. | MAX30102 | GPL-2.0 |  |  |
| [max86150 (Rust crate)](https://crates.io/crates/max86150) | Async Rust embedded-hal driver for the Maxim MAX86150 combined ECG and PPG sensor. | ppg-raw, ecg | MIT OR Apache-2.0 |  |  |
| [PebbleOS GH3x2x PPG driver](https://github.com/coredevices/PebbleOS/blob/main/drivers/sensor/ppg/gh3x2x.c) | Register-level I2C driver for the Goodix GH3x2x optical front end, giving raw green, red and infrared PPG samples. | Pebble Time 2 | Apache-2.0 |  |  |
| [ROHM Arduino KX126 library](https://github.com/RohmSemiconductor/Arduino/tree/master/KX126) (quiet) | ROHM/Kionix's official Arduino library for the KX126 accelerometer, part of their Arduino sensor collection. | accelerometer | MIT |  |  |
| [ROHM Linux input driver for BH1792GLC](https://github.com/RohmSemiconductor/Linux-Kernel-Input-Drivers/tree/master/driver/bh1792) (quiet) | ROHM's out-of-tree Linux input driver for the BH1792GLC optical heart-rate sensor, with a Raspberry Pi overlay. | ppg-raw | unknown |  |  |
| [ROHM Linux input driver for KX126](https://github.com/RohmSemiconductor/Linux-Kernel-Input-Drivers/tree/master/driver/kx126) (quiet) | ROHM/Kionix out-of-tree Linux input driver for the KX126 accelerometer, including its pedometer. | accelerometer, steps | unknown |  |  |
| [Teebeutel PPSI262 MicroPython driver](https://github.com/entropia/Teebeutel-Firmware/blob/master/Teebeutel/PPSI262.py) (quiet) | MicroPython driver for the PPSI262 optical front end (sister part of TI's AFE4410) from a 2022 conference badge. | ppg-raw | GPL-3.0 |  |  |
| [wasp-os HRS3300 MicroPython driver](https://github.com/wasp-os/wasp-os/blob/main/wasp/drivers/hrs3300.py) | Pure MicroPython driver for the HRS3300 optical heart-rate sensor used in PineTime and other nRF52 watches. | PineTime | LGPL-3.0-or-later |  |  |
| [Zephyr in-tree BH1790 driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/rohm/bh1790) | Zephyr driver for the Rohm BH1790GLC green-light optical heart-rate sensor, returning raw LED-on and LED-off counts. | ppg-raw | Apache-2.0 |  |  |
| [Zephyr in-tree BMA400 driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/bosch/bma400) | Zephyr driver for the Bosch BMA400 ultra-low-power accelerometer with FIFO streaming and interrupts. | accelerometer | Apache-2.0 |  |  |
| [Zephyr in-tree BMA4xx driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/bosch/bma4xx) | Zephyr driver for Bosch BMA422/BMA423 accelerometers with FIFO streaming over RTIO, I2C and SPI. | accelerometer | Apache-2.0 |  |  |
| [Zephyr in-tree BME280/BMP280 driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/bosch/bme280) | Zephyr driver for Bosch BME280 and BMP280 pressure sensors, with async reads. |  | Apache-2.0 |  |  |
| [Zephyr in-tree BMI160 driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/bosch/bmi160) | Zephyr driver for the Bosch BMI160 6-axis IMU with triggers and an emulator for tests. | accelerometer, gyroscope | Apache-2.0 |  |  |
| [Zephyr in-tree BMI270 driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/bosch/bmi270) | Zephyr driver for the Bosch BMI270 6-axis IMU: loads Bosch's config blob, reads accel and gyro, FIFO streaming. | accelerometer, gyroscope | Apache-2.0 |  |  |
| [Zephyr in-tree BMP388/BMP390 driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/bosch/bmp388) | Zephyr driver for Bosch BMP388 and BMP390 barometric pressure sensors over I2C or SPI. |  | Apache-2.0 |  |  |
| [Zephyr in-tree ICM-20948 driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/tdk/icm20948) | Zephyr driver for the TDK ICM-20948 9-axis IMU including its AK09916 magnetometer. | accelerometer, gyroscope | Apache-2.0 |  |  |
| [Zephyr in-tree ICM-42670 driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/tdk/icm42x70) | Zephyr driver for TDK ICM-42670-P/-S and ICM-42370-P IMUs including the APEX pedometer, tilt and motion engine. | accelerometer, gyroscope, steps | Apache-2.0 |  |  |
| [Zephyr in-tree ICM-4268x driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/tdk/icm4268x) | Zephyr driver for TDK ICM-42688-P and ICM-42686 IMUs with FIFO streaming over RTIO. | accelerometer, gyroscope | Apache-2.0 |  |  |
| [Zephyr in-tree LIS2DH/LIS3DH driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/st/lis2dh) | Zephyr driver for ST LIS2DH, LIS3DH and related 3-axis accelerometers over I2C or SPI. | accelerometer | Apache-2.0 |  |  |
| [Zephyr in-tree LIS2DW12 driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/st/lis2dw12) | Zephyr driver for the ST LIS2DW12 low-power accelerometer with tap, wake-up, free-fall and sleep detection. | accelerometer | Apache-2.0 |  |  |
| [Zephyr in-tree LPS22HH driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/st/lps22hh) | Zephyr driver for the ST LPS22HH barometric pressure sensor with data-ready trigger. |  | Apache-2.0 |  |  |
| [Zephyr in-tree LSM6DSO driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/st/lsm6dso) | Zephyr driver for the ST LSM6DSO/LSM6DSOX IMU: accel, gyro, sensor hub for external sensors, tilt and tap triggers. | accelerometer, gyroscope | Apache-2.0 |  |  |
| [Zephyr in-tree LSM6DSV16X driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/st/lsm6dsv16x) | Zephyr driver for the ST LSM6DSV16X/LSM6DSV32X IMU with FIFO streaming over RTIO and sensor hub. | accelerometer, gyroscope | Apache-2.0 |  |  |
| [Zephyr in-tree MAX30009 driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/adi/max30009) | Zephyr driver for the ADI/Maxim MAX30009 bioimpedance AFE with trigger and RTIO streaming support. | eda, respiration | Apache-2.0 |  |  |
| [Zephyr in-tree MAX30101 driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/maxim/max30101) | Zephyr sensor driver for the Maxim MAX30101 PPG front end: configures LEDs and reads red, IR and green samples through the sensor API. | ppg-raw | Apache-2.0 |  |  |
| [Zephyr in-tree MAX30210 driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/adi/max30210) | Zephyr driver for the ADI MAX30210 high-accuracy digital temperature sensor, suited to skin temperature on wearables. | skin-temperature | Apache-2.0 |  |  |
| [Zephyr in-tree MAX32664C driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/adi/max32664c) | Zephyr driver for the MAX32664C biometric sensor hub: algorithm reports for heart rate and SpO2, raw-mode PPG, firmware loader over I2C. | heart-rate, ppg-raw, accelerometer, spo2 | Apache-2.0 |  |  |
| [Zephyr in-tree MLX90632 driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/melexis/mlx90632) | Zephyr driver for the Melexis MLX90632 infrared thermometer, giving object and ambient temperature. | skin-temperature | Apache-2.0 |  |  |
| [Zephyr in-tree STS4x driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/sensirion/sts4x) | Zephyr driver for Sensirion STS4x digital temperature sensors. | skin-temperature | Apache-2.0 |  |  |
| [Zephyr in-tree TMP11x driver](https://github.com/zephyrproject-rtos/zephyr/tree/main/drivers/sensor/ti/tmp11x) | Zephyr driver for TI TMP116/TMP117 high-accuracy digital temperature sensors with alert trigger. | skin-temperature | Apache-2.0 |  |  |
| [ZSBand AFE4900 driver](https://github.com/walidbadar/ZSband/blob/main/drivers/sensor/afe4900/afe4900.c) | Zephyr driver for TI's AFE4900 optical front end, written for custom firmware on the Xiaomi Mi Band 4. | Xiaomi Mi Band 4 | Apache-2.0 |  |  |
| [ZSWatch BMI270 Zephyr driver](https://github.com/ZSWatch/ZSWatch/tree/main/app/drivers/sensor/bmi270) | Zephyr sensor driver from ZSWatch wrapping Bosch's BMI270 API to expose step counter, wrist gestures and activity on top of raw IMU data. | ZSWatch | GPL-3.0 |  |  |

## Watches

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [OV-Watch](https://github.com/No-Chicken/OV-Watch) | STM32F411 smartwatch with heart-rate and motion sensing, published with EasyEDA PCB files, Gerbers and 3D case. | OV-Watch | GPL-3.0 | 2.6k | 2026-05 |
| [Sensor Watch](https://github.com/joeycastillo/Sensor-Watch) | Replacement board for the Casio F-91W built on a SAM L22, with add-on sensor boards and open firmware. | Sensor Watch, Casio F-91W, Sensor Watch (Casio F-91W board), Sensor Watch Pro | CC-BY-SA-4.0 | 2.1k | 2026-12 |
| [LilyGO T-Watch](https://github.com/Xinyuan-LilyGO/TTGO_TWatch_Library) | Library, examples and schematics for LilyGO's ESP32 T-Watch family with BMA423 step counter and haptics. | LilyGO T-Watch 2020, T-Watch S3, LilyGO T-Watch 2020 V1/V2/V3, LilyGO T-Watch 2021, LilyGO T-Watch S3 | MIT | 1.1k | 2026-01 |
| [open-watch](https://github.com/SMotlaq/open-watch) (quiet) | STM32F030 smartwatch with MAX30102 pulse oximetry and MPU6050 motion, designed in Altium with case CAD. | open-watch | MIT | 271 | 2023-04 |
| [Open-Smartwatch Light](https://github.com/Open-Smartwatch/open-smartwatch-light) (quiet) | KiCad schematic, board and Gerbers for the ESP32 Open-Smartwatch light edition. | Open-Smartwatch | GPL-3.0 | 250 | 2021-04 |
| [Open-Smartwatch GPS](https://github.com/Open-Smartwatch/open-smartwatch-gps) | KiCad design for the GPS edition of Open-Smartwatch; never released because the chosen GPS module failed. | Open-Smartwatch GPS | GPL-3.0 | 243 | 2025-06 |
| [ESP8266 smartwatch](https://github.com/Jeija/esp8266-smartwatch) (quiet) | Hobby ESP8266 watch with an MPU9250 motion sensor, KiCad board and Gerbers. | esp8266-smartwatch | unknown | 233 | 2016-03 |
| [Watchy hardware](https://github.com/sqfmi/watchy-hardware) | KiCad design of Watchy, an ESP32 e-paper watch with a step-counting accelerometer. | Watchy | MIT | 232 | 2026-01 |
| [Gateway Smartwatch](https://github.com/RoboticWorx/Gateway-Smartwatch) | ESP32 smartwatch combining BME680, ICM-42670 IMU, MCP3427 ADC and a time-of-flight sensor, with build files. | Gateway Smartwatch | unknown | 216 | 2025-06 |
| [ZSWatch Watch DevKit hardware](https://github.com/ZSWatch/Watch-DevKit-HW) | Larger development board carrying the same nRF5340 and sensors as the ZSWatch, for firmware work without the watch case. | ZSWatch DevKit | GPL-3.0 | 189 | 2026-10 |
| [Yatchy](https://github.com/Szybet/Yatchy) | Watchy-inspired DIY e-paper watch redesign with USB-C and fixes to known Watchy issues. | Yatchy | unknown | 187 | 2026-09 |
| [HealthyPi Move](https://github.com/Protocentral/healthypi-move-hw) | Open watch-format vital-signs monitor with wrist and finger PPG, ECG, skin temperature and IMU on an nRF5340. | HealthyPi Move | MIT | 166 | 2025-12 |
| [Triangulate ES_01 watch](https://github.com/sandgum/Triangulate-ES_01-Watch) | 5 mm thin ESP32-S3 watch with e-ink plus OLEDs, MAX30102, BHI260AP and BMP585. | ES_01 | unknown | 23 | 2026-04 |
| [SMA-Q2 replacement board](https://github.com/BigCorvus/SMA-Q2_replacement_board_v2) (quiet) | nRF52840 replacement mainboard that turns the SMA-Q2 smartwatch into an open device. | SMA-Q2 | unknown | 18 | 2020-02 |
| [nRF52 Smartwatch](https://github.com/FleshdeckTV/nRF52-Smartwatch) (quiet) | nRF52840 watch with BMA423 accelerometer and MAXM86146 optical module; author paused work due to the war in Ukraine. | nRF52 Smartwatch | GPL-3.0 | 15 | 2022-04 |
| [Crabit](https://github.com/cusrul/Crabit) | Dual-chip hackable watch with STM32L432, sensors, games and a phone app; Altium hardware sources. | Crabit | GPL-3.0 | 12 | 2026-12 |
| [DIY Smart Watch (ATmega32U4)](https://github.com/AFLProjects/DIY-Smart-Watch) (quiet) | ATmega32U4 hobby smartwatch with KiCad board, Gerbers and case. | DIY Smart Watch | unknown | 12 | 2022-01 |
| [ZSWatch watch hardware](https://github.com/ZSWatch/Watch-HW) | KiCad sources, Gerbers, BOM and case CAD for the ZSWatch nRF5340 smartwatch running Zephyr. | ZSWatch | GPL-3.0 | 12 | 2026-10 |
| [Physarum smartwatch](https://github.com/humancomputerintegration/integrating-living-organisms) | SAMD21 research smartwatch that keeps a living slime mould, from an HCI paper on care-based interaction. | Physarum Smartwatch | MIT | 9 | 2025-08 |
| [K-Watch](https://github.com/SonDinh23/K-Watch) | nRF52840 Zephyr watch kit with BMP581 barometer, LSM6DSL IMU and a memory-in-pixel display. | K-Watch | GPL-3.0 | 6 | 2026-03 |
| [ExpWatch](https://github.com/lamunuwa/diy-smartwatch) | ESP32 wearable platform with MAX30100 pulse oximetry, published as Gerbers, schematic PDF and BOM. | ExpWatch | MIT | 5 | 2026-11 |
| [OpenTimeWatch-1](https://github.com/OpenTimeWatch-Project/OpenTimeWatch-1) | ESP32-S3 DIY smartwatch with MPU6050 motion sensor running OpenTimeWatch OS. | OpenTimeWatch-1 | MIT | 5 | 2026-01 |
| [Schrodinger-Clock PCB watch](https://github.com/nithinmathewjoji/Schrodinger-Clock-PCB-Watch-) | Open KiCad design of an ESP32-S3 smartwatch PCB with RTC, display, buzzer and Li-Po charging. |  | MIT | 5 | 2025-04 |
| [TrackWatch ESP32 smartwatch](https://github.com/Zeyad-101/TrackWatch-ESP32-Smart-Health-Monitoring-System) | ESP32 smartwatch prototype reading heart rate, temperature and motion to an OLED. | MAX30102, MPU6050, DS18B20 | MIT | 5 | 2026-03 |
| [MakerWatch](https://github.com/atiaisaac/MakerWatch) | Zephyr nRF52840 maker smartwatch with a MAX32664 biometric hub. | MakerWatch | GPL-3.0 | 4 | 2026-05 |
| [TeenOpenWatch](https://github.com/crazyscientists1436/TeenOpenWatch) | Open ESP32 smartwatch build with 3D-printed case and Blynk app. |  | MIT | 4 | 2026-08 |
| [ESP32 smartwatch PCB](https://github.com/timbitss/esp32-smartwatch-pcb) (quiet) | Hobby ESP32 smartwatch board in KiCad with Gerbers and case model. | ESP32 smartwatch | unknown | 3 | 2021-09 |
| [G-Watch Paris](https://github.com/TurtleWhal/GWatch-Paris) | Third revision of the open G-Watch ESP32-S3 smartwatch hardware, running LVGL. |  | unknown | 3 | 2026-10 |
| [RP2040 SOS band](https://github.com/abhinav937/RP2040_SOS_band) (quiet) | RP2040 wrist device with accelerometer, GPS and cellular module for emergency alerts. | RP2040 SOS band | unknown | 3 | 2023-10 |
| [ESP32-S3 multisensor smartwatch](https://github.com/manishpokhriyal-siliconarch/esp32s3-multisensor-smartwatch) | Compact ESP32-S3 smartwatch PCB with MAX30102 pulse oximetry. | ESP32-S3 multisensor smartwatch | MIT | 2 | 2026-05 |
| [RP2040 smartwatch PCB](https://github.com/MiscellaneousEngineer/RP2040-SM-PCB) | RP2040 smartwatch with MAX30100, MPU6050 and BME680, published as Gerbers, CAD and BOM. | RP2040 smartwatch | unknown | 2 | 2026-08 |
| [Cyberwatch](https://github.com/ttankbuster/Cyberwatch) | Extensible ESP32 smartwatch built from scratch with a small Lua-scriptable OS. | Cyberwatch | MIT | 1 | 2026-10 |
| [KUT-1](https://github.com/jemkox/kut-1) | Smartwatch built around the author's own RISC-V CPU on an FPGA, with ESP32-S3, MAXM86161 PPG and MAX30208 temperature. | KUT-1 | MIT | 1 | 2026-12 |
| [Quectowatch](https://github.com/edatki/Quectowatch) (quiet) | STM32WB55 hobby smartwatch with KiCad board, Gerbers, case CAD and firmware. | Quectowatch | unknown | 1 | 2024-10 |
| [ESAP Smartwatch firmware](https://github.com/ESAP-Smartwatch/firmware) (quiet) | Hardware design files for Purdue's open student smartwatch. | ESAP Smartwatch | GPL-3.0 | 0 | 2021-04 |
| [Hextech Watch](https://github.com/PedroFernandesSpark/TCC_EMBARCADO) | ESP32 wearable firmware for PPG capture with MAX30102/MAX30105, certified by OSHWA as a student watch project. | Hextech Watch | unknown | 0 | 2025-12 |
| [Bangle.js 2](https://www.espruino.com/Bangle.js2) | JavaScript-programmable nRF52840 smartwatch with optical heart rate, accelerometer and barometer; apps load over Web Bluetooth. | Bangle.js 2 | docs-only |  |  |
| [casio-mod](https://gitlab.com/matarchor/casio-mod) | Hardware mod that adds smart communication features to a Casio F-91W. | Casio F-91W | unknown |  |  |
| [Flexible Smartwatch](https://hackaday.io/project/21581-flexible-smartwatch) | 2.5 mm thick flexible e-ink smartwatch with BLE and health sensors, documented on Hackaday.io. | Flexible Smartwatch | unknown |  |  |
| [HealthyPi Move](https://certification.oshwa.org/in000052.html) | Open-source watch-form biometric monitor for ECG, heart rate, HRV, PPG, SpO2, blood pressure trends and respiration. | HealthyPi Move | CC-BY-SA-4.0 |  |  |
| [HealthyPi Move smartwatch](https://certification.oshwa.org/in000073.html) | Open-source smartwatch build of HealthyPi Move, with ECG, PPG, SpO2, EDA and blood-pressure trend monitoring. | HealthyPi Move | CC-BY-SA-4.0 |  |  |
| [Hextech Watch](https://certification.oshwa.org/br000020.html) | Low-cost open-source wearable heart rate device that streams raw PPG data over Bluetooth Low Energy. | heart-rate, ppg-raw | CC-BY-SA-4.0 |  |  |
| [PineTime](https://wiki.pine64.org/wiki/PineTime) | Low-cost nRF52832 smartwatch sold as a hackable dev kit and sealed unit; community firmware replaces the stock OS. | PineTime | unknown |  |  |

## Research platforms

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [HealthyPi v3](https://github.com/Protocentral/protocentral-healthypi-v3) | Raspberry Pi HAT that turns the Pi into an ECG, respiration, SpO2 and temperature monitor; the first HealthyPi. | HealthyPi v3 | unknown | 226 | 2024-12 |
| [OpenEarable 2](https://github.com/OpenEarable/open-earable-2) | Open-source ear-based sensing platform with true wireless audio, for AI sensing applications. | OpenEarable 2 | unknown | 196 | 2026-12 |
| [EmotiBit](https://github.com/EmotiBit/EmotiBit_Docs) | Feather-format wearable research sensor for PPG, EDA, temperature and 9-axis motion, with open firmware and tools. | EmotiBit | MIT | 102 | 2026-10 |
| [HealthyPi 5](https://github.com/Protocentral/protocentral_healthypi_5) | Raspberry Pi HAT-sized vital-signs board streaming ECG, respiration, PPG, SpO2 and temperature over USB, BLE or Wi-Fi. | HealthyPi 5 | CERN-OHL-P-2.0 | 81 | 2026-07 |
| [Shimmer3 firmware](https://github.com/ShimmerResearch/shimmer3-firmware) | Firmware source for Shimmer3 research sensors (IMU, ECG/EMG, GSR) for Code Composer Studio. | Shimmer3 | unknown | 63 | 2026-12 |
| [HealthyPi v4](https://github.com/Protocentral/protocentral_healthypi_v4) (quiet) | Raspberry Pi HAT or standalone ESP32 vital-signs monitor with ADS1292R ECG/respiration, AFE4400 SpO2 and MAX30208 temperature. | HealthyPi v4 | unknown | 55 | 2023-11 |
| [MetaWear C++ SDK](https://github.com/mbientlab/MetaWear-SDK-Cpp) (archived) | Platform-agnostic SDK for MbientLab MetaWear IMU sensor boards. | MetaWear | unknown | 47 | 2025-05 |
| [Unfolding Space glove](https://github.com/jakobkilian/unfolding-space) (quiet) | Open-source wearable glove that gives blind users haptic feedback about the depth around them. |  | MIT | 13 | 2022-02 |
| [wulpus-pro-max](https://github.com/Sergio5714/wulpus-pro-max) | Open multi-mode, ultra-low-power wearable ultrasound platform hardware. |  | unknown | 13 | 2026-11 |
| [ST SensorTile.box data logging pack](https://github.com/STMicroelectronics/fp-sns-datalog1) | ST function pack for logging any mix of sensors and microphone on SensorTile.box-class boards. | SensorTile.box | unknown | 10 | 2024-12 |
| [PPG_PCG_ECG_signal_STM32](https://github.com/LuongHuuPhuc/PPG_PCG_ECG_signal_STM32) | Firmware for a low-cost multimodal monitor that reads PPG and ECG from MAX30102 and AD8232 sensors on an STM32. | MAX30102, AD8232 | MIT | 7 | 2026-07 |
| [heart-sensor](https://github.com/maximtrp/heart-sensor) (quiet) | Arduino heart-rate sensor code for reading and processing a pulse signal, with Go and Python parts. | heart-rate | GPL-3.0 | 6 | 2021-05 |
| [Life-UnderWear](https://github.com/Richard-Valenz/Life-UnderWear) (quiet) | Arduino IoT wearable with heart-rate sensing, aimed at people with disabilities. | heart-rate | unknown | 6 | 2024-01 |
| [Synchronisation-Wand](https://github.com/YuxuanHan0326/Synchronisation-Wand) | ESP32-S3 hardware for synchronising wearable IMUs using magnetometers. | accelerometer, gyroscope | Apache-2.0 | 6 | 2026-07 |
| [BFRBSys](https://github.com/xtnctx/BFRBSys) | Wrist-worn Arduino Nano 33 BLE Sense device and monitoring system for body-focused repetitive behaviour. | Arduino Nano 33 BLE Sense | Apache-2.0 | 5 | 2025-10 |
| [LifeGuard](https://github.com/evansachie/LifeGuard) | Wearable health and environment monitor on a Nicla Sense ME board, with motion detection and alerts. | Nicla Sense ME | MIT | 5 | 2026-12 |
| [PoochPak](https://github.com/mayorquinmachines/PoochPak) (quiet) | Smart dog vest that collects biometrics over a cellular link and runs object recognition. |  | unknown | 5 | 2018-01 |
| [Smart cloth health monitor](https://github.com/Joel-T-George/Smart-Cloth-Based-on-Wearable-Device-for-Health-Monitoring-with-IoT-Connectivity) (quiet) | Wearable smart cloth with ESP32 that streams bio-signals to a server for live viewing. |  | MIT | 5 | 2024-10 |
| [Smart hand-band for dementia care](https://github.com/Noora-Alhajeri/Wearable-IoT-Based-Device-for-Critical-Care-Alzheimer-s-Patients) | ESP32 hand-band with GPS tracking, fall detection and caregiver alerts, using Firebase. | accelerometer, gps | MIT | 5 | 2025-03 |
| [Unfolding Space glove hardware](https://github.com/jakobkilian/unfolding-space-hardware) (quiet) | PCB and hardware design for a haptic glove that helps blind users sense depth. |  | unknown | 5 | 2024-04 |
| [BITalino (r)evolution firmware](https://github.com/BITalinoWorld/firmware-bitalino-revolution) (quiet) | Firmware source for BITalino (r)evolution, a low-cost biosignal kit for ECG, EMG, EDA, EEG and motion. | BITalino | GPL-3.0 | 3 | 2020-09 |
| [HealthyPi 6](https://github.com/Protocentral/protocentral_healthypi6_hardware) | Standalone STM32H757 vital-signs monitor with ADS1294R ECG, AFE4400 PPG, BMI323 IMU and a modular expansion bus. | HealthyPi 6 | CERN-OHL-P-2.0 | 3 | 2026-09 |
| [smarthealth-ai](https://github.com/Eashan4/smarthealth-ai) | Wearable ESP32 system with MPU6050 and MAX30102 sensors that classifies falls, tremor and vitals with a neural network. | MPU6050, MAX30102 | MIT | 3 | 2026-11 |
| [SYNAPSE-24](https://github.com/AlessioBrillo/SYNAPSE-24) | Planned 24/7 multimodal wearable with continuous PPG and IMU plus rest-time EEG and fNIRS, with edge AI. | SYNAPSE-24 | AGPL-3.0 | 2 | 2026-12 |
| [ScientISST SENSE firmware](https://github.com/scientisst/scientisst-sense-firmware) | Firmware for the ESP32 ScientISST SENSE biosignal board used in biomedical engineering teaching. | ScientISST SENSE | MIT | 1 | 2025-02 |
| [Arduino Nicla Sense ME](https://docs.arduino.cc/hardware/nicla-sense-me) | Tiny board with BHI260AP smart IMU, BMM150, BMP390 and BME688, documented with schematics and STEP/STL files. | Nicla Sense ME | unknown |  |  |
| [CogWatch](https://osf.io/szuyw) | Open platform for monitoring physiological indicators of cognitive load. | CogWatch | unknown |  |  |
| [Lvital pregnancy vitals monitor](https://doi.org/10.1016/j.ohx.2022.e00276) | Low-cost continuous vital-signs monitor for pregnant women. | Lvital | unknown |  |  |
| [Movesense device library](https://bitbucket.org/movesense/movesense-device-lib) | SDK for writing custom firmware for Movesense sensors, which expose ECG, IMU, heart rate and temperature APIs. | Movesense, Movesense MD, Movesense Flash | unknown |  |  |
| [Nextion vital sign device](https://certification.oshwa.org/id000012.html) | Research vital-sign monitor design covering blood pressure, respiration, heart rate and SpO2 sensing. | heart-rate, spo2, respiration, blood-pressure | CC-BY-SA-4.0 |  |  |
| [On-Body Haptics](https://zenodo.org/doi/10.5281/zenodo.18665328) | Open hardware, firmware and software for wearable haptic feedback driven by OSC messages. |  | MIT |  |  |
| [Seeed XIAO nRF52840 Sense](https://wiki.seeedstudio.com/XIAO_BLE) | Thumb-sized nRF52840 board with LSM6DS3TR-C IMU and PDM microphone, common in DIY wearables and AI pendants. | XIAO nRF52840 Sense | unknown |  |  |
| [SensWear](https://certification.oshwa.org/fi000005.html) | Open modular wearable platform with swappable PPG, IMU and temperature boards for rings and wristbands. | SensWear | CC-BY-SA-4.0 |  |  |
| [SPEC-P6 wearable PPG platform](https://zenodo.org/doi/10.5281/zenodo.22048826) | Open-source wearable retro-auricular PPG system with 3D-printable hardware and a Python acquisition GUI. | ppg-raw | MIT |  |  |
| [UFBGA micro-board for wearables](https://doi.org/10.1016/j.ohx.2022.e00281) | Open-source UFBGA micro-board meant as the core of small wearables. | UFBGA µ-board | unknown |  |  |
| [Vital-sign device with Nextion display](https://doi.org/10.17605/OSF.IO/XZKTP) | Research vital-signs device measuring NIBP, temperature, respiration, pulse and SpO2. | vital sign device | unknown |  |  |

## Biopotential boards

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [BioAmp EXG Pill](https://github.com/upsidedownlabs/BioAmp-EXG-Pill) (quiet) | 2.5 x 1 cm analogue front end that records ECG, EMG, EOG or EEG into any microcontroller ADC. | BioAmp EXG Pill | unknown | 461 | 2024-08 |
| [OpenBCI Cyton and Daisy](https://github.com/OpenBCI/V3_Hardware_Design_Files) (quiet) | Design files for OpenBCI's eight-channel Cyton board and the Daisy add-on for 16 channels of EEG, EMG or ECG. | OpenBCI Cyton, Daisy | CC-BY-SA-4.0 | 232 | 2023-02 |
| [OpenBCI Ganglion](https://github.com/OpenBCI/Ganglion_Hardware_Design_Files) (quiet) | KiCad files for OpenBCI's four-channel BLE biosensing board. | OpenBCI Ganglion | CC-BY-SA-4.0 | 93 | 2023-12 |
| [ADS1298 breakout (Feuer)](https://github.com/adamfeuer/ADS1298-breakout) (quiet) | Breakout for the TI ADS1294/6/8 eight-channel biopotential converters. | ADS1298 | CC-BY-SA-3.0 | 50 | 2019-04 |
| [Single-lead ECG acquisition and arrhythmia classifier](https://github.com/manideep2510/ECG-acquisition-classification) (quiet) | Arduino single-lead ECG acquisition paired with a deep-learning arrhythmia classifier. | Arduino | Apache-2.0 | 44 | 2022-12 |
| [BioAmp v1.5](https://github.com/upsidedownlabs/BioAmp-v1.5) (quiet) | Single-chip biopotential amplifier compatible with Backyard Brains Spike Recorder. | BioAmp v1.5 | CERN-OHL-S-2.0 | 43 | 2023-03 |
| [protocentral_healthypi_5_firmware](https://github.com/Protocentral/protocentral_healthypi_5_firmware) | Arduino firmware and library for the ProtoCentral HealthyPi 5. | HealthyPi 5 | MIT | 29 | 2026-11 |
| [Portable WiFi ECG monitor](https://github.com/reubn/ecg) (quiet) | Portable WiFi ECG monitor built on the AD8232 sensor and an ESP8266. | AD8232, ESP8266 | unknown | 28 | 2023-01 |
| [nRF5x Biosensing Boards](https://github.com/joshbrew/nRF5x-Biosensing-Boards) | nRF52 and nRF53 biosensing board prototypes with ADS131 front ends: Eagle files, Gerbers and firmware. | ppg-raw, ecg, eeg, emg | AGPL-3.0 | 27 | 2026-10 |
| [NRF52_Smart_ECG_PPG_example](https://github.com/AxDen-Dev/NRF52_Smart_ECG_PPG_example) (quiet) | nRF52 BLE ECG and PPG example on MAX30003. | MAX30003 | unknown | 23 | 2022-03 |
| [SYNAPSE (Neuphony)](https://github.com/Neuphony/EXG-Synapse) (quiet) | ESP32 ExG board for EEG, ECG and EMG from Neuphony. | SYNAPSE | CERN-OHL-S-2.0 | 21 | 2024-05 |
| [BioRec-One](https://github.com/chirpyjay/BioRec-One) | Single-channel biopotential recorder with a fully discrete analogue front end, for teaching. | BioRec-One | CERN-OHL-P-2.0 | 16 | 2026-05 |
| [BioSignals (Grassin)](https://github.com/CGrassin/biosignals) (quiet) | Work-in-progress multi-channel 24-bit acquisition system for EMG, ECG and EEG with 3D-printed electrodes. | BioSignals | MIT | 16 | 2023-04 |
| [AD8232 ECG acquisition board](https://github.com/GGChe/ECG-Data-Acquisition-Board-AD8232) (quiet) | Thesis project for a home-built ECG acquisition board using the AD8232 front end. | AD8232 | unknown | 14 | 2022-09 |
| [BIO_SENSOR](https://github.com/DoctorTag/BIO_SENSOR) (quiet) | Hardware and software for a bio-sensor board that records ECG, PPG, respiration and motion. | ppg-raw, ecg, accelerometer, respiration | BSD-3-Clause | 14 | 2022-07 |
| [s1-ecg-demo](https://github.com/siliconwitchery/s1-ecg-demo) (quiet) | Open board built on the AD8232 ECG front end for deploying and testing ECG algorithms. | AD8232 | CERN-OHL-P-2.0 | 14 | 2022-12 |
| [ADS1298 breakout (Open Electronics Lab)](https://github.com/OpenElectronicsLab/ads1298-breakout) (quiet) | Hand-solderable ADS1298 breakout with anti-aliasing filters for ECG and EEG work. | ADS1298 | CERN-OHL-1.1 | 9 | 2014-06 |
| [OpenEarable ExG](https://github.com/OpenEarable/open-earable-ExG) | Ear-worn biopotential add-on from the OpenEarable group: EasyEDA schematic and board files and Fusion and STL case files. | eeg, emg | unknown | 8 | 2026-11 |
| [EEG32 board](https://github.com/rickb3n/EEG32) | Open ESP32 board with an ADS1118 converter for EEG and ECG acquisition. | ESP32, ADS1118 | MIT | 6 | 2025-03 |
| [Spiker:Bit MakeCode extension](https://github.com/BackyardBrains/pxt-spikerbit) | MakeCode extension for a micro:bit biosignal board that records EMG, EEG and ECG. | Spiker:Bit | MIT | 6 | 2025-10 |
| [Alcmaeon One](https://github.com/alcmaeon-labs/alcmaeon-one) | Eight-channel wireless ADS1299 board recording EEG, EMG and ECG over BLE or Wi-Fi with SD logging. | Alcmaeon One | unknown | 5 | 2026-12 |
| [CONVEY biosignal front end](https://github.com/kennito2035/convey) | Patient-isolated eight-channel ADS1299 front end with ESP32-S3 and ICM-42688 on a 64 mm board. | CONVEY | CERN-OHL-S-2.0 | 5 | 2026-08 |
| [SA-ECG_AD8233_Single-Arm_ECG](https://github.com/Mic-Tsai/SA-ECG_AD8233_Single-Arm_ECG) (quiet) | Single-arm ECG sensor board built on the AD8233 front end with an ESP8266. | ecg | MIT | 5 | 2020-12 |
| [Three-point Arduino ECG](https://github.com/arhangoyal/Electrocardiogram) (quiet) | Arduino build that records a three-electrode electrocardiogram. | Arduino | unknown | 5 | 2021-05 |
| [Cardia](https://github.com/nisamaasoglu/Cardia) | Single-lead ECG monitor on an AD8232 and Arduino, streaming heart rate to a web dashboard. | heart-rate, ecg | MIT | 3 | 2026-11 |
| [ADS1292R ECG and respiration shield](https://certification.oshwa.org/in000001.html) | Breakout board for the ADS1292R front end that adds ECG and respiration measurement to a microcontroller. | ecg, respiration | CC-BY-SA-4.0 |  |  |
| [BioAmp](https://certification.oshwa.org/in000019.html) | Single-chip biopotential amplifier that records EMG, ECG, EOG and EEG signals from electrodes on the body. | ecg, eeg, emg | CC-BY-SA-4.0 |  |  |
| [Ganglion](https://certification.oshwa.org/us000081.html) | Four-channel wireless biosensing board for EEG, EMG and ECG recording. | ecg, eeg, emg | CC-BY-SA-4.0 |  |  |
| [HealthyPi 5](https://certification.oshwa.org/in000046.html) | Open-source development board for exploring biosignals, including ECG and SpO2. | HealthyPi 5 | CC-BY-SA-4.0 |  |  |
| [HealthyPi ECG, respiration and SpO2 HAT](https://certification.oshwa.org/in000005.html) | Raspberry Pi HAT that adds ECG, respiration and pulse oximetry measurement to a Raspberry Pi 3. | ecg, spo2, respiration | CC-BY-SA-4.0 |  |  |
| [HealthyPi v4](https://certification.oshwa.org/in000010.html) | Open-source vital-signs board measuring ECG, heart rate, HRV, respiration, SpO2 and body temperature. | HealthyPi 4 | CC-BY-SA-4.0 |  |  |
| [Neuphony SYNAPSE](https://certification.oshwa.org/in000049.html) | Hexagonal analog front-end chip for recording ECG, EEG, EOG and EMG biopotentials from the body. | ecg, eeg, emg | CC-BY-SA-4.0 |  |  |

## ECG

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Open cardiography device](https://github.com/MilosRasic98/OpenCardiographySignalMeasuringDevice) | Research ECG and cardiography signal recorder built around AD8232 and INA826 stages. | Open cardiography device | GPL-3.0 | 389 | 2025-09 |
| [SparkFun AD8232 heart rate monitor](https://github.com/sparkfun/AD8232_Heart_Rate_Monitor) (quiet) | Single-lead analogue ECG breakout on the AD8232, the board most hobby ECG builds start from. | AD8232 | CC-BY-SA-3.0 | 229 | 2024-11 |
| [ProtoCentral ADS1292R shield](https://github.com/Protocentral/ADS1292rShield_Breakout) | Arduino shield and breakout for the TI ADS1292R two-channel ECG and respiration front end. | ADS1292R | CERN-OHL-P-2.0 | 63 | 2026-10 |
| [ECG and SpO2 monitor (ADS1293/AFE4400)](https://github.com/jingjie-li/ECGMonitor) (quiet) | Student ECG and SpO2 monitor combining TI ADS1293 and AFE4400 front ends. | ADS1293, AFE4400 | MIT | 55 | 2023-06 |
| [ProtoCentral MAX86150 ECG and PPG](https://github.com/Protocentral/protocentral_max86150_ecg_ppg) | Breakout for the MAX86150, which reads ECG and two-wavelength PPG from one chip. | MAX86150 | CERN-OHL-P-2.0 | 43 | 2025-04 |
| [MobilECG II](https://github.com/openmeddev/MobilECG-II) (quiet) | Preliminary schematic of an open clinical-grade Holter ECG. | MobilECG II | unknown | 34 | 2014-10 |
| [Upside Down Labs ADS1292R breakout](https://github.com/upsidedownlabs/ADS1292R-Breakout) (quiet) | Two-channel ECG plus respiration breakout around the TI ADS1292R. | ADS1292R | CERN-OHL-S-2.0 | 18 | 2021-01 |
| [olimex-arduino-ecg-and-heart-rate-variability](https://github.com/Yleisnero/olimex-arduino-ecg-and-heart-rate-variability) (quiet) | Arduino sketch that records an ECG with an Olimex EKG shield and computes heart rate variability. | Olimex EKG-EMG shield, Arduino Uno | MIT | 15 | 2022-11 |
| [Open Hardware Holter Monitor](https://github.com/OpenElectronicsLab/OpenHardwareHolterMonitor) (quiet) | Early-stage open ECG Holter recorder from the Open Electronics Lab. | OpenHardwareHolterMonitor | GPL-3.0 | 10 | 2021-02 |
| [ProtoCentral ADS1293 breakout](https://github.com/Protocentral/protocentral_ads1293) | Three-channel 24-bit multi-lead ECG breakout on the TI ADS1293. | ADS1293 | CERN-OHL-P-2.0 | 10 | 2026-08 |
| [Heart BioAmp Candy](https://github.com/upsidedownlabs/Heart-BioAmp-Candy) (quiet) | Candy-sized analogue ECG amplifier for students and researchers. | Heart BioAmp Candy | CERN-OHL-S-2.0 | 9 | 2024-11 |
| [ProtoCentral MAX30001 breakout](https://github.com/Protocentral/protocentral_max30001) (quiet) | ECG and bioimpedance (respiration) breakout built on the MAX30001. | MAX30001 | CERN-OHL-P-2.0 | 9 | 2022-10 |
| [ECG-Arrhythmia-Detection](https://github.com/Arindam111123/ECG-Arrhythmia-Detection) | Low-cost ESP32 and AD8232 ECG monitor with FIR and IIR filters that flags tachycardia, bradycardia and irregular R-R intervals. | ESP32, AD8232 | unknown | 3 | 2026-05 |
| [HeartyBadge](https://github.com/Protocentral/HeartyBadge) (quiet) | DEFCON 26 badge version of HeartyPatch that records ECG and derives HRV. | HeartyBadge | GPL-3.0 | 3 | 2018-09 |
| [ProtoCentral tinyECG MAX30001](https://github.com/Protocentral/protocentral_tinyecg_max30001) | Tiny ESP32-C3 module with MAX30001G for single-lead ECG and respiration. | MAX30001G | unknown | 3 | 2025-04 |
| [12-lead Holter monitor](https://github.com/kumarveluru/12-Lead-Holter-Monitor) | ESP32-S3 and ADS1298 twelve-lead Holter design using ten electrodes. | 12-lead Holter | MIT | 2 | 2026-05 |
| [AD8232 stamp board](https://github.com/nwasr/Stamp-Board-of-AD8232) | Compact KiCad 9 stamp board of the AD8232 following the datasheet's reference circuit. | AD8232 | MIT | 2 | 2025-03 |
| [Nervous ECG](https://github.com/sensors-inl/Nervous-ECG) | ECG acquisition board with firmware from the INL sensors group. | Nervous ECG | MIT | 2 | 2025-03 |
| [ProtoCentral ST1VAFE3BX breakout](https://github.com/Protocentral/protocentral_st1vafe3bx_hardware) | Breakout for ST's ST1VAFE3BX, a biopotential front end combined with a three-axis accelerometer. | ST1VAFE3BX | CERN-OHL-P-2.0 | 2 | 2026-06 |
| [AD8232 mini board](https://github.com/EObianom/AD8232_Board) | Small AD8232 ECG front end in KiCad meant to drop into wearables. | AD8232 | unknown | 1 | 2026-04 |
| [ECG teaching board](https://github.com/emptydave/ecg_teaching_board) | Educational biosignal board for teaching electrophysiology. | ecg_teaching_board | CERN-OHL-W-2.0 | 1 | 2026-03 |
| [ProtoCentral easyECG](https://github.com/Protocentral/protocentral_easyecg_hardware) | Single-lead ECG breakout on I2C/Qwiic built from discrete INA333 stages instead of one AFE chip. | INA333 | CERN-OHL-P-2.0 | 1 | 2026-11 |
| [ProtoCentral MAX30003 breakout](https://github.com/Protocentral/protocentral_max30003_hardware) | Single-lead ECG breakout built on the MAX30003 with on-chip R-to-R detection. | MAX30003 | CERN-OHL-P-2.0 | 1 | 2026-10 |
| [ECG_Belt](https://github.com/Repsejs/ECG_Belt) | Firmware and GUI for an ECG chest belt. | ecg | MIT | 0 | 2026-04 |
| [Embedded single-channel ECG AF detector](https://zenodo.org/record/4560263) | ESP32 firmware source for a stand-alone patch that detects atrial fibrillation from single-channel ECG. | MAX30003, ESP32 | BSD-2-Clause |  |  |
| [MAX30001 ECG and bioimpedance breakout](https://certification.oshwa.org/in000038.html) | Breakout for the MAX30001 front end, giving ECG waveforms and respiration from bioimpedance. | ecg, respiration | CC-BY-SA-4.0 |  |  |
| [MAX30003 single-lead ECG breakout](https://certification.oshwa.org/in000004.html) | Breakout for the MAX30003 single-lead ECG chip with R-R detection, aimed at wearable ECG. | ecg | CC-BY-SA-4.0 |  |  |
| [Mobile cardiac monitor](https://certification.oshwa.org/id000013.html) | Portable heart monitor design that combines phonocardiogram and ECG to time systolic and diastolic phases. | ecg | CC-BY-SA-4.0 |  |  |
| [Mobile cardiac monitor (PCG + ECG)](https://osf.io/yxtkj) | Heart monitor combining phonocardiogram and ECG. | mobile cardiac monitor | unknown |  |  |
| [Non-contact ECG with active dry electrodes](https://doi.org/10.1016/j.ohx.2025.e00718) | Open low-cost ECG system that records through clothing with active dry electrodes. | non-contact ECG | unknown |  |  |
| [SparkFun AD8232 heart rate monitor](https://certification.oshwa.org/us000986.html) | Single-lead ECG front-end board for measuring the heart's electrical activity as an analog ECG output. | heart-rate, ecg | CC-BY-SA-4.0 |  |  |
| [uECG wearable ECG sensor](https://certification.oshwa.org/ua000002.html) | Lightweight wireless wearable ECG sensor that streams processed ECG in real time during physical activity. | ecg | CC-BY-SA-4.0 |  |  |

## Pulse oximeters

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [tinyPulsePPG](https://github.com/jeffmer/tinyPulsePPG) (quiet) | ATtiny85 and MAX30102 gadget that shows a live PPG trace with pulse rate and SpO2 estimates. | MAX30102 | Unlicense | 144 | 2020-05 |
| [ProtoCentral AFE4490 oximeter shield](https://github.com/Protocentral/AFE4490_Oximeter) (quiet) | Arduino shield for TI's AFE4490 pulse-oximetry front end with a finger clip probe. | AFE4490 | unknown | 52 | 2020-12 |
| [MAX30102](https://github.com/EriciusX/MAX30102) | STM32F103 firmware for the MAX30102 with OLED display. | MAX30102 | MIT | 37 | 2025-02 |
| [esp32-web-oximeter](https://github.com/createskyblue/esp32-web-oximeter) (quiet) | ESP32 web oximeter on MAX3010x with file system. | MAX3010x | Apache-2.0 | 28 | 2023-01 |
| [Pulse Sensor Amped](https://github.com/WorldFamousElectronics/PulseSensorAmped_Hardware) | Analogue clip-on optical pulse sensor widely used in hobby projects. | Pulse Sensor | CC-BY-SA-4.0 | 19 | 2026-11 |
| [SparkFun pulse oximeter and heart rate sensor](https://github.com/sparkfun/SparkFun_Pulse_Oximeter_Heart_Rate_Sensor) (quiet) | MAX30101 with MAX32664 biometric hub giving heart rate and SpO2 over I2C. | MAX30101, MAX32664 | CC-BY-SA-4.0 | 16 | 2023-03 |
| [ESP8266 MAX30102 pulse meter](https://github.com/har-in-air/ESP8266_MAX30102_SPO2_PULSE_METER) (quiet) | ESP8266 pulse and SpO2 meter with a MAX30102 sensor and a built-in web server. | MAX30102 | unknown | 15 | 2020-06 |
| [STM32F411 PPG pulse monitor](https://github.com/BruceKe365/STM32F411-PPG-Pulse-Monitor) | STM32F411 health monitor with PPG heart rate, SpO2, HRV and an AF-risk prototype, with firmware and PCB files. | heart-rate, hrv, ppg-raw, spo2 | MIT | 13 | 2026-10 |
| [Heart-Rate-and-Pulse-Oximeter](https://github.com/ForatHatem/Heart-Rate-and-Pulse-Oximeter) (quiet) | Hardware design reading a MAXIM HR/SpO2 sensor with an MSP430, sending values to a phone over Bluetooth. | MAXIM HR/SpO2 IC | unknown | 12 | 2023-03 |
| [ESP8266_SPO2_PULSE_LOGGER](https://github.com/har-in-air/ESP8266_SPO2_PULSE_LOGGER) (quiet) | ESP8266 logger showing MAX30102 SpO2 and heart rate on an OLED and logging to Thingspeak. | MAX30102 | unknown | 11 | 2022-12 |
| [MAX30102 PPG sensor](https://github.com/Mic-Tsai/Sensor_PPG_MAX30102) (quiet) | Arduino-based learning project that reads PPG from a MAX30102 optical sensor. | MAX30102 | MIT | 11 | 2020-08 |
| [ProtoCentral OpenOx](https://github.com/Protocentral/protocentral_openox) | Standalone wireless pulse oximeter on AFE4400 and ESP32. | OpenOx | MIT | 10 | 2025-04 |
| [Hybrid](https://github.com/Moderin/Hybrid) (quiet) | Bare-metal STM32 code reading a MAX30100 PPG sensor for HRV research. | MAX30100 | unknown | 7 | 2019-06 |
| [Pulse-Oximeter](https://github.com/ZavierJin/Pulse-Oximeter) (quiet) | Wearable continuous pulse oximeter built on PPG, with a Bluetooth link. | ppg-raw, spo2 | MIT | 6 | 2021-12 |
| [Arduino pulse oximeter](https://github.com/nolantuite/Pulse-Oximeter) (quiet) | Arduino pulse oximeter that reads and displays heart rate and oxygen saturation in real time. | heart-rate, spo2 | unknown | 5 | 2023-01 |
| [ESP8266 MAX30100 wearable monitor](https://github.com/downl2160/heart-monitor-wearable) | ESP8266 and MAX30100 heart-rate and SpO2 monitor with a Blynk dashboard and Python anomaly-detection modules. | MAX30100 | MIT | 5 | 2025-06 |
| [MAX30102 heart-rate and SpO2 monitor](https://github.com/kershrita/Heart-Rate-and-SpO2-measurement) | Arduino Nano build that reads a MAX30102 finger sensor for heart rate and SpO2, with on-device signal processing and an LCD. | MAX30102 | MIT | 4 | 2026-04 |
| [DIY SpO2 KiCad project](https://github.com/Soham3126/DIY-SPO2-KiCAD-Project) | Hobby pulse-oximeter board in KiCad. | DIY SpO2 | unknown | 2 | 2026-04 |
| [ProtoCentral Pulse (MAX30102)](https://github.com/Protocentral/protocentral_pulse_hardware) | Pulse-oximetry and heart-rate breakout built on the MAX30102. | MAX30102 | CERN-OHL-P-2.0 | 1 | 2026-08 |
| [ProtoCentral Pulse Express](https://github.com/Protocentral/protocentral_pulse_express_hardware) | MAX30102 optical sensor paired with a MAX32664 hub that computes heart rate and SpO2 on board. | MAX30102, MAX32664 | CERN-OHL-P-2.0 | 1 | 2026-08 |
| [AFE4490 pulse oximeter shield](https://certification.oshwa.org/in000003.html) | Arduino shield using the AFE4490 front end to measure SpO2 and heart rate. | heart-rate, spo2 | CC-BY-SA-4.0 |  |  |
| [gator:particle micro:bit board](https://certification.oshwa.org/us002364.html) | SparkFun micro:bit accessory with a MAX30102 sensor for SpO2 and heart rate. | heart-rate, spo2 | CC-BY-SA-4.0 |  |  |
| [IoT pulse oximeter (HardwareX)](https://doi.org/10.17605/OSF.IO/SNPFE) | Portable IoT heart-rate and SpO2 pulse oximeter. | IoT pulse oximeter | unknown |  |  |
| [Low-cost pulse oximeter (JOH)](https://doi.org/10.5334/joh.26) | Cost-effective pulse oximeter designed in response to COVID-19. | pulse oximeter | unknown |  |  |
| [MAX30100 pulse oximeter board](https://certification.oshwa.org/in000002.html) | Open medical pulse oximeter board built around the MAX30100 chip, with LEDs and photodiode on one part. | heart-rate, spo2 | CC-BY-SA-4.0 |  |  |
| [MAX86150 PPG and ECG breakout](https://certification.oshwa.org/in000016.html) | Breakout combining SpO2, ECG and heart rate sensing for human vitals monitoring. | heart-rate, ecg, spo2 | CC-BY-SA-4.0 |  |  |
| [OpenOx wireless pulse sensor](https://certification.oshwa.org/in000040.html) | Standalone wireless pulse oximeter on an ESP32 with an AFE4490, giving PPG waveform, heart rate and SpO2. | heart-rate, ppg-raw, spo2 | CC-BY-SA-4.0 |  |  |
| [PPG-EduKit](https://gitlab.com/etrovub/wearables/publications/PPG-EduKit) | Adjustable photoplethysmography board and software for teaching how PPG sensing works. | heart-rate, ppg-raw | BSD-2-Clause |  |  |
| [Pulse Express MAX30102 board](https://certification.oshwa.org/in000022.html) | Breakout with a MAX30102 optical sensor and MAX32664D hub that outputs heart rate from PPG. | heart-rate, ppg-raw | CC-BY-SA-4.0 |  |  |
| [Pulse Sensor Amped](https://certification.oshwa.org/us000075.html) | Optical heart rate sensor board for reading heartbeats in a project. | heart-rate | CC-BY-SA-4.0 |  |  |
| [SparkFun MAX30101 and MAX32664 pulse oximeter](https://certification.oshwa.org/us000755.html) | Qwiic I2C pulse oximeter and heart rate sensor using the MAX32664 hub and MAX30101 optical module. | heart-rate, spo2 | CC-BY-SA-4.0 |  |  |
| [uOxy](https://hackaday.io/project/171106-uoxy-open-source-pulse-oximeter) | Open-source SpO2 pulse oximeter documented on Hackaday.io. | uOxy | unknown |  |  |

## EMG

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [NeurBand](https://github.com/jlcjak/neurband) | Minimal eight-channel surface-EMG wristband with an ADS1298 front end, LSM6DSL IMU and BLE. | NeurBand | unknown | 227 | 2026-12 |
| [uMyo](https://github.com/ultimaterobotics/uMyo) | uMyo wireless EMG sensor design. | uMyo | MIT | 50 | 2026-03 |
| [OpenMuscle forearm band](https://github.com/turfptax/openmuscle) (archived) | ESP32-S2 forearm band that reads muscle movement with pressure sensors to predict finger positions; now continued by the Open-Muscle org. | OpenMuscle | MIT | 47 | 2025-05 |
| [OpenEMG](https://github.com/makoshan/OpenEMG) | Sixteen-channel open EMG wristband with desktop software to view, record and train gesture models. | OpenEMG | MIT | 39 | 2026-11 |
| [Muscle BioAmp BisCute](https://github.com/upsidedownlabs/Muscle-BioAmp-BisCute) (quiet) | DIY single-channel EMG amplifier with fixed gain and 72-720 Hz band-pass for any microcontroller ADC. | Muscle BioAmp BisCute | unknown | 38 | 2022-11 |
| [Muscle BioAmp Candy](https://github.com/upsidedownlabs/Muscle-BioAmp-Candy) (quiet) | Candy-sized EMG amplifier board with the same analogue chain as BisCute. | Muscle BioAmp Candy | unknown | 27 | 2024-10 |
| [OpenMuscle FlexGrid](https://github.com/Open-Muscle/OpenMuscle-FlexGrid) | Modular 60-sensor pressure grid worn on the forearm for gesture tracking and biomechanics research. | OpenMuscle FlexGrid | CERN-OHL-S-2.0 | 19 | 2026-11 |
| [Muscle BioAmp Patchy](https://github.com/upsidedownlabs/Muscle-BioAmp-Patchy) (quiet) | Patch-style EMG sensor that snaps straight onto gel electrodes. | Muscle BioAmp Patchy | unknown | 17 | 2023-07 |
| [AD8232-EMG](https://github.com/arn-c0de/AD8232-EMG) | Wireless ESP32 and AD8232 surface EMG board with Wi-Fi streaming and a Python live-view GUI. | AD8232, ESP32 | MIT | 15 | 2026-05 |
| [Muscle BioAmp Shield](https://github.com/upsidedownlabs/DIY-Muscle-BioAmp-Shield) (quiet) | Arduino Uno EMG shield for teaching neuroscience; a through-hole DIY version is in DIY-Muscle-BioAmp-Shield. | Muscle BioAmp Shield | unknown | 15 | 2024-04 |
| [OpenMuscle-Hub](https://github.com/Open-Muscle/OpenMuscle-Hub) | Landing and documentation for OpenMuscle, open-source EMG biosensing hardware for prosthetics. | emg | unknown | 13 | 2026-11 |
| [uMyo](https://github.com/ultimaterobotics/uMyo_v3_1_pcb) (quiet) | Wireless single-channel wearable EMG sensor on nRF52832 with IMU and magnetometer. | uMyo | CERN-OHL-P-2.0 | 13 | 2024-05 |
| [EMGBand Hand Bionic](https://github.com/SonDinh23/EMGBand-HandBionic) | ESP32 forearm EMG band that drives a servo hand, published as a full-stack open kit. | EMGBand | GPL-3.0 | 5 | 2025-12 |
| [NeuroVox](https://github.com/Swapnil007-Curious/NeuroVox-v2.0) | Forearm band that turns small muscle signals into spoken sentences for people who cannot speak. | NeuroVox | unknown | 3 | 2026-12 |
| [8-channel sEMG wristband](https://github.com/linhuabei/sEMG-wristband-8ch) | Low-cost ESP32-S3 and ADS1298 eight-channel surface-EMG wristband for gesture recognition, with firmware and PC software. | sEMG wristband | unknown | 2 | 2026-12 |
| [EMG NeuroWrist](https://github.com/neurotech-berkeley/emg-neurowrist) (quiet) | Student EMG wristband from Neurotech at Berkeley with a KiCad board. | NeuroWrist | MIT | 2 | 2024-02 |
| [ProtoCentral easyEMG](https://github.com/Protocentral/protocentral_easyemg_hardware) | Single-channel surface-EMG breakout on I2C/Qwiic built from probe-able discrete parts around an INA333. | easyEMG | CERN-OHL-P-2.0 | 2 | 2026-11 |
| [EMG-Band (BioTron)](https://github.com/peteryazdi/EMG-Band) | Multi-channel ADS1298 forearm EMG armband on an STM32WB55 for controlling a bionic arm. | EMG-Band | MIT | 1 | 2026-12 |
| [BioAmp EMG Pill](https://certification.oshwa.org/in000020.html) | Small electromyography board for any 5 V microcontroller with an ADC. | emg | CC-BY-SA-4.0 |  |  |
| [Low-cost active EMG](https://doi.org/10.1016/j.ohx.2019.e00085) | Low-cost active electromyography electrodes and amplifier. | active EMG | unknown |  |  |
| [Muscle BioAmp Biscute](https://certification.oshwa.org/in000039.html) | Small single-channel DIY EMG sensor with precise muscle signal recording for interface projects. | emg | CC-BY-SA-4.0 |  |  |
| [Muscle BioAmp Candy](https://certification.oshwa.org/in000042.html) | Candy-sized EMG sensor with fixed gain and a 72-720 Hz band-pass for recording muscle signals. | emg | CC-BY-SA-4.0 |  |  |
| [Muscle BioAmp Shield](https://certification.oshwa.org/in000043.html) | Arduino shield for EMG experiments, modelled on the Muscle Spiker Shield, with more options. | emg | CC-BY-SA-4.0 |  |  |
| [MyoScope uPy](https://certification.oshwa.org/pe000004.html) | Low-cost four-channel surface EMG acquisition system with dry stainless-steel electrodes and MicroPython firmware. | emg | CC-BY-SA-4.0 |  |  |
| [MyoScope uPy](https://doi.org/10.17632/84n9kfvnr5.1) | Sub-$46 four-channel surface-EMG system with passive stainless-steel dry electrodes and MicroPython. | MyoScope uPy | unknown |  |  |
| [MyoWare 2.0 Muscle Sensor](https://certification.oshwa.org/us002324.html) | Arduino-compatible muscle sensor board from SparkFun for reading muscle activity. | emg | CC-BY-SA-4.0 |  |  |
| [Stimulation-resistant EMG](https://doi.org/10.1016/j.ohx.2021.e00178) | Low-cost EMG amplifier that tolerates electrical stimulation artefacts. | EMG amplifier | unknown |  |  |
| [uMyo wearable EMG sensor](https://certification.oshwa.org/ua000003.html) | Wireless single-channel EMG sensor on a bracelet with dry or wet electrodes, sending raw and FFT EMG data. | emg | CC-BY-SA-4.0 |  |  |

## Motion and gait

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Open Movement (Axivity AX3/AX6)](https://github.com/openmovementproject/openmovement) | Hardware, firmware and software of the Newcastle Open Movement sensors behind the Axivity AX3 and AX6 accelerometers. | Axivity AX3, Axivity AX6 | unknown | 178 | 2026-10 |
| [Sensmove insole](https://github.com/alex3165/sensmove) (quiet) | Early open smart insole with seven force-sensitive resistors and a phone visualiser. | Sensmove | unknown | 59 | 2016-10 |
| [TotTag](https://github.com/lab11/socitrack) | Wearable that measures how close people are to each other with UWB ranging, used in child-caregiver studies. | TotTag | Apache-2.0 | 22 | 2026-12 |
| [SlimeVR trackers PCB](https://github.com/TheButlah/slimevr_pcb) (archived) | Custom ESP32-C3 boards for SlimeVR full-body motion trackers. | SlimeVR | CERN-OHL-P-2.0 | 19 | 2023-04 |
| [Step-Scope](https://github.com/mohamedeyaad/Step-Scope) | Open-source smart insole that measures plantar pressure and gait phase in real time, with ROS 2 output. |  | MIT | 11 | 2026-12 |
| [posture-correct](https://github.com/IEEE-VIT/posture-correct) | ESP32 posture monitor with an MPU6050 motion sensor and flex sensor that sends real-time alerts. | MPU6050 | MIT | 6 | 2025-08 |
| [TinZr](https://github.com/ludvikalkhoury/TinZr) | Compact ESP32-C3 wireless platform for multi-modal physiological sensing, with Arduino board package. | TinZr | unknown | 6 | 2026-09 |
| [Sit.Up](https://github.com/electrobob/Sit_UP) (quiet) | Posture-monitoring wearable from an early Hackaday Prize entry. | Sit.Up | unknown | 3 | 2015-09 |
| [Smart insole with depth camera](https://github.com/JunjianChi/smartinsole) | Pressure insole hardware with a capture system that pairs plantar pressure with 3D body pose. | smartinsole | MIT | 3 | 2026-07 |
| [Multi-Ferro-DAQ](https://github.com/TUDA-MUST/Multi-Ferro-DAQ) | Wearable eight-channel charge amplifier and DAQ for piezo- and ferroelectric sensors. | Multi-Ferro-DAQ | unknown | 1 | 2026-12 |
| [FootSense](https://github.com/MakersAsylumIndia/IS2026_SU_Team12_FootSense) | Gel insole with FSRs and a motion sensor tracking weight distribution and steps. | FootSense | unknown | 0 | 2026-08 |
| [Posture Pulse](https://github.com/asterixsm/Posture-Pulse) | ESP32-C3 wearable that monitors posture and nudges the wearer in real time. | Posture Pulse | unknown | 0 | 2025-10 |
| [Ebers insole](https://hackaday.io/project/27056-ebers) | Smart insole for people with diabetes. | Ebers | unknown |  |  |
| [FootSense](https://certification.oshwa.org/in000101.html) | Insole sensor with an IMU and pressure sensing on an ESP32 to show walking gait and pressure patterns. | accelerometer | CC-BY-SA-4.0 |  |  |
| [Force insoles](https://doi.org/10.17632/rbyv2xx5dr.1) | Low-cost force insoles that estimate ground reaction forces during walking. | force insoles | CC-BY-4.0 |  |  |
| [IMpack](https://doi.org/10.5206/joh.v9i1.22695) | Open high-bandwidth data-logging inertial measurement unit. | IMpack | unknown |  |  |
| [Mouthguard IMU](https://doi.org/10.1016/j.ohx.2018.e00041) | Mouthguard-based wireless high-bandwidth inertial measurement system for head impacts. | mouthguard IMU | unknown |  |  |
| [Posture-Pulse](https://certification.oshwa.org/in000079.html) | Open-source posture wearable with an ESP32-C3, IMU and flex sensors that alerts the wearer when slouching. | accelerometer, gyroscope | CC-BY-SA-4.0 |  |  |
| [Thumb acceleration setup](https://zenodo.org/records/10014129) | Compact device measuring thumb acceleration for studies of neuronal plasticity. | thumb accelerometer | CERN-OHL-W-2.0 |  |  |
| [Tremor wearable](https://doi.org/10.1016/j.ohx.2026.e00823) | Low-cost wearable that records tremor-like motion. | tremor wearable | unknown |  |  |

## Rings

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Open Ring (BLE controller)](https://github.com/stawiski/open-ring) | Open hardware and firmware BLE ring for controlling devices, meant as a reference for ring design. | Open Ring | unknown | 247 | 2025-07 |
| [rring](https://github.com/state-of-the-art/rring) (quiet) | DA14531 smart ring with ICM-20948 IMU, vibration alerts and a tiny LED display. | rring | unknown | 98 | 2023-08 |
| [τ-Ring app (OpenRing)](https://github.com/thuhci/OpenRing) | Android app from the UbiComp 2025 τ-Ring work for collecting PPG, IMU and temperature from a smart ring. | τ-Ring, OpenRing | MIT | 67 | 2025-11 |
| [SensWear](https://github.com/Sens-Wear/hardware) | Open smart ring platform with PPG and temperature modules: Altium sources, manufacturing outputs, ring enclosures in twelve sizes and firmware. | SensWear | MIT | 61 | 2026-12 |
| [OmniRing](https://github.com/hzhou3/omniring) | Code and data from the IoTDI 2023 paper on an open smart ring platform for finger motion and health sensing. | OmniRing | unknown | 50 | 2025-01 |
| [Intring](https://github.com/weierruisi/Intring) | Open ESP32-C3 interactive smart ring with trackball and air mouse. | accelerometer | Apache-2.0 | 25 | 2026-07 |
| [SenseRing](https://github.com/Sense-Ring/Sense-Ring-1.0) | Finger-worn nRF52832 research ring with MAX30102 PPG and BMA530 accelerometer, with firmware, app and power measurements. | SenseRing | GPL-3.0 | 21 | 2026-09 |
| [Open smart ring (AFE4404)](https://github.com/josearruticuanda/smart-ring) | Flex-PCB ring with TI AFE4404 three-wavelength PPG, ICM-42670 IMU for motion cancellation and TMP117 temperature. | smart-ring | MIT | 3 | 2026-09 |
| [Open-source wearable stack](https://github.com/RoniSeppala/open-source-wearable-stack) | Open ecosystem for modular smart wearables, with a BLE smart-ring focus and an emphasis on transportability and UX. |  | unknown | 3 | 2026-09 |
| [Swipe smart ring](https://github.com/Curtisflo/swipe-smart-ring) | nRF52832 ring main board with LSM6DSV16X IMU gestures and capacitive touch. | Swipe ring | MIT | 1 | 2026-08 |
| [NadiSense](https://github.com/yeswantsakthi-hub/NadiSense) | Smart ring for overnight pulse screening: KiCad schematic and board, Gerbers, CAD, BOM and app. | heart-rate, ppg-raw | unknown | 0 | 2026-11 |
| [nRF52832 smart ring schematic](https://github.com/SpeedUp-Tech/nrf52832-smart-ring-kicad-schematic) | Editable KiCad schematic for an nRF52832 ring with MAX30101 PPG and LIS2DW12, generated by a design tool. | smart ring schematic | unknown | 0 | 2026-09 |
| [PulseFit Ring](https://github.com/hoilett/PulseFit-Ring) (quiet) | 2016 Eagle schematic and board for a ring with an optical pulse sensor. | heart-rate | unknown | 0 | 2016-08 |
| [senswear-kicad](https://github.com/HeyPCB/senswear-kicad) | KiCad 10 conversion of the SensWear ring's Altium design. | SensWear | MIT | 0 | 2026-12 |
| [smart-ring-hw](https://github.com/opsec-bot/smart-ring-hw) | Smart ring hardware: KiCad schematic and parametric CAD. |  | unknown | 0 | 2026-11 |
| [smart-ring-project](https://github.com/Vipin1113/smart-ring-project) | Compact Bluetooth ring board for health monitoring and gestures: KiCad files and Gerbers. |  | MIT | 0 | 2026-05 |
| [KuoQuo Pivot](https://gitlab.com/kuoquotech/kuoquo-pivot) | Open smart ring platform with PCB designs, firmware and docs for prototyping low-power ring wearables. |  | unknown |  |  |

## EEG

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [neurodaq](https://github.com/carlos-lorenzo/neurodaq) | Open 8 to 16 channel EEG headset built from scratch with hardware and software. | eeg | MIT | 59 | 2026-11 |
| [OpenBCI_WIFI](https://github.com/OpenBCI/OpenBCI_WIFI) (quiet) | Firmware for the OpenBCI WiFi Shield. | OpenBCI | MIT | 43 | 2019-05 |
| [IntelliPi](https://github.com/AtlantsEmbedded/IntelliPi) (quiet) | Open-source all-in-one EEG embedded system on a Raspberry Pi. | eeg | unknown | 32 | 2016-03 |
| [OpenBCI_Radios](https://github.com/OpenBCI/OpenBCI_Radios) | Libraries and firmware for OpenBCI radio modules. | OpenBCI | MIT | 23 | 2025-07 |
| [OpenBCI_Wifi_Shield](https://github.com/OpenBCI/OpenBCI_Wifi_Shield) (quiet) | Schematics for the OpenBCI Wi-Fi shield. | OpenBCI | unknown | 22 | 2021-11 |
| [AcquisitionEEG2020](https://github.com/PolyCortex/AcquisitionEEG2020) (quiet) | EEG acquisition board software, PCB design files and documentation. | eeg, emg | unknown | 10 | 2022-09 |
| [Adam-EEG](https://github.com/shiva16/Adam-EEG) | Open-hardware 32-channel EEG acquisition board with four ADS1299 front ends. | eeg | Apache-2.0 | 7 | 2026-08 |
| [HackEEG](https://certification.oshwa.org/us000027.html) | TI ADS1299 EEG shield for the Arduino Due. | eeg | CC-BY-SA-4.0 |  |  |
| [Muse Gadgets](https://gadgets.muse.ai) | Muse Gadgets developer platform for Muse EEG headband SDKs. | eeg | proprietary, registration |  |  |
| [Neuroon Open](https://certification.oshwa.org/us000068.html) | Open-source wearable EEG sleep mask that measures sleep and supports meditation and lucid-dream features. | Neuroon Open | CC-BY-SA-4.0 |  |  |
| [OpenBCI Cyton](https://certification.oshwa.org/us000078.html) | Eight-channel EEG amplifier board for recording brain signals from electrodes on the head. | eeg | CC-BY-SA-4.0 |  |  |
| [OpenBCI Daisy Module](https://certification.oshwa.org/us000079.html) | Expansion card that adds eight biosensing input channels to the Cyton EEG board. | eeg | CC-BY-SA-4.0 |  |  |
| [OpenBCI Dongle](https://certification.oshwa.org/us000080.html) | USB radio dongle that links an OpenBCI Cyton EEG board to computers and tablets. | eeg | CC-BY-SA-4.0 |  |  |

## Bioimpedance

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [AD5933-arduino-bioimpedance](https://github.com/dyarleniber/AD5933-arduino-bioimpedance) (quiet) | Arduino code for an AD5933 bioimpedance analyser that computes fat mass, fat-free mass and body water and sends them over Bluetooth. | weight | GPL-3.0 | 44 | 2020-05 |
| [Myohm](https://github.com/santifs/myohm) | nRF5340 and AD5941 bioimpedance platform for research and teaching with firmware, browser lab and apps. | Myohm | CERN-OHL-S-2.0 | 43 | 2026-12 |
| [Biocoin](https://github.com/ProfDrewHall/Biocoin) | Modular wearable electrochemical sensing platform for sweat and other biofluids on nRF52840 and AD5940. | Biocoin | unknown | 41 | 2026-04 |
| [Portable impedance tomography](https://github.com/ashtonchase/portable_impedance_tomography) (quiet) | University AD5933 portable impedance-tomography system. | AD5933 | MIT | 11 | 2017-12 |
| [BioScan AD5941 module](https://github.com/SecArt1/BioScan-AD5941-Two-Layer-PCB-Module) | Two-layer bioimpedance front-end board based on the AD5941. | AD5941 | unknown | 8 | 2025-06 |
| [BioimpedanceScale_OF2](https://github.com/rjrobsonjunior/BioimpedanceScale_OF2) | Student bioimpedance scale: KiCad board, firmware and app. | weight | unknown | 2 | 2025-02 |
| [body-comp-scale](https://github.com/TroggoMan/body-comp-scale) | Firmware and analysis code for a DIY 8-electrode body-composition scale (ESP32-C3, AD5933, HX711 load cells). | weight | MIT | 0 | 2026-08 |
| [Body-Composition (ESP-IDF)](https://github.com/MoShamy/Body-Composition) | ESP-IDF firmware and app for a body-composition scale; the bioimpedance part is described as in progress. | weight | MIT | 0 | 2026-05 |
| [2D bioimpedance estimator](https://doi.org/10.17632/27m65n9mk7.1) | Low-cost portable device that maps bioimpedance in two dimensions with an AD5933. | AD5933 | CC-BY-4.0 |  |  |
| [32-channel AFE4300 EIT](https://doi.org/10.17632/zgdjg5b3cs.1) | Portable 32-channel electrical impedance tomography system with four electrode rings on AFE4300. | AFE4300 | CC-BY-4.0 |  |  |
| [We-VoltamoStat](https://doi.org/10.17632/266vrryspz.3) | Wearable potentiostat for voltammetry with a smartphone app, for sweat and biofluid sensing. | We-VoltamoStat | CC-BY-4.0 |  |  |
| [Wearable EIT device](https://doi.org/10.17632/xn4pj3rt7b.1) | Wearable open-source electrical impedance tomography device. | wearable EIT | unknown |  |  |

## Bands and straps

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [OpenHRStrap](https://github.com/MilosRasic98/OpenHRStrap) | DIY ESP32 chest strap using an AD8232 module and Pan-Tompkins R-peak detection, tested against a watch on a 5K run. | OpenHRStrap | MIT | 68 | 2025-11 |
| [OpenHAK](https://github.com/OpenHAK/OpenHAK_Hardware) (quiet) | Open fitness wristband with MAX30101 PPG, BMI160 IMU and a Simblee BLE module, aimed at self-tracking researchers. | OpenHAK | unknown | 56 | 2020-09 |
| [medical_bracelet](https://github.com/alksarioglou/medical_bracelet) | Portable bracelet design that sends heart-rate and ECG readings wirelessly to a web page and a phone app. | heart-rate, ecg | GPL-3.0 | 5 | 2026-04 |
| [CardioGuard-Band](https://github.com/khairesachin101-Rock/CardioGuard-Band) | Open wearable band design with SpO2 and heart-rate sensing and an AI cardiac risk score. | heart-rate, spo2 | unknown | 3 | 2026-04 |
| [ABBY biometric band](https://github.com/aleciabelle6/ABBY-Biometric-Wearable-Band) | Student-designed wrist band combining EDA with BH1792GLC heart-rate and SpO2 sensing and a BMA400 accelerometer. | ABBY | unknown | 2 | 2025-08 |
| [Fitness_Band](https://github.com/JoeNeglia/Fitness_Band) | DIY wrist tracker from modules (XIAO nRF52840, MAX30102, LSM6DS3) that streams over Bluetooth, with model code. | heart-rate, ppg-raw, accelerometer | MIT | 1 | 2026-11 |
| [Movuino Open Health Band](https://github.com/movuino/OpenHealthBand) (quiet) | Screenless nRF52840 wrist band with a MAX86141 PPG shield and 9-axis IMU: Eagle schematics and boards, GATT document. | ppg-raw, accelerometer, gyroscope | MIT | 1 | 2022-05 |
| [PUFA bracelet](https://github.com/sergio-isidoro/PUFA) | Heart-rate bracelet with accelerometer, published as a KiCad project. | PUFA | unknown | 1 | 2025-08 |
| [Spitalul virtual band and watch](https://github.com/stancupatrick1/spitalul-virtual) | ESP32-C3 band and smartwatch with MAX30102, TMP117 and LIS3DH for remote vital-sign monitoring with a web dashboard. | spitalul-virtual | MIT | 1 | 2026-12 |
| [Open Source Fitness Band (Hackaday)](https://hackaday.io/project/5448-open-source-fitness-band) | Hobby smartwatch-cum-fitness band with heart-rate monitoring, documented as build logs. | Open Source Fitness Band | unknown |  |  |
| [ProtoCentral Move Ultralight](https://protocentral.com/move-ultralight) | Planned screenless open wrist band with AS7058 PPG, STM32U595 and nRF54L15 running Zephyr. | Move Ultralight | unknown |  |  |

## Blood pressure

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Cuffless BP research platform (PAT)](https://github.com/GCY/Continuous-Non-Invasive-Blood-Pressure-Research-Platform---ECG-and-PPG-Pulse-Arrival-Time-Based-) (quiet) | STM32 research platform that estimates blood pressure from ECG-to-PPG pulse arrival time. | cNIBP platform | MIT | 74 | 2020-07 |
| [Bloody_pressure_monitor](https://github.com/JamesQFreeman/Bloody_pressure_monitor) | ESP32 cuff blood-pressure monitor with pump, two valves, ADS1115 and an LM324 filter stage: Arduino code and a Multisim circuit. | blood-pressure | unknown | 73 | 2025-09 |
| [Oscillometric BP and AF research platform](https://github.com/GCY/Atrial-Fibrillation-Detection-Blood-Pressure-Monitor-Oscillometric-Method-) | Cuff blood-pressure monitor research platform with SBP/DBP estimation, AF detection, calibration and GUI. | oscillometric BP monitor | MIT | 61 | 2024-12 |
| [SLIIT-FYP-BloodPressure](https://github.com/Nirosshh/SLIIT-FYP-BloodPressure) | Ambulatory blood-pressure monitor built on an ESP32-S3 with PPG and ECG sensors and BLE. | ESP32-S3, MAX30102, AD8232 | unknown | 4 | 2026-03 |
| [SLIIT-FYP-BloodPressure](https://github.com/costasyncretistic62/SLIIT-FYP-BloodPressure) | Firmware and hardware design for an ambulatory wearable that estimates blood pressure and heart rate from ECG and PPG over BLE. | heart-rate, ecg, blood-pressure | unknown | 3 | 2026-10 |
| [Cuffless blood pressure (AD8232 + Si1143)](https://github.com/m-iasiello/Cuffless-Blood-Pressure) (quiet) | Student cuffless BP monitor combining an AD8232 ECG front end with a Si1143 pulse sensor. | cuffless BP | unknown | 2 | 2018-05 |
| [mmMercury](https://github.com/wyolum/mmM) | Open automatic cuff blood-pressure monitor for citizen science: KiCad board, case, pump mount, Arduino firmware and Python tools. | blood-pressure | CERN-OHL-1.2 | 2 | 2026-06 |
| [IM-PULSE cuffless BP](https://github.com/krunalvaghela1262-eng/IMPULSE-CUFFLESS-BP) | Battery-powered device estimating blood pressure without a cuff from ECG and PPG timing. | IM-PULSE | unknown | 1 | 2026-11 |
| [Semi-automatic BP monitor](https://doi.org/10.1016/j.ohx.2026.e00843) | Low-cost semi-automatic blood-pressure monitor described end to end. | semi-automatic BP monitor | unknown |  |  |

## Patches and pods

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [HeartyPatch](https://github.com/patchinc/heartypatch) | ESP32 single-lead ECG patch with MAX30003 for heart rate and HRV over BLE or Wi-Fi. | HeartyPatch | unknown | 151 | 2024-12 |
| [MAX86150 ECG patch](https://github.com/Mic-Tsai/Sensor_ECG_MAX86150_Patch) (quiet) | Learning-project patch board using the MAX86150 combined ECG and PPG sensor. | MAX86150 | MIT | 15 | 2020-12 |
| [uECG](https://github.com/ultimaterobotics/uECG_pcb) (quiet) | Tiny wireless ECG patch that streams raw ECG, RR, HRV, GSR, motion and steps over BLE. | uECG | CERN-OHL-P-2.0 | 6 | 2024-05 |
| [Atrium temple pod](https://github.com/Het-Bhavsar/Atrium) | 20 x 11 mm pod worn at the temple that reads PPG and motion with an nRF52832 and LSM6DSV16BX. | Atrium | CERN-OHL-S-2.0 | 3 | 2026-12 |
| [Heat-stroke warning patch](https://github.com/ThennakoonUID/Early-Heat-Stroke-Warning-Wearable) | Low-cost vest or patch tracking heart rate, skin temperature, sweat and ambient heat to warn of heat stress. | heat-stroke wearable | unknown | 1 | 2026-10 |
| [OpenHAK PulsePatch](https://github.com/OpenHAK/PulsePatch) (quiet) | Code and a schematic PDF for OpenHAK's PulsePatch optical pulse patch. | PulsePatch | MIT | 1 | 2016-11 |
| [PPG biosignal wearable](https://github.com/VoidHW/ppg-biosignal-wearable) | Open hardware and firmware platform for PPG wearables covering front-end design and filtering. | ppg-biosignal-wearable | unknown | 1 | 2025-12 |
| [Aidlab developer](https://www.aidlab.com/developer) | Developer page for Aidlab biosignal chest strap SDKs. |  | unknown |  |  |

## Respiration and sleep

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [OpenLD](https://github.com/Absolute0K/OpenLD-Hardware) (quiet) | Lucid-dreaming research platform reading EEG during sleep. | OpenLD | MIT | 29 | 2016-11 |
| [Neuroon Open](https://github.com/inteliclinic/NeuroonOpenHardwareDocumentation) (quiet) | Hardware files for Neuroon Open, an EEG sleep mask released as open source after the commercial product. | Neuroon Open | CERN-OHL-1.2 | 19 | 2017-07 |
| [PanFLUte spirometer](https://github.com/COVID-19-electronic-health-system/PanFLUte) (quiet) | Open-source spirometer for measuring how much air a person breathes in and out. | PanFLUte | MIT | 14 | 2020-09 |
| [Sleep monitor (midibody)](https://github.com/midibody/Sleep_monitor) | Small nRF52840 device that tracks breathing, sleep position, apnoea and snoring with vibration alerts. | SleepMonitoring | AGPL-3.0 | 7 | 2026-03 |
| [SleepApnea_20241](https://github.com/LuongHuuPhuc/SleepApnea_20241) | ESP-IDF firmware for an ESP32 with PPG and sound sensors that records sleep signals to detect apnea. | ESP32, MAX30102, INMP441 | unknown | 5 | 2025-08 |
| [RespiCo breathing coach](https://osf.io/u2gfc) | Flexible stand-alone electronic coach that senses breathing and guides respiratory exercises. | RespiCo | unknown |  |  |
| [Respiratory flow and belt device](https://data.mendeley.com/datasets/wfw7nyctcy/1) | Venturi flow sensor plus thoracic and abdominal circumference belts for recording breathing alongside a ventilator. | respiratory belts | CC-BY-4.0 |  |  |
| [Three-electrode sleep monitor](https://doi.org/10.17605/OSF.IO/RJCHP) | Low-cost portable open-hardware device recording sleep from three electrodes. | 3-electrode sleep monitor | unknown |  |  |

## Temperature

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ProtoCentral MAX30205 body thermometer](https://github.com/Protocentral/Protocentral_MAX30205) | Wearable body-temperature breakout on the MAX30205 clinical-accuracy sensor. | MAX30205 | unknown | 20 | 2026-06 |
| [Adafruit MLX90632 breakout](https://learn.adafruit.com/adafruit-mlx90632-fir-remote-thermal-temperature-sensor) | Breakout and guide for the MLX90632 far-infrared sensor, which can take medical-range skin temperature without contact. | MLX90632 | unknown |  |  |
| [Hotspot 1D skin temperature sensor](https://certification.oshwa.org/mx000011.html) | Small DIY skin temperature sensor, aimed at tracking inflammation and pain. | skin-temperature | CC-BY-SA-4.0 |  |  |
| [MAX30205 wearable body thermometer](https://certification.oshwa.org/in000017.html) | Wearable I2C body temperature sensor breakout accurate to 0.1 C, with a round Qwiic-compatible board. | skin-temperature | CC-BY-SA-4.0 |  |  |
| [Non-contact thermometer (HardwareX)](https://doi.org/10.1016/j.ohx.2021.e00183) | Open non-contact thermometer built from low-cost parts, described in HardwareX. | non-contact thermometer | unknown |  |  |
| [Thermal-comfort smartwatch](https://doi.org/10.5281/zenodo.14835096) | IoT smartwatch built from open parts to collect thermal-comfort data in buildings. | thermal-comfort smartwatch | unknown |  |  |

## EDA

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ProtoCentral tinyGSR](https://github.com/Protocentral/protocentral_tinygsr) | Breakout for measuring galvanic skin response (electrodermal activity). | tinyGSR | MIT | 7 | 2025-04 |
| [Aman stress sock](https://hackaday.io/project/13044-aman-the-low-cost-wireless-stress-monitoring-sock) | Sock that measures EDA and heart rate with temperature, humidity and motion context. | Aman | unknown |  |  |
| [bioloop](https://hackaday.io/project/6701-bioloop) | Biofeedback wristband measuring galvanic skin response. | bioloop | unknown |  |  |
| [Kalmit anxiety wearable](https://hackaday.io/project/11258-kalmit-an-anxiety-wearable) | Anxiety-awareness wearable using skin conductance, muscle tension and heart rate. | Kalmit | unknown |  |  |
| [Φlati](https://hackaday.io/project/9641-lati) | Physiological sensor recording ECG, galvanic skin response and respiration in real time. | Φlati | unknown |  |  |

## Glucose

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [LimiTTer](https://github.com/JoernL/LimiTTer) (quiet) | Arduino and NFC transmitter that reads a FreeStyle Libre sensor every few minutes and forwards readings to xDrip. | FreeStyle Libre, FreeStyle Libre 1 | unknown | 208 | 2019-02 |
| [xDrip Wixel](https://github.com/StephenBlackWasAlreadyTaken/wixel-xDrip) (quiet) | Wixel firmware that catches Dexcom G4 transmitter packets and relays them to the xDrip app. | Dexcom G4, Wixel | unknown | 45 | 2018-02 |
| [glutara-3d-design](https://github.com/Glutara/glutara-3d-design) (quiet) | 3D hardware designs and mockups for a wearable glucose device concept. | glucose | unknown | 4 | 2024-05 |
| [Libre-to-CGM converter](https://doi.org/10.17605/OSF.IO/4SGKC) | Real-time converter that turns intermittently scanned glucose sensors into continuous readings. | FreeStyle Libre | CC-BY-SA-4.0 |  |  |
| [OpenAmp-BLE](https://doi.org/10.1016/j.ohx.2026.e00861) | Low-cost wireless amperometric readout for three-electrode sensors such as enzymatic glucose strips. | OpenAmp-BLE | unknown |  |  |

## Stethoscopes

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Glia stethoscope](https://github.com/GliaX/Stethoscope) | 3D-printed acoustic stethoscope costing a few dollars to make, with OpenSCAD sources, print files and a build manual. | audio | TAPR-OHL-1.0 | 1k | 2026-04 |
| [Digital stethoscope (HS Flensburg)](https://github.com/hs-flensburg-konstruktion/digital-stethoscope-) | 3D-printable ESP32-S3 digital stethoscope for recording heart and lung sounds, aimed at local manufacture. | Stethogram | GPL-3.0 | 3 | 2026-09 |
| [Fioscope](https://github.com/Fioscopeco/Fioscope_3d_print_v1) (quiet) | Affordable 3D-printed digital stethoscope that records through a smartphone. | Fioscope | Apache-2.0 | 2 | 2021-02 |

## Test equipment

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [ECG patient simulator](https://github.com/JohanSmets/ECG-Simulator) (quiet) | Atmega328 ECG simulator with eight selectable heart rates for testing ECG monitors. | ECG simulator | GPL-3.0 | 3 | 2022-08 |
| [EEG emulation PCB](https://github.com/eneriz-daniel/eeg-emulator) | Demultiplexing PCB and acquisition setup for replaying EEG into embedded BCI hardware for reproducible tests. | eeg-emulator | unknown | 2 | 2026-04 |
| [Open Sync Board](https://doi.org/10.5206/joh.v8i1.19238) | Open tool for hardware-synchronising several physiological sensors in one setup. | Open Sync Board | unknown |  |  |

## Sensor boards

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [FlexModule](https://github.com/FyberLabs/FlexModule) (quiet) | Fyber Labs' library of small flex-PCB sensor modules, including a MAX30100 pulse module. | FlexModule | MIT | 35 | 2017-08 |
| [ZSWatch Heartrate DevKit](https://github.com/ZSWatch/Heartrate-DevKit-HW) | Small PPG development board from the ZSWatch project for trying optical heart-rate and SpO2 parts before they go into the watch. | MAX32664, MAX86141 | GPL-3.0 | 5 | 2025-11 |

## BLE heart rate

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [bike-computer (Zephyr)](https://gitlab.com/hberntsen/bike-computer) | Zephyr nRF52832 bike computer that shows heart rate and cadence from Bluetooth sensors. | BLE heart rate straps | unknown |  |  |

## Electrodes

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [Upside Down Labs reusable electrodes](https://github.com/upsidedownlabs/Reusable-Electrodes) (quiet) | 3D-printable reusable electrode designs for biopotential amplifiers. | electrodes | MIT | 3 | 2021-07 |

## Glasses

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [SmartGlasses](https://github.com/GuiltyNeuron/SmartGlasses) (quiet) | Smart wearable glasses device project. |  | MIT | 102 | 2022-11 |

## Prototypes

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [PulseBand](https://github.com/FuTseYi/PulseBand) | STM32 wearable health monitor prototype with MAX30102, accelerometer and Wi-Fi. | STM32 | MIT | 43 | 2026-10 |

## Safety

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [FOURUT_Worker_Health_Safety_Monitoring](https://github.com/VinhTechiee/FOURUT_Worker_Health_Safety_Monitoring) | Wearable edge-cloud IoT prototype for worker safety monitoring. | heart-rate, accelerometer | unknown | 39 | 2026-06 |

## Telemedicine

| Name | What it does | Works with | Licence | Stars | Last push |
| --- | --- | --- | --- | ---: | --- |
| [PortableTelemedicineMonitoringSystem](https://github.com/ansleliu/PortableTelemedicineMonitoringSystem) (quiet) | Portable monitor for ECG and blood pressure with network transfer. | ecg, blood-pressure | MIT | 47 | 2017-02 |

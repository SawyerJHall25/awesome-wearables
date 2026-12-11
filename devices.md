# Devices and their open routes

748 devices from 162 vendors; 81 with at least one route that gives raw signal. Raw signal means sample-level PPG, ECG or motion data, not only the vendor's computed numbers. Generated from [`data/devices.jsonl`](data/devices.jsonl); [back to the index](README.md).

[Garmin](#garmin) · [Amazfit](#amazfit) · [Huawei](#huawei) · [Xiaomi](#xiaomi) · [Anker Soundcore](#anker-soundcore) · [Sony](#sony) · [Xiaomi (Redmi)](#xiaomi-redmi) · [Colmi](#colmi) · [Honor](#honor) · [Casio](#casio) · [Nothing](#nothing) · [FitPro (white-label)](#fitpro-white-label) · [Moyoung / Da Fit (white-label)](#moyoung--da-fit-white-label) · [Realme](#realme) · [Samsung](#samsung) · [Dexcom](#dexcom) · [Pebble](#pebble) · [Withings](#withings) · [GloryFit (white-label)](#gloryfit-white-label) · [Polar](#polar) · [Abbott](#abbott) · [Coospo](#coospo) · [Google](#google) · [Interaxon](#interaxon) · [ResMed](#resmed) · [Unbranded](#unbranded) · [Emotiv](#emotiv) · [Yawell](#yawell) · [Zeblaze](#zeblaze) · [EarFun](#earfun) · [Fire-Boltt](#fire-boltt) · [FitCloud (white-label)](#fitcloud-white-label) · [Fossil](#fossil) · [Jabra](#jabra) · [Lenovo](#lenovo) · [Medtronic](#medtronic) · [Moondrop](#moondrop) · [Oppo](#oppo) · [Philips Respironics](#philips-respironics) · [Shokz](#shokz) · [WHOOP](#whoop) · [1MORE](#1more) · [AliveCor](#alivecor) · [Anko](#anko) · [Beurer](#beurer) · [Blackview](#blackview) · [BMC](#bmc) · [Bose](#bose) · [ColaCao](#colacao) · [COROS](#coros) · [Empatica](#empatica) · [Espruino](#espruino) · [Fisher & Paykel](#fisher--paykel) · [Generic](#generic) · [Haylou](#haylou) · [Makibes](#makibes) · [MicroTech Medical](#microtech-medical) · [OpenBCI](#openbci) · [Oura](#oura) · [Senseonics](#senseonics) · [Sibionics](#sibionics) · [Suunto](#suunto) · [Teclast](#teclast) · [Wearfit (white-label)](#wearfit-white-label) · [Yuwell](#yuwell) · [Advan](#advan) · [Aeonmed](#aeonmed) · [Alt](#alt) · [Apex Medical](#apex-medical) · [Apple](#apple) · [AsteroidOS](#asteroidos) · [Baseus](#baseus) · [Bettdow](#bettdow) · [Bohemic](#bohemic) · [Bowers & Wilkins](#bowers--wilkins) · [BrainAccess](#brainaccess) · [BrainBit](#brainbit) · [Braun](#braun) · [Cardo](#cardo) · [Citizen](#citizen) · [Concept2](#concept2) · [Contec](#contec) · [DeVilbiss](#devilbiss) · [Dotn](#dotn) · [Dreem](#dreem) · [Earable](#earable) · [Eight Sleep](#eight-sleep) · [Emfit](#emfit) · [Even Realities](#even-realities) · [Femometer](#femometer) · [g.tec](#gtec) · [Garett](#garett) · [GE](#ge) · [GloryFitPro (white-label)](#gloryfitpro-white-label) · [GRV](#grv) · [Hama](#hama) · [HiFuture](#hifuture) · [Hypnodyne](#hypnodyne) · [i-SENS](#i-sens) · [IDUN](#idun) · [IMIKI](#imiki) · [Innovo](#innovo) · [iTECH](#itech) · [JYou](#jyou) · [Keep Health (white-label)](#keep-health-white-label) · [Kieslect](#kieslect) · [Ksix](#ksix) · [Laxasfit (white-label)](#laxasfit-white-label) · [LeFu](#lefu) · [LifeScan](#lifescan) · [Liu Jo](#liu-jo) · [Löwenstein](#löwenstein) · [Medtrum](#medtrum) · [Menarini](#menarini) · [Mendi](#mendi) · [Mentalab](#mentalab) · [Misirun](#misirun) · [Movesense](#movesense) · [MyKronoz](#mykronoz) · [Neurosity](#neurosity) · [NeuroSky](#neurosky) · [NO.1](#no1) · [NX Wear](#nx-wear) · [Ollee](#ollee) · [Omron](#omron) · [OpenSmartRing](#opensmartring) · [Ottai](#ottai) · [Oukitel](#oukitel) · [Penn State](#penn-state) · [Pine64](#pine64) · [Qecnato](#qecnato) · [QN-Scale (Chipsea)](#qn-scale-chipsea) · [Rainbuvvy](#rainbuvvy) · [React Health](#react-health) · [Resvent](#resvent) · [RingConn](#ringconn) · [Roche](#roche) · [Sanitas](#sanitas) · [Sefam](#sefam) · [Sennheiser](#sennheiser) · [Sensera Technologies](#sensera-technologies) · [Sinocare](#sinocare) · [Skagen](#skagen) · [Sleep Number](#sleep-number) · [SMA](#sma) · [Soundbrenner](#soundbrenner) · [Soundpeats](#soundpeats) · [Syai](#syai) · [Tsinghua University](#tsinghua-university) · [UGREEN](#ugreen) · [Ultrahuman](#ultrahuman) · [UNA](#una) · [VeryFit (white-label)](#veryfit-white-label) · [Viatom](#viatom) · [Viran](#viran) · [Vivitar](#vivitar) · [Wahoo](#wahoo) · [wasp-os](#wasp-os) · [Wellue](#wellue) · [Xplora](#xplora) · [XWatch](#xwatch) · [Zeo](#zeo)

## Garmin

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| CIRQA | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_cirqa) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| D2 Air | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_d2_air) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| D2 Air X10 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_d2_air_x10) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| D2 Air X15 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_d2_air_x15) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| D2 Mach 1 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_d2_mach_1) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| D2 Mach 1 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_d2_mach_1_pro) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| D2 Mach 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_d2_mach_2) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| D2 Mach 2 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_d2_mach_2_pro) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Descent G1 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_descent_g1) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Descent G2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_descent_g2) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Descent Mk3 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_descent_mk3) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Descent Mk3i | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_descent_mk3i) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Enduro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_enduro) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Enduro 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_enduro_2) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Enduro 3 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_enduro_3) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Enduro 4 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_enduro_4) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Epix | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_epix) (bluetooth) | heart-rate, sleep, steps, activity, gps | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Epix Gen 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_epix_gen2) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Epix Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_epix_pro) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_2) (bluetooth) | heart-rate, steps, activity, gps | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 3 Chronos | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_3_chronos) (bluetooth) | heart-rate, hrv, sleep, steps, activity, gps, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 5 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_5) (bluetooth) | heart-rate, hrv, sleep, steps, activity, gps, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 5 Plus | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_5_plus) (bluetooth) | heart-rate, hrv, sleep, steps, activity, gps, stress | no | pairing requirements not documented; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 5S | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_5s) (bluetooth) | heart-rate, hrv, sleep, steps, activity, gps, stress | no | pairing requirements not documented; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 5S Plus | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_5s_plus) (bluetooth) | heart-rate, hrv, sleep, steps, activity, gps, stress | no | pairing requirements not documented; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 5X | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_5x) (bluetooth) | heart-rate, hrv, sleep, steps, activity, gps, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 5X Plus | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_5x_plus) (bluetooth) | heart-rate, hrv, spo2, sleep, steps, activity, gps, stress | no | pairing requirements not documented; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 6 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_6) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 6 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_6_pro) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 6 Sapphire | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_6_sapphire) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 6 Sport | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_6_sport) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 6S | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_6s) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 6S Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_6s_pro) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 6S Pro Solar | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_6s_pro_solar) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 6S Sapphire | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_6s_sapphire) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 6S Sport | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_6s_sport) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 6X | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_6x) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 6X Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_6x_pro) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 6X Pro Solar | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_6x_pro_solar) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 6X Sapphire | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_6x_sapphire) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 7 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_7) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 7 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_7_pro) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 7 Pro Solar | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_7_pro_solar) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 7S | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_7s) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 7S Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_7s_pro) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 7S Pro Solar | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_7s_pro_solar) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 7X | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_7x) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 7X Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_7x_pro) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 7X Pro Solar | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_7x_pro_solar) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 8 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_8) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 8 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_8_pro) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 8 Solar | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_8_solar) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 9 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_9) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 9 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_9_pro) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix 9 Pro Solar | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_9_pro_solar) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Fenix E | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_fenix_e) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner / Fenix / Venu / vivoactive (current watches) | watch | [garmin-ble](https://github.com/gwerneckp/garmin-ble) (bluetooth)<br>[Connect IQ Toybox.Sensor](https://developer.garmin.com/connect-iq/api-docs/Toybox/Sensor.html) (vendor-sdk)<br>[Garmin Health SDK](https://developer.garmin.com/health-sdk/overview) (vendor-sdk)<br>[GarminDB](https://github.com/tcgoetz/GarminDB) (usb)<br>[Garmin Connect Developer Program](https://developer.garmin.com/gc-developer-program/overview) (cloud-api)<br>[python-garminconnect](https://github.com/cyberjunky/python-garminconnect) (cloud-api) | heart-rate, accelerometer<br>hrv, accelerometer, gyroscope<br>heart-rate, hrv, accelerometer, gyroscope, spo2, respiration<br>heart-rate, sleep, activity, stress<br>heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, stress<br>heart-rate, hrv, spo2, respiration, sleep, steps, weight, stress | yes<br>yes<br>yes<br>no<br>no<br>no | pairing with the watch (GFDI protocol)<br>a Connect IQ app on the watch<br>Garmin Health SDK licence (fee or minimum device order)<br>USB cable; reads FIT files from the watch's storage<br>Garmin account and a Personal API key (pull, own data)<br>Garmin Connect username and password; breaks when Garmin changes sign-in |
| Forerunner 165 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_165) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 165 Music | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_165_music) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 170 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_170) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 170 Music | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_170_music) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 220 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_220) (bluetooth) | heart-rate, steps, activity, gps | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 225 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_225) (bluetooth) | heart-rate, steps, activity, gps | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 230 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_230) (bluetooth) | heart-rate, sleep, steps, activity, gps | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 235 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_235) (bluetooth) | heart-rate, sleep, steps, activity, gps | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 245 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_245) (bluetooth) | heart-rate, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 245 Music | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_245_music) (bluetooth) | heart-rate, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | pairing requirements not documented; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 25 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_25) (bluetooth) | heart-rate, sleep, steps, activity, gps | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 255 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_255) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 255 Music | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_255_music) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 255S | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_255s) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 255S Music | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_255s_music) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 265 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_265) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 265S | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_265s) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 30 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_30) (bluetooth) | heart-rate, sleep, steps, activity, gps | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 310XT / 405 / 610 / 910XT (ANT-FS) | watch | [antfs-cli](https://github.com/Tigge/antfs-cli) (usb)<br>[antpm](https://github.com/ralovich/antpm) (usb) | heart-rate, activity, gps<br>heart-rate, activity, gps | no<br>no | an ANT USB stick<br>an ANT USB stick |
| Forerunner 35 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_35) (bluetooth) | heart-rate, sleep, steps, activity, gps | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 45 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_45) (bluetooth) | heart-rate, hrv, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 45 Plus | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_45_plus) (bluetooth) | heart-rate, hrv, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 55 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_55) (bluetooth) | heart-rate, hrv, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 570 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_570) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 620 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_620) (bluetooth) | heart-rate, sleep, steps, activity, gps | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 630 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_630) (bluetooth) | heart-rate, sleep, steps, activity, gps | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 645 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_645) (bluetooth) | heart-rate, hrv, sleep, steps, activity, gps, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 645 Music | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_645_music) (bluetooth) | heart-rate, hrv, sleep, steps, activity, gps, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 70 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_70) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 735XT | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_735xt) (bluetooth) | heart-rate, hrv, sleep, steps, activity, gps, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 745 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_745) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 920 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_920) (bluetooth) | heart-rate, sleep, steps, activity, gps | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 935 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_935) (bluetooth) | heart-rate, hrv, sleep, steps, activity, gps, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 945 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_945) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 945 LTE | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_945_lte) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 955 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_955) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 965 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_965) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Forerunner 970 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_forerunner_970) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| HRM 200 | strap | [Gadgetbridge](https://gadgetbridge.org/gadgets/hr-bands/garmin#device__garmin_hrm_200) (bluetooth) | heart-rate, hrv | yes | no vendor app or account |
| HRM 600 | strap | [Gadgetbridge](https://gadgetbridge.org/gadgets/hr-bands/garmin#device__garmin_hrm_600) (bluetooth) | heart-rate, steps, activity | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| HRM-Pro Plus | strap | [Gadgetbridge](https://gadgetbridge.org/gadgets/hr-bands/garmin#device__garmin_hrm_pro_plus) (bluetooth) | heart-rate, steps, activity | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Instinct | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_instinct) (bluetooth) | heart-rate, sleep, steps, activity, gps, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Instinct 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_instinct_2) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Instinct 2 Solar | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_instinct_2_solar) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Instinct 2 Solar - Tactical Edition | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_instinct_2_soltac) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Instinct 2S | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_instinct_2s) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Instinct 2S Solar | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_instinct_2s_solar) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Instinct 2S Surf | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_instinct_2s_surf) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Instinct 2X | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_instinct_2x) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Instinct 2X Solar | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_instinct_2x_solar) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Instinct 2X Tactical | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_instinct_2x_tactical) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Instinct 3 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_instinct_3) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Instinct 3 Solar | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_instinct_3_solar) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Instinct 3 Solar - Tactical Edition | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_instinct_3_solar_tactical) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Instinct 3 Tactical | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_instinct_3_tactical) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Instinct Crossover | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_instinct_crossover) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Instinct E | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_instinct_e) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Instinct Solar | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_instinct_solar) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Instinct Solar Tactical | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_instinct_solar_tactical) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Instinct Tactical | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_instinct_tactical) (bluetooth) | heart-rate, sleep, steps, activity, gps, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Lily | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_lily) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Lily 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_lily_2) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Lily 2 Active | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_lily_2_active) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Quatix 6 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_quatix_6) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Quatix 6X | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_quatix_6x) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Quatix 7 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_quatix_7) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Quatix 7X | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_quatix_7x) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Quatix 8 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_quatix_8) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Swim 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_swim_2) (bluetooth) | heart-rate, hrv, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Tactix 7 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_tactix_7) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Tactix 8 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_tactix_8) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Tactix 8 Solar | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_tactix_8_solar) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Venu | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_venu) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Venu 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_venu_2) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Venu 2 Plus | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_venu_2_plus) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Venu 2S | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_venu_2s) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Venu 3 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_venu_3) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Venu 3S | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_venu_3s) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Venu 4 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_venu_4) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Venu Sq | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_venu_sq) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Venu Sq 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_venu_sq_2) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Venu Sq 2 Music | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_venu_sq_2_music) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Venu Sq Music | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_venu_sq_music) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Venu X1 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_venu_x1) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Vívoactive | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_vivoactive) (bluetooth) | heart-rate, sleep, steps, activity, gps | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Vívoactive 3 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_vivoactive_3) (bluetooth) | heart-rate, hrv, sleep, steps, activity, gps, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Vívoactive 3 Music | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_vivoactive_3_music) (bluetooth) | heart-rate, hrv, sleep, steps, activity, gps, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Vívoactive 3T | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_vivoactive_3t) (bluetooth) | heart-rate, hrv, sleep, steps, activity, gps, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Vívoactive 4 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_vivoactive_4) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Vívoactive 4s | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_vivoactive_4s) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Vívoactive 5 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_vivoactive_5) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Vívoactive 6 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_vivoactive_6) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, gps, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Vívoactive HR | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_vivoactive_hr) (bluetooth) | heart-rate, sleep, steps, activity, gps | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Vívomove | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_vivomove) (bluetooth) | sleep, steps, activity | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Vívomove HR | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_vivomove_hr) (bluetooth) | heart-rate, hrv, sleep, steps, activity, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Vívomove Sport | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_vivomove_sport) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Vívomove Style | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_vivomove_style) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Vívomove Trend | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_vivomove_trend) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Vívosmart | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_vivosmart) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Vívosmart 3 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_vivosmart_3) (bluetooth) | heart-rate, hrv, sleep, steps, activity, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Vívosmart 4 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_vivosmart_4) (bluetooth) | heart-rate, hrv, spo2, sleep, steps, activity, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Vívosmart 5 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_vivosmart_5) (bluetooth) | heart-rate, hrv, spo2, respiration, sleep, steps, activity, energy, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Vívosmart HR | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_vivosmart_hr) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Vívosmart HR Plus | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_vivosmart_hr_plus) (bluetooth) | heart-rate, sleep, steps, activity, gps | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |
| Vívosport | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/garmin#device__garmin_vivosport) (bluetooth) | heart-rate, hrv, sleep, steps, activity, gps, stress | no | no vendor app or account; weather and AGPS need fake OAuth replies, which Gadgetbridge can send |

## Amazfit

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Active | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_active) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Active 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_active_2) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Active 3 Premium | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_active_3_premium) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Active Edge | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_active_edge) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Active Max | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_active_max) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Balance | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_balance) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Balance 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_balance_2) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Balance 2 XT | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_balance_2_xt) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Balance 3 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_balance_3) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Balance Ultra | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_balance_ultra) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Band 5 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_band_5) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Band 7 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_band_7) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Bip | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_bip) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Bip / GTR / GTS / Balance (Zepp OS watches) | watch | [Zepp OS developer docs](https://docs.zepp.com) (vendor-sdk)<br>[harbour-amazfish](https://github.com/piggz/harbour-amazfish) (bluetooth)<br>[zepp-health-cli](https://github.com/m4ary/zepp-health-cli) (cloud-api) | heart-rate, accelerometer, gyroscope<br>heart-rate, sleep, steps<br>heart-rate, sleep, steps | yes<br>no<br>no | a Zepp OS mini-program on the watch<br>auth key from huami-token<br>Zepp account; unofficial API |
| Bip 3 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_bip_3) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Bip 3 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_bip_3_pro) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Bip 5 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_bip_5) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Bip 5 Unity | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_bip_5_unity) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Bip 6 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_bip_6) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Bip Lite | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_bip_lite) (bluetooth) | heart-rate, sleep, steps, activity | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Bip Max | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_bip_max) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Bip S | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_bip_s) (bluetooth) | heart-rate, sleep, steps, activity | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Bip S Lite | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_bip_s_lite) (bluetooth) | heart-rate, sleep, steps, activity | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Bip U | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_bip_u) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Bip U Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_bip_u_pro) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Cheetah | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_cheetah) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Cheetah 2 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_cheetah_2_pro) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Cheetah 2 Ultra | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_cheetah_2_ultra) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Cheetah Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_cheetah_pro) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Cor | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_cor) (bluetooth) | heart-rate, sleep, steps, activity | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Cor 2 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_cor_2) (bluetooth) | heart-rate, sleep, steps, activity | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Falcon | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_falcon) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| GTR | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_gtr) (bluetooth) | heart-rate, sleep, steps, activity | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| GTR 2/2e | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_gtr_2) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| GTR 3 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_gtr_3) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| GTR 3 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_gtr_3_pro) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| GTR 4 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_gtr_4) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| GTR Lite | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_gtr_lite) (bluetooth) | heart-rate, sleep, steps, activity | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| GTR Mini | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_gtr_mini) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| GTS | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_gts) (bluetooth) | heart-rate, sleep, steps, activity | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| GTS 2 Mini | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_gts_2_mini) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| GTS 2/2e | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_gts_2) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| GTS 3 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_gts_3) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| GTS 4 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_gts_4) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| GTS 4 Mini | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_gts_4_mini) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| GTS 4 Mini New | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_gts_4_mini_new) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Helio Ring | ring | [Gadgetbridge](https://gadgetbridge.org/gadgets/rings/amazfit#device__amazfit_helio_ring) (bluetooth)<br>[huami-token](https://github.com/argrento/huami-token) (bluetooth)<br>[ZeppBridge](https://github.com/lingcang728/ZeppBridge) (cloud-api) | heart-rate, hrv, spo2, skin-temperature, sleep, steps, activity, stress<br>heart-rate, sleep<br>heart-rate, hrv, spo2, sleep | no<br>no<br>no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key<br>auth key fetched from Zepp servers with your Zepp login<br>Zepp account; unofficial API |
| Helio Strap | strap | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_helio_strap) (bluetooth)<br>[HelioBar](https://github.com/TirthCodes/HelioBar) (bluetooth)<br>[unstrap](https://github.com/sayed0am/unstrap) (bluetooth)<br>[ridge-helio-strap](https://github.com/TheCommishDeuce/ridge-helio-strap) (cloud-api) | heart-rate, hrv, spo2, skin-temperature, sleep, steps, activity, stress<br>heart-rate<br>heart-rate, hrv, sleep<br>heart-rate, hrv, sleep | no<br>no<br>no<br>no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key<br>HR broadcast<br>pairing; device key<br>Zepp account |
| Neo | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_neo) (bluetooth) | heart-rate, sleep, steps, activity | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Pop | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_pop) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | pairing requirements not documented |
| Pop Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_pop_pro) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | pairing requirements not documented |
| T-Rex | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_trex) (bluetooth) | heart-rate, sleep, steps, activity | no | pairing requirements not documented |
| T-Rex 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_trex_2) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| T-Rex 3 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_trex_3) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| T-Rex 3 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_trex_3_pro) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| T-Rex Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_trex_pro) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | pairing requirements not documented |
| T-Rex Ultra | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_trex_ultra) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| T-Rex Ultra 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_trex_ultra_2) (bluetooth) | heart-rate, spo2, sleep, steps, activity, gps, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Verge Lite | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_verge_lite) (bluetooth) | heart-rate, sleep, steps, activity | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| X | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/amazfit#device__amazfit_x) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |

## Huawei

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Band 10 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_band_10) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Band 11 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_band_11) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Band 11 Pro | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_band_11_pro) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Band 2 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_band_2) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Band 2 Pro | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_band_2_pro) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Band 3 Pro | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_band_3_pro) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Band 3e | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_band_3e) (bluetooth) | sleep, steps, activity | no | no vendor app or account |
| Band 4 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_band_4) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Band 4 Pro | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_band_4_pro) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Band 4e | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_band_4e) (bluetooth) | sleep, steps, activity | no | no vendor app or account |
| Band 6 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_band_6) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Band 7 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_band_7) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Band 8 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_band_8) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Band 9 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_band_9) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Band A2 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_band_a2) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| FreeArc | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/huawei#device__huawei_freearc) (bluetooth) | &nbsp; | no | no vendor app or account |
| FreeBuds 5i | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/huawei#device__huawei_freebuds_5i) (bluetooth) | &nbsp; | no | no vendor app or account |
| FreeBuds 6 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/huawei#device__huawei_freebuds_6) (bluetooth) | &nbsp; | no | no vendor app or account |
| FreeBuds Pro | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/huawei#device__huawei_freebuds_pro) (bluetooth) | &nbsp; | no | no vendor app or account |
| FreeBuds Pro 3 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/huawei#device__huawei_freebuds_pro_3) (bluetooth) | &nbsp; | no | no vendor app or account |
| FreeClip 2 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/huawei#device__huawei_freeclip_2) (bluetooth) | &nbsp; | no | no vendor app or account |
| TalkBand B6 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_talkband_b6) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| TalkBand B7 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_talkband_b7) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch 3 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_3) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch 3 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_3_pro) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch 4 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_4) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch 4 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_4_pro) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch 5 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_5) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch 6 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_6) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch 6 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_6_pro) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch D2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_d2) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch D3 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_d3) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch Fit | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_fit) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch Fit 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_fit_2) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch Fit 3 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_fit_3) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch Fit 4 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_fit_4) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch Fit 4 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_fit_4_pro) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch Fit 5 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_fit_5) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch Fit 5 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_fit_5_pro) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch GT | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_gt) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch GT / Band (Huawei Health) | watch | [Hitrava](https://github.com/CTHRU/Hitrava) (file-export)<br>[Huawei Health Kit](https://developer.huawei.com/consumer/en/hms/huaweihealth) (cloud-api)<br>[huawei_health](https://github.com/and7ey/huawei_health) (cloud-api) | heart-rate, activity, gps<br>heart-rate, spo2, sleep, steps, stress<br>heart-rate, sleep, steps, stress | no<br>no<br>no | Huawei Health app backup or data export<br>Huawei developer account and data-scope approval<br>Huawei account; unofficial |
| Watch GT 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_gt_2) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch GT 2 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_gt_2_pro) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch GT 2e | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_gt_2e) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch GT 3 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_gt_3) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch GT 3 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_gt_3_pro) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch GT 3 SE | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_gt_3_se) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch GT 4 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_gt_4) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch GT 5 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_gt_5) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch GT 5 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_gt_5_pro) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch GT 6 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_gt_6) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch GT 6 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_gt_6_pro) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch GT 7 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_gt_7) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch GT 7 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_gt_7_pro) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch GT Cyber | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_gt_cyber) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch GT Runner | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_gt_runner) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch GT Runner 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_gt_runner_2) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| Watch Ultimate | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_ultimate) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch Ultimate 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__huawei_watch_ultimate_2) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |

## Xiaomi

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Body Composition Scale 2 | scale | [Gadgetbridge](https://gadgetbridge.org/gadgets/scales/xiaomi#device__xiaomi_body_composition_scale_2) (bluetooth) | weight | no | no vendor app or account |
| Hipee Smart Posture Corrector P1 | other | [Gadgetbridge](https://gadgetbridge.org/gadgets/others/xiaomi#device__xiaomi_hipee_smart_posture_corrector_p1) (bluetooth) | &nbsp; | no | no vendor app or account |
| Mi Band 1 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_band_1) (bluetooth) | sleep, steps, activity | no | no vendor app or account |
| Mi Band 10 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_band_10) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Mi Band 10 Pro | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_band_10_pro) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Mi Band 11 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_band_11) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Mi Band 11 Active | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_band_11_active) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Mi Band 1A | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_band_1a) (bluetooth) | sleep, steps, activity | no | no vendor app or account |
| Mi Band 1S | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_band_1s) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Mi Band 2 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_band_2) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Mi Band 2-7 | band | [MiBand2](https://github.com/creotiv/MiBand2) (bluetooth)<br>[miband-HR-python](https://github.com/danielsousaoliveira/miband-HR-python) (bluetooth) | heart-rate, accelerometer, steps<br>heart-rate | yes<br>no | Mi Band 2 only<br>auth key from huami-token |
| Mi Band 3 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_band_3) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Mi Band 4 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_band_4) (bluetooth) | heart-rate, sleep, steps, activity | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Mi Band 4C | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_band_4c) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Mi Band 5 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_band_5) (bluetooth) | heart-rate, sleep, steps, activity, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Mi Band 6 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_band_6) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Mi Band 7 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_band_7) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | auth key from a Zepp / Zepp Life account: pair once in the vendor app, then extract the key |
| Mi Band 7 Pro | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_band_7_pro) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Mi Band 8 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_band_8) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Mi Band 8 Active | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_band_8_active) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Mi Band 8 Pro | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_band_8_pro) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Mi Band 9 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_band_9) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Mi Band 9 Active | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_band_9_active) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Mi Band 9 Pro | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_band_9_pro) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Mi Scale / Mi Body Composition Scale 2 | scale | [Home Assistant Xiaomi BLE](https://www.home-assistant.io/integrations/xiaomi_ble) (bluetooth)<br>[openScale](https://github.com/oliexdev/openScale) (bluetooth)<br>[xiaomi_mi_scale](https://github.com/lolouk44/xiaomi_mi_scale) (bluetooth) | weight<br>weight<br>weight | no<br>no<br>no | nothing<br>nothing<br>nothing; reads broadcasts |
| Mi Watch Color Sport | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_watch_color_sport) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Mi Watch Lite | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_mi_watch_lite) (bluetooth) | heart-rate, sleep, steps, activity, energy | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Smart Band 8 / 9 / 10 | band | [freeband](https://github.com/cobanov/freeband) (bluetooth)<br>[better-mi-fitness-sync](https://github.com/ilyasaftr/better-mi-fitness-sync) (phone-health-store)<br>[mifit](https://github.com/Jenwein/mifit) (cloud-api) | heart-rate, sleep, steps<br>heart-rate, spo2, sleep, steps<br>heart-rate, spo2, sleep, steps | no<br>no<br>no | Band 10; no Xiaomi account<br>Mi Fitness login<br>Xiaomi account; unofficial API |
| Smart Scale 2 | scale | [Gadgetbridge](https://gadgetbridge.org/gadgets/scales/xiaomi#device__xiaomi_smart_scale_2) (bluetooth) | weight | no | no vendor app or account |
| Watch 5 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_watch_5) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Watch S1 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_watch_s1) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Watch S1 Active | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_watch_s1_active) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Watch S1 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_watch_s1_pro) (bluetooth) | heart-rate, spo2, skin-temperature, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Watch S3 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_watch_s3) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Watch S4 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_watch_s4) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Watch S5 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_watch_s5) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |

## Anker Soundcore

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Soundcore A1 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_a1) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore A2 NC | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_a2_nc) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore A30i | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_a30i) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore A3i | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_a3i) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore AeroFit 2 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_aerofit_2) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore K20i | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_k20i) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore Liberty 3 Pro | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_liberty_3_pro) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore Liberty 4 NC | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_liberty_4_nc) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore Life Tune | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_life_tune) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore Life Tune XR | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_life_tune_xr) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore P2 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_p2) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore P2 Mini | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_p2_mini) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore P20i | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_p20i) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore P2i | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_p2i) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore P3 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_p3) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore P30i | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_p30i) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore P31i | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_p31i) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore P3i | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_p3i) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore P40i | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_p40i) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore P41i | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_p41i) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore P42i | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_p42i) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore Q30 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_q30) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore R50i NC | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_r50i_nc) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore Space One | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_space_one) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore Sport X20 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_sport_x20) (bluetooth) | &nbsp; | no | no vendor app or account |
| Soundcore V20i | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/anker#device__anker_soundcore_v20i) (bluetooth) | &nbsp; | no | no vendor app or account |

## Sony

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| LinkBuds | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/sony#device__sony_linkbuds) (bluetooth) | &nbsp; | no | no vendor app or account |
| LinkBuds S | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/sony#device__sony_linkbuds_s) (bluetooth) | &nbsp; | no | no vendor app or account |
| Liveview | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/sony#device__sony_ericsson_liveview) (bluetooth) | &nbsp; | no | no vendor app or account |
| REON Pocket Pro | other | [Gadgetbridge](https://gadgetbridge.org/gadgets/others/sony#device__sony_reon_pocket_pro) (bluetooth) | &nbsp; | no | no vendor app or account |
| SWR12 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/sony#device__sony_swr12) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Wena 3 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/sony#device__sony_wena_3) (bluetooth) | heart-rate, sleep, steps, activity, energy, stress | no | no vendor app or account |
| WF-1000XM3 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/sony#device__sony_wf-1000xm3) (bluetooth) | &nbsp; | no | no vendor app or account |
| WF-1000XM4 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/sony#device__sony_wf-1000xm4) (bluetooth) | &nbsp; | no | no vendor app or account |
| WF-1000XM5 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/sony#device__sony_wf-1000xm5) (bluetooth) | &nbsp; | no | no vendor app or account |
| WF-C500 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/sony#device__sony_wf-c500) (bluetooth) | &nbsp; | no | no vendor app or account |
| WF-C510 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/sony#device__sony_wf-c510) (bluetooth) | &nbsp; | no | no vendor app or account |
| WF-C700N | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/sony#device__sony_wf-c700n) (bluetooth) | &nbsp; | no | no vendor app or account |
| WF-C710N | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/sony#device__sony_wf-c710n) (bluetooth) | &nbsp; | no | no vendor app or account |
| WF-SP800N | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/sony#device__sony_wf-sp800n) (bluetooth) | &nbsp; | no | no vendor app or account |
| WH-1000XM2 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/sony#device__sony_wh-1000xm2) (bluetooth) | &nbsp; | no | no vendor app or account |
| WH-1000XM3 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/sony#device__sony_wh-1000xm3) (bluetooth) | &nbsp; | no | no vendor app or account |
| WH-1000XM4 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/sony#device__sony_wh-1000xm4) (bluetooth) | &nbsp; | no | no vendor app or account |
| WH-1000XM5 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/sony#device__sony_wh-1000xm5) (bluetooth) | &nbsp; | no | no vendor app or account |
| WH-1000XM6 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/sony#device__sony_wh-1000xm6) (bluetooth) | &nbsp; | no | no vendor app or account |
| WH-CH720N | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/sony#device__sony_wh-ch720n) (bluetooth) | &nbsp; | no | no vendor app or account |
| WH-ULT900N | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/sony#device__sony_wh-ult900n) (bluetooth) | &nbsp; | no | no vendor app or account |
| WI-C100 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/sony#device__sony_wi-c100) (bluetooth) | &nbsp; | no | no vendor app or account |
| WI-SP600N | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/sony#device__sony_wi-sp600n) (bluetooth) | &nbsp; | no | no vendor app or account |

## Xiaomi (Redmi)

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Buds 3 Pro | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/xiaomi#device__xiaomi_redmi_buds_3_pro) (bluetooth) | &nbsp; | no | no vendor app or account |
| Buds 4 Active | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/xiaomi#device__xiaomi_redmi_buds_4_active) (bluetooth) | &nbsp; | no | no vendor app or account |
| Buds 5 Pro | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/xiaomi#device__xiaomi_redmi_buds_5_pro) (bluetooth) | &nbsp; | no | no vendor app or account |
| Buds 6 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/xiaomi#device__xiaomi_redmi_buds_6) (bluetooth) | &nbsp; | no | no vendor app or account |
| Buds 6 Active | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/xiaomi#device__xiaomi_redmi_buds_6_active) (bluetooth) | &nbsp; | no | no vendor app or account |
| Buds 6 Lite | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/xiaomi#device__xiaomi_redmi_buds_6_lite) (bluetooth) | &nbsp; | no | no vendor app or account |
| Buds 6 Pro | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/xiaomi#device__xiaomi_redmi_buds_6_pro) (bluetooth) | &nbsp; | no | no vendor app or account |
| Buds 8 Active | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/xiaomi#device__xiaomi_redmi_buds_8_active) (bluetooth) | &nbsp; | no | no vendor app or account |
| Buds 8 Lite | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/xiaomi#device__xiaomi_redmi_buds_8_lite) (bluetooth) | &nbsp; | no | no vendor app or account |
| Smart Band 2 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_redmi_smart_band_2) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Smart Band 3 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_redmi_smart_band_3) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Smart Band Pro | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_redmi_smart_band_pro) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Watch 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_redmi_watch_2) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Watch 2 Lite | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_redmi_watch_2_lite) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Watch 3 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_redmi_watch_3) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Watch 3 Active | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_redmi_watch_3_active) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Watch 4 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_redmi_watch_4) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Watch 5 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_redmi_watch_5) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Watch 5 Active | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_redmi_watch_5_active) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Watch 5 Lite | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_redmi_watch_5_lite) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Watch 6 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_redmi_watch_6) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Watch 6 Active | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_redmi_watch_6_active) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |
| Watch Move | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/xiaomi#device__xiaomi_redmi_watch_move) (bluetooth) | heart-rate, spo2, sleep, steps, activity, energy, stress | no | auth key from a Xiaomi account: pair once in Mi Fitness / Xiaomi Wear, then extract the key |

## Colmi

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| i28 Ultra | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_colmi_i28_ultra) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| i31 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fitcloud#device__fitpro_colmi_i31) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| P10 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/gloryfit#device__colmi_p10) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| P76 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_colmi_p76) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | no vendor app or account |
| P80 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_colmi_p80) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | no vendor app or account |
| P81 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_colmi_p81) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | no vendor app or account |
| R02 | ring | [example-data-collection-colmi-r02](https://github.com/edgeimpulse/example-data-collection-colmi-r02) (bluetooth)<br>[colmi_r02_client](https://github.com/tahnok/colmi_r02_client) (bluetooth)<br>[Gadgetbridge](https://gadgetbridge.org/gadgets/rings/yawell#device__colmi_r02) (bluetooth)<br>[ATC_RF03_Ring](https://github.com/atc1441/ATC_RF03_Ring) (open-firmware) | ppg-raw, accelerometer<br>heart-rate, spo2, steps<br>heart-rate, hrv, spo2, sleep, steps, activity, stress<br>&nbsp; | yes<br>no<br>no<br>no | nothing; modified firmware recommended for faster streaming<br>no vendor app or account<br>no vendor app or account<br>flash custom firmware over the air |
| R02 / R06 / R09 / R10 / R12 | ring | [colmi_r02_client](https://github.com/tahnok/colmi_r02_client) (bluetooth)<br>[colmi_r06_fbp](https://github.com/CitizenOneX/colmi_r06_fbp) (bluetooth)<br>[ha-colmi-ble](https://github.com/DavidWAbrahams/ha-colmi-ble) (bluetooth) | heart-rate, accelerometer, spo2, steps<br>heart-rate, ppg-raw, accelerometer<br>heart-rate, spo2, steps | yes<br>yes<br>no | nothing; no auth<br>nothing<br>nothing |
| R03 | ring | [colmi_r02_client](https://github.com/tahnok/colmi_r02_client) (bluetooth)<br>[Gadgetbridge](https://gadgetbridge.org/gadgets/rings/yawell#device__colmi_r03) (bluetooth)<br>[ATC_RF03_Ring](https://github.com/atc1441/ATC_RF03_Ring) (open-firmware) | heart-rate, spo2, steps<br>heart-rate, hrv, spo2, sleep, steps, activity, stress<br>&nbsp; | no<br>no<br>no | no vendor app or account<br>no vendor app or account<br>flash custom firmware over the air |
| R06 | ring | [colmi_r02_client](https://github.com/tahnok/colmi_r02_client) (bluetooth)<br>[Gadgetbridge](https://gadgetbridge.org/gadgets/rings/yawell#device__colmi_r06) (bluetooth)<br>[ATC_RF03_Ring](https://github.com/atc1441/ATC_RF03_Ring) (open-firmware) | heart-rate, spo2, steps<br>heart-rate, hrv, spo2, sleep, steps, activity, stress<br>&nbsp; | no<br>no<br>no | no vendor app or account<br>no vendor app or account<br>flash custom firmware over the air |
| R07 | ring | [Gadgetbridge](https://gadgetbridge.org/gadgets/rings/yawell#device__colmi_r07) (bluetooth) | heart-rate, hrv, spo2, sleep, steps, activity, stress | no | no vendor app or account |
| R09 | ring | [Gadgetbridge](https://gadgetbridge.org/gadgets/rings/yawell#device__colmi_r09) (bluetooth) | heart-rate, hrv, spo2, skin-temperature, sleep, steps, activity, stress | no | no vendor app or account |
| R10 | ring | [Gadgetbridge](https://gadgetbridge.org/gadgets/rings/yawell#device__colmi_r10) (bluetooth) | heart-rate, hrv, spo2, sleep, steps, activity, stress | no | no vendor app or account |
| R12 | ring | [Gadgetbridge](https://gadgetbridge.org/gadgets/rings/yawell#device__colmi_r12) (bluetooth) | heart-rate, hrv, spo2, sleep, steps, activity, stress | no | no vendor app or account |
| V72 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_colmi_v72) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| V73 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_colmi_v73) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| V76 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_colmi_v76) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| V89 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_colmi_v89) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | no vendor app or account |

## Honor

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Band 10 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__honor_band_10) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Band 3 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__honor_band_3) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Band 4 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__honor_band_4) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Band 5 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__honor_band_5) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Band 6 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__honor_band_6) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Band 7 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__honor_band_7) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Band 9 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__honor_band_9) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Magic Watch | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__honor_magic_watch) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| MagicWatch 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__honor_magicwatch_2) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch 4 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__honor_watch_4) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch 4 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__honor_watch_4_pro) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch 5 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__honor_watch_5) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch 5 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__honor_watch_5_pro) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch 6 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__honor_watch_6) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch GS 3 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__honor_watch_gs_3) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch GS Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/huawei-honor#device__honor_watch_gs_pro) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |

## Casio

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| ECB-S100 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/casio#device__casio_ecb-s100) (bluetooth) | &nbsp; | no | no vendor app or account |
| GB-5600B | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/casio#device__casio_gb-5600b) (bluetooth) | &nbsp; | no | no vendor app or account |
| GB-6900B | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/casio#device__casio_gb-6900b) (bluetooth) | &nbsp; | no | no vendor app or account |
| GB-X6900B | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/casio#device__casio_gb-x6900b) (bluetooth) | &nbsp; | no | no vendor app or account |
| GBD-100 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/casio#device__casio_gbd-100) (bluetooth) | sleep, steps, activity | no | no vendor app or account |
| GBD-200 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/casio#device__casio_gbd-200) (bluetooth) | sleep, steps, activity | no | no vendor app or account |
| GBD-H1000 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/casio#device__casio_gbd-h1000) (bluetooth) | sleep, steps, activity | no | no vendor app or account |
| GBX-100 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/casio#device__casio_gbx-100) (bluetooth) | sleep, steps, activity | no | no vendor app or account |
| GG-B100 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/casio#device__casio_gg-b100) (bluetooth) | steps, activity | no | no vendor app or account |
| GMW-B5000 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/casio#device__casio_gmw-b5000) (bluetooth) | &nbsp; | no | no vendor app or account |
| GW-B5600 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/casio#device__casio_gw-b5600) (bluetooth) | &nbsp; | no | no vendor app or account |
| STB-1000 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/casio#device__casio_stb-1000) (bluetooth) | &nbsp; | no | no vendor app or account |

## Nothing

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| CMF Buds 2 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/nothing#device__nothing_cmf_buds_2) (bluetooth) | &nbsp; | no | no vendor app or account |
| CMF Buds 2 Plus | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/nothing#device__nothing_cmf_buds_2_plus) (bluetooth) | &nbsp; | no | no vendor app or account |
| CMF Buds 2a | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/nothing#device__nothing_cmf_buds_2a) (bluetooth) | &nbsp; | no | no vendor app or account |
| CMF Buds Pro 2 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/nothing#device__nothing_cmf_buds_pro_2) (bluetooth) | &nbsp; | no | no vendor app or account |
| CMF Watch Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/nothing#device__nothing_cmf_watch_pro) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | auth key from the CMF Watch app account, extracted after vendor pairing |
| CMF Watch Pro 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/nothing#device__nothing_cmf_watch_pro_2) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | no vendor app or account |
| CMF Watch Pro 3 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/nothing#device__nothing_cmf_watch_pro_3) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | no vendor app or account |
| Ear (1) | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/nothing#device__nothing_ear_1) (bluetooth) | &nbsp; | no | no vendor app or account |
| Ear (2) | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/nothing#device__nothing_ear_2) (bluetooth) | &nbsp; | no | no vendor app or account |
| Ear (a) | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/nothing#device__nothing_ear_a) (bluetooth) | &nbsp; | no | no vendor app or account |
| Ear (open) | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/nothing#device__nothing_ear_open) (bluetooth) | &nbsp; | no | no vendor app or account |
| Ear (Stick) | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/nothing#device__nothing_ear_stick) (bluetooth) | &nbsp; | no | no vendor app or account |

## FitPro (white-label)

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| BRAZ7HARRY | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fitpro#device__fitpro_braz7harry) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| D13 116Plus | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fitpro#device__fitpro_d13_116plus) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Fit1900 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fitpro#device__fitpro_fit_1900) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| LH716 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fitpro#device__fitpro_lh716) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| M4 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fitpro#device__fitpro_m4) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| M6 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fitpro#device__fitpro_m6) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| SERIES 11 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fitpro#device__fitpro_series_11) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Sunset 6 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fitpro#device__fitpro_sunset_6) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch7 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fitpro#device__fitpro_watch_7) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Y68 (Unbranded) | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fitpro#device__fitpro_y68) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| YBW-05 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fitpro#device__fitpro_ybw_05) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |

## Moyoung / Da Fit (white-label)

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| C20 (brandless) | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_c20) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| C20 Pro (brandless) | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_c20_pro) (bluetooth) | heart-rate, spo2, sleep, steps, activity, blood-pressure | no | no vendor app or account |
| HC96 (brandless) | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_hc96) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| KT80 (brandless) | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_kt80) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| KW19-B | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_kw19_b) (bluetooth) | heart-rate, spo2, sleep, steps, activity, blood-pressure | no | no vendor app or account |
| L70 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_l70) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | no vendor app or account |
| MT55 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_mt55) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| P22B1 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_p22b1) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| R50 Pro (brandless) | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_r50_pro) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| ZL02D | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_zl02d) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | no vendor app or account |

## Realme

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Buds Air 5 Pro | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/realme#device__realme_buds_air_5_pro) (bluetooth) | &nbsp; | no | no vendor app or account |
| Buds Air 6 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/realme#device__realme_buds_air_6) (bluetooth) | &nbsp; | no | no vendor app or account |
| Buds Air 6 Pro | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/realme#device__realme_buds_air_6_pro) (bluetooth) | &nbsp; | no | no vendor app or account |
| Buds T100 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/realme#device__realme_buds_t100) (bluetooth) | &nbsp; | no | no vendor app or account |
| Buds T110 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/realme#device__realme_buds_t110) (bluetooth) | &nbsp; | no | no vendor app or account |
| Buds T200 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/realme#device__realme_buds_t200) (bluetooth) | &nbsp; | no | no vendor app or account |
| Buds T300 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/realme#device__realme_buds_t300) (bluetooth) | &nbsp; | no | no vendor app or account |
| Buds T500 Pro | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/realme#device__realme_buds_t500_pro) (bluetooth) | &nbsp; | no | no vendor app or account |
| Watch 5 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/veryfit#device__realme_watch_5) (bluetooth) | heart-rate, hrv, sleep, steps, activity, stress | no | no vendor app or account |

## Samsung

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Galaxy Buds (2019) | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/samsung#device__samsung_galaxy_buds_2019) (bluetooth) | &nbsp; | no | no vendor app or account |
| Galaxy Buds 2 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/samsung#device__samsung_galaxy_buds_2) (bluetooth) | &nbsp; | no | no vendor app or account |
| Galaxy Buds 2 Pro | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/samsung#device__samsung_galaxy_buds_2_pro) (bluetooth) | &nbsp; | no | no vendor app or account |
| Galaxy Buds 3 Pro | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/samsung#device__samsung_galaxy_buds_3_pro) (bluetooth) | &nbsp; | no | no vendor app or account |
| Galaxy Buds Live | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/samsung#device__samsung_galaxy_buds_live) (bluetooth) | &nbsp; | no | no vendor app or account |
| Galaxy Buds Pro | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/samsung#device__samsung_galaxy_buds_pro) (bluetooth) | &nbsp; | no | no vendor app or account |
| Galaxy Ring | ring | [SamsungOpenRing](https://github.com/TheVellichor/SamsungOpenRing) (bluetooth)<br>[Samsung Health Data SDK](https://developer.samsung.com/health/data/overview.html) (phone-health-store) | &nbsp;<br>heart-rate, skin-temperature, sleep, steps | no<br>no | nothing; gestures only<br>Samsung Health and an Android app |
| Galaxy Watch4 and later (Wear OS) | watch | [Samsung Health Sensor SDK](https://developer.samsung.com/health/sensor/overview.html) (vendor-sdk)<br>[WearOSSensors](https://github.com/GeoTecINIT/WearOSSensors) (vendor-sdk)<br>[Samsung Health Data SDK](https://developer.samsung.com/health/data/overview.html) (phone-health-store) | heart-rate, hrv, ppg-raw, ecg, accelerometer, spo2, skin-temperature, eda<br>heart-rate, accelerometer, gyroscope<br>heart-rate, spo2, skin-temperature, sleep, steps | yes<br>yes<br>no | a Wear OS app; developer mode for testing, Samsung partner approval to ship<br>a Wear OS app you install<br>Samsung Health 6.30.2+ and an Android app |
| Gear Fit | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/samsung#device__samsung_gear_fit) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |

## Dexcom

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| G4 Platinum | cgm | [xDrip wixel bridge](https://github.com/StephenBlackWasAlreadyTaken/wixel-xDrip) (bluetooth)<br>[openxshareble](https://github.com/openaps/openxshareble) (bluetooth)<br>[dexcom_reader](https://github.com/openaps/dexcom_reader) (usb) | glucose<br>glucose<br>glucose | yes<br>no<br>no | Self-built wixel bridge that hears the transmitter's radio<br>G4 receiver with Share<br>G4 receiver and USB cable |
| G5 | cgm | [Dexcom-ESP32-Reader](https://github.com/TheEpicBigBoss/Dexcom-ESP32-Reader) (bluetooth)<br>[CGMBLEKit (Loop)](https://github.com/LoopKit/CGMBLEKit) (bluetooth)<br>[Lookout (OpenAPS rig)](https://github.com/xdrip-js/Lookout) (bluetooth)<br>[pydexcom (Dexcom Share follower cloud)](https://github.com/gagebenne/pydexcom) (cloud-api) | glucose<br>glucose<br>glucose<br>glucose | yes<br>no<br>no<br>no | ESP32 board<br>Transmitter ID<br>Linux rig with BLE<br>Dexcom account with Share on and the Dexcom app uploading |
| G6 | cgm | [Dexcom-ESP32-Reader](https://github.com/TheEpicBigBoss/Dexcom-ESP32-Reader) (bluetooth)<br>[CGMBLEKit (Loop)](https://github.com/LoopKit/CGMBLEKit) (bluetooth)<br>[esphome-dexcom](https://github.com/Fabian-Schmidt/esphome-dexcom) (bluetooth)<br>[xDrip+](https://github.com/NightscoutFoundation/xDrip) (bluetooth)<br>[Dexcom Developer API v3](https://developer.dexcom.com/docs/dexcomv3/endpoint-overview) (cloud-api)<br>[pydexcom (Dexcom Share follower cloud)](https://github.com/gagebenne/pydexcom) (cloud-api) | glucose<br>glucose<br>glucose<br>glucose<br>glucose<br>glucose | yes<br>no<br>no<br>no<br>no<br>no | ESP32 board<br>Transmitter ID<br>ESP32 running ESPHome<br>Transmitter ID<br>Registered developer app; production needs Dexcom approval (Limited Access up to 5 users)<br>Dexcom account with Share on and the Dexcom app uploading |
| G7 | cgm | [AheadBLE (Android)](https://github.com/NootedNoot/ahead-ble) (bluetooth)<br>[G7SensorKit (Loop)](https://github.com/LoopKit/G7SensorKit) (bluetooth)<br>[Juggluco](https://www.juggluco.nl/Juggluco/sensors) (bluetooth)<br>[nanodrip (ESP32-S3)](https://github.com/khimaros/nanodrip) (bluetooth)<br>[xDrip+ direct](https://androidaps.readthedocs.io/en/latest/CompatibleCgms/DexcomG7.html) (bluetooth)<br>[Dexcom Developer API v3](https://developer.dexcom.com/docs/dexcomv3/endpoint-overview) (cloud-api)<br>[pydexcom (Dexcom Share follower cloud)](https://github.com/gagebenne/pydexcom) (cloud-api) | glucose<br>glucose<br>glucose<br>glucose<br>glucose<br>glucose<br>glucose | no<br>no<br>no<br>no<br>no<br>no<br>no | Android phone<br>Official G7 app paired at the same time<br>Scan the applicator's data matrix and accept pairing<br>ESP32-S3 board; replaces the Dexcom app<br>Pairing code from the applicator; Dexcom app removed (one app per sensor)<br>Registered developer app; production needs Dexcom approval (Limited Access up to 5 users)<br>Dexcom account with Share on and the Dexcom app uploading |
| G7 15 Day | cgm | [Dexcom Developer API v3](https://developer.dexcom.com/docs/dexcomv3/endpoint-overview) (cloud-api) | glucose | no | Registered developer app; production needs Dexcom approval (Limited Access up to 5 users) |
| ONE | cgm | [Dexcom Developer API v3](https://developer.dexcom.com/docs/dexcomv3/endpoint-overview) (cloud-api) | glucose | no | Registered developer app; production needs Dexcom approval (Limited Access up to 5 users) |
| ONE+ | cgm | [Juggluco](https://www.juggluco.nl/Juggluco/sensors) (bluetooth)<br>[nanodrip (ESP32-S3)](https://github.com/khimaros/nanodrip) (bluetooth)<br>[xDrip+ direct](https://androidaps.readthedocs.io/en/latest/CompatibleCgms/DexcomG7.html) (bluetooth)<br>[Dexcom Developer API v3](https://developer.dexcom.com/docs/dexcomv3/endpoint-overview) (cloud-api) | glucose<br>glucose<br>glucose<br>glucose | no<br>no<br>no<br>no | Scan the applicator's data matrix and accept pairing<br>ESP32-S3 board; replaces the Dexcom app<br>Pairing code; Dexcom app removed<br>Registered developer app; production needs Dexcom approval (Limited Access up to 5 users) |
| Stelo | cgm | [nanodrip (ESP32-S3)](https://github.com/khimaros/nanodrip) (bluetooth)<br>[xDrip+ direct](https://androidaps.readthedocs.io/en/latest/CompatibleCgms/DexcomG7.html) (bluetooth) | glucose<br>glucose | no<br>no | ESP32-S3 board; replaces the Stelo app<br>Pairing code; Stelo app removed |

## Pebble

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| 2 Duo | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/pebble#device__pebble_2_duo) (bluetooth)<br>[PebbleOS](https://github.com/coredevices/PebbleOS) (open-firmware) | sleep, steps, activity<br>&nbsp; | no<br>no | no vendor app or account<br>build and flash the open firmware |
| Classic | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/pebble#device__pebble_classic) (bluetooth) | &nbsp; | no | no vendor app or account |
| Classic 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/pebble#device__pebble_classic_2) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Steel | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/pebble#device__pebble_steel) (bluetooth) | &nbsp; | no | no vendor app or account |
| Time | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/pebble#device__pebble_time) (bluetooth) | sleep, steps, activity | no | no vendor app or account |
| Time 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/pebble#device__pebble_time_2) (bluetooth)<br>[PebbleOS](https://github.com/coredevices/PebbleOS) (open-firmware) | heart-rate, spo2, sleep, steps, activity<br>&nbsp; | no<br>no | no vendor app or account<br>build and flash the open firmware |
| Time Round | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/pebble#device__pebble_time_round) (bluetooth) | sleep, steps, activity | no | no vendor app or account |
| Time Steel | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/pebble#device__pebble_time_steel) (bluetooth) | sleep, steps, activity | no | no vendor app or account |

## Withings

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Body+ / Body Smart / Body Scan (scales) | scale | [openwithings](https://github.com/totruok/openwithings) (bluetooth)<br>[Withings Public Health Data API](https://developer.withings.com/api-reference) (cloud-api)<br>[withings-sync](https://github.com/jaroslawhartman/withings-sync) (cloud-api) | weight<br>weight<br>weight | no<br>no<br>no | scale in Bluetooth mode<br>Withings account and developer app<br>Withings account |
| BPM Connect | cuff | [Withings Public Health Data API](https://developer.withings.com/api-reference) (cloud-api) | heart-rate, blood-pressure | no | Withings account and developer app |
| ScanWatch | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/withings#device__withings_scanwatch) (bluetooth) | heart-rate, ecg, spo2, sleep, steps, activity | yes | no vendor app or account |
| ScanWatch / ScanWatch 2 | watch | [Withings Advanced Research API](https://developer.withings.com/openapi.yaml) (cloud-api)<br>[Withings Public Health Data API](https://developer.withings.com/api-reference) (cloud-api)<br>[withouthings](https://github.com/DavidVentura/withouthings) (bluetooth) | ppg-raw, accelerometer<br>heart-rate, ecg, spo2, skin-temperature, sleep, steps<br>heart-rate, skin-temperature, respiration, steps | yes<br>yes<br>no | a Withings research agreement; ScanWatch only<br>Withings account and developer app; 2026 terms bar third-party sharing and AI input<br>pairing; ScanWatch 2 only |
| ScanWatch 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/withings#device__withings_scanwatch_2) (bluetooth) | heart-rate, ecg, spo2, sleep, steps, activity | yes | no vendor app or account |
| ScanWatch Light | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/withings#device__withings_scanwatch_light) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Sleep Analyzer | other | [Withings Public Health Data API](https://developer.withings.com/api-reference) (cloud-api) | heart-rate, respiration, sleep | no | Withings account and developer app |
| Steel HR | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/withings#device__withings_steel_hr) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |

## GloryFit (white-label)

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| D3 (brandless) | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/gloryfit#device__gloryfit_d3) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| R1 (brandless) | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/gloryfit#device__gloryfit_r1) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| S52 (brandless) | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/gloryfit#device__gloryfit_s52) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| Swiss Peak | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/gloryfit#device__gloryfit_swiss_peak) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| T70 (brandless) | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/gloryfit#device__gloryfit_t70) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| Y6 (brandless) | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/gloryfit#device__gloryfit_y6) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| Y66 (brandless) | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/gloryfit#device__gloryfit_y66) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |

## Polar

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| H10 | strap | [bleakheart](https://github.com/fsmeraldi/bleakheart) (bluetooth)<br>[Gadgetbridge](https://gadgetbridge.org/gadgets/hr-bands/polar#device__polar_h10) (bluetooth)<br>[polar-ble-sdk](https://github.com/polarofficial/polar-ble-sdk) (bluetooth)<br>[Bluetooth Heart Rate Service 1.0](https://www.bluetooth.com/specifications/specs/heart-rate-service-1-0) (bluetooth) | heart-rate, hrv, ecg, accelerometer<br>heart-rate, hrv<br>heart-rate, hrv, ecg, accelerometer<br>heart-rate, hrv | yes<br>yes<br>yes<br>no | nothing<br>no vendor app or account<br>none; official SDK, no account<br>nothing; standard HR service |
| H9 | strap | [Gadgetbridge](https://gadgetbridge.org/gadgets/hr-bands/polar#device__polar_h9) (bluetooth)<br>[Bluetooth Heart Rate Service 1.0](https://www.bluetooth.com/specifications/specs/heart-rate-service-1-0) (bluetooth)<br>[polar-ble-sdk](https://github.com/polarofficial/polar-ble-sdk) (bluetooth) | heart-rate, hrv<br>heart-rate, hrv<br>heart-rate, hrv | yes<br>no<br>no | no vendor app or account<br>nothing<br>none; official SDK, no account |
| Loop / 360 | band | [polar-ble-sdk](https://github.com/polarofficial/polar-ble-sdk) (bluetooth)<br>[Polar AccessLink API](https://www.polar.com/accesslink-api) (cloud-api) | heart-rate, ppg-raw, accelerometer<br>heart-rate, sleep, activity | yes<br>no | nothing<br>Polar Flow account and AccessLink client |
| OH1 | band | [polar-ble-sdk](https://github.com/polarofficial/polar-ble-sdk) (bluetooth)<br>[polarpy](https://github.com/wideopensource/polarpy) (bluetooth) | heart-rate, ppg-raw, accelerometer<br>ppg-raw, accelerometer | yes<br>yes | nothing<br>nothing |
| V800 | watch | [v800_downloader](https://github.com/profanum429/v800_downloader) (usb) | heart-rate, activity, gps | no | USB cable |
| Vantage V3 / Grit X2 / Ignite 3 / Pacer (watches) | watch | [polar-ble-sdk](https://github.com/polarofficial/polar-ble-sdk) (bluetooth)<br>[polar-flow-export](https://github.com/gabrielreid/polar-flow-export) (file-export)<br>[Polar AccessLink API](https://www.polar.com/accesslink-api) (cloud-api) | heart-rate, hrv, ppg-raw, accelerometer<br>heart-rate, activity, gps<br>heart-rate, hrv, sleep, activity, gps | yes<br>no<br>no | sharing switched on at the watch for each phone; raw streams only live, from the pre-workout screen<br>Polar Flow account<br>Polar Flow account and AccessLink client registration |
| Verity Sense | band | [polar-ble-sdk](https://github.com/polarofficial/polar-ble-sdk) (bluetooth)<br>[polar-ble-tools](https://github.com/zyf0717/polar-ble-tools) (bluetooth)<br>[Bluetooth Heart Rate Service 1.0](https://www.bluetooth.com/specifications/specs/heart-rate-service-1-0) (bluetooth) | heart-rate, hrv, ppg-raw, accelerometer, gyroscope<br>ppg-raw, accelerometer<br>heart-rate | yes<br>yes<br>no | nothing; SDK mode on the sensor<br>nothing<br>nothing |

## Abbott

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| FreeStyle Libre (14-day, Libre 1) | cgm | [LimiTTer DIY transmitter](https://github.com/JoernL/LimiTTer) (bluetooth)<br>[xDrip+ with a clip-on NFC-to-BLE transmitter](https://xdrip.readthedocs.io/en/latest/install/libreBT) (bluetooth)<br>[GlucoseDirect (iOS) with a Bubble](https://github.com/creepymonster/GlucoseDirect) (bluetooth)<br>[glucometerutils via the FreeStyle Libre reader](https://github.com/glucometers-tech/glucometerutils) (usb) | glucose<br>glucose<br>glucose<br>glucose | yes<br>yes<br>no<br>no | Self-built Arduino NFC-to-BLE transmitter<br>MiaoMiao, Bubble or similar transmitter; no Abbott account<br>Bubble transmitter<br>Abbott's handheld reader and a USB cable |
| FreeStyle Libre 2 | cgm | [GlucoseDirect (iOS)](https://github.com/creepymonster/GlucoseDirect) (bluetooth)<br>[Juggluco](https://www.juggluco.nl/Juggluco/sensors) (bluetooth)<br>[Patched LibreLink app feeding xDrip+](https://github.com/szpaku80/Libre2-patched-App) (bluetooth)<br>[xDrip+ direct](https://github.com/NightscoutFoundation/xDrip) (bluetooth)<br>[Abbott Libre Data Sharing API](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K223537) (cloud-api)<br>[nightscout-librelink-up (LibreLinkUp follower cloud)](https://github.com/timoschlueter/nightscout-librelink-up) (cloud-api) | glucose<br>glucose<br>glucose<br>glucose<br>glucose<br>glucose | no<br>no<br>no<br>no<br>no<br>no | European sensor<br>NFC scan to connect; Juggluco can also start the sensor<br>A patched copy of Abbott's app<br>Sensor started or scanned by NFC<br>Prior authorisation from Abbott as a partner<br>Abbott app uploading to LibreView, plus a LibreLinkUp follower login |
| FreeStyle Libre 2 Plus | cgm | [Juggluco](https://www.juggluco.nl/Juggluco/sensors) (bluetooth) | glucose | no | NFC scan to connect; Juggluco can also start the sensor |
| FreeStyle Libre 3 | cgm | [Juggluco](https://www.juggluco.nl/Juggluco/sensors) (bluetooth)<br>[Libre3Bridge (iOS library)](https://github.com/EasyLars/Libre3Bridge) (bluetooth)<br>[LibreLoop (Loop plugin)](https://github.com/LoopKit/LibreLoop) (bluetooth)<br>[Abbott Libre Data Sharing API](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm?ID=K223537) (cloud-api)<br>[nightscout-librelink-up (LibreLinkUp follower cloud)](https://github.com/timoschlueter/nightscout-librelink-up) (cloud-api) | glucose<br>glucose<br>glucose<br>glucose<br>glucose | no<br>no<br>no<br>no<br>no | Sensor started in Juggluco, or in Abbott's Libre 3 app with the same LibreView account ID<br>iPhone; proof of concept<br>NFC pairing; replaces Abbott's app and its alarms<br>Prior authorisation from Abbott as a partner<br>Abbott app uploading to LibreView, plus a LibreLinkUp follower login |
| FreeStyle Libre 3 Plus | cgm | [Juggluco](https://www.juggluco.nl/Juggluco/sensors) (bluetooth)<br>[LibreLoop (Loop plugin)](https://github.com/LoopKit/LibreLoop) (bluetooth) | glucose<br>glucose | no<br>no | Same takeover limits as Libre 3<br>NFC pairing; replaces Abbott's app and its alarms |
| Lingo | cgm | [Lingo app CSV export](https://www.hellolingo.com/blog/export-your-glucose-data) (file-export) | glucose | no | the Lingo app |

## Coospo

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| H6 | strap | [Gadgetbridge](https://gadgetbridge.org/gadgets/hr-bands/coospo#device__coospo_h6) (bluetooth) | heart-rate, hrv | yes | no vendor app or account |
| H808S | strap | [Gadgetbridge](https://gadgetbridge.org/gadgets/hr-bands/coospo#device__coospo_h808s) (bluetooth) | heart-rate, hrv | yes | no vendor app or account |
| H9Z | strap | [Gadgetbridge](https://gadgetbridge.org/gadgets/hr-bands/coospo#device__coospo_h9z) (bluetooth) | heart-rate, hrv | yes | no vendor app or account |
| HW807 | strap | [Gadgetbridge](https://gadgetbridge.org/gadgets/hr-bands/coospo#device__coospo_hw807) (bluetooth) | heart-rate, hrv | yes | no vendor app or account |
| HW9 | strap | [Gadgetbridge](https://gadgetbridge.org/gadgets/hr-bands/coospo#device__coospo_hw9) (bluetooth) | heart-rate, hrv | yes | no vendor app or account |

## Google

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Fitbit Air | band | [fitbit-air](https://github.com/AyushSagar16/fitbit-air) (bluetooth)<br>[pebble](https://github.com/medpar/pebble) (bluetooth)<br>[Google Health API](https://developers.google.com/health) (cloud-api) | heart-rate<br>heart-rate, sleep, steps<br>heart-rate, sleep, steps | no<br>no<br>no | pairing<br>pairing; Bluetooth DTLS/CoAP stack reimplemented<br>Google account and OAuth app |
| Fitbit Charge 6 / Inspire 3 / Luxe (trackers) | band | [FitOut](https://github.com/kev-m/FitOut) (file-export)<br>[Google Health API](https://developers.google.com/health) (cloud-api) | heart-rate, spo2, sleep, steps<br>heart-rate, hrv, spo2, skin-temperature, sleep, steps | no<br>no | Google Takeout export<br>Google account and OAuth app; Fitbit Web API off 2026-10-30 |
| Fitbit Sense / Versa (Fitbit OS watches) | watch | [Fitbit Device API accelerometer](https://dev.fitbit.com/build/reference/device-api/accelerometer) (vendor-sdk)<br>[Google Health API](https://developers.google.com/health) (cloud-api)<br>[fitbit-heart-rate-service](https://github.com/mogenson/fitbit-heart-rate-service) (bluetooth) | heart-rate, accelerometer<br>heart-rate, hrv, ecg, spo2, sleep, steps<br>heart-rate | yes<br>yes<br>no | a Fitbit OS app sideloaded via developer bridge<br>Google account and OAuth app<br>a Fitbit OS app and Android bridge |
| Pixel Buds A | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/google#device__google_pixel_buds_a) (bluetooth) | &nbsp; | no | no vendor app or account |
| Pixel Watch | watch | [WearOSSensors](https://github.com/GeoTecINIT/WearOSSensors) (vendor-sdk)<br>[Google Health API](https://developers.google.com/health) (cloud-api)<br>[Wear OS Health Services](https://developer.android.com/health-and-fitness/health-services) (vendor-sdk) | heart-rate, accelerometer, gyroscope<br>heart-rate, hrv, ecg, spo2, skin-temperature, sleep, steps<br>heart-rate, steps, activity | yes<br>yes<br>no | a Wear OS app you install<br>Google account and OAuth app<br>a Wear OS app |

## Interaxon

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Muse 2 | headband | [BrainFlow](https://github.com/brainflow-dev/brainflow) (bluetooth)<br>[muse-lsl](https://github.com/alexandrebarachant/muse-lsl) (bluetooth)<br>[Muse SDK](https://choosemuse.com/pages/developers) (vendor-sdk)<br>[Mind Monitor Python samples](https://github.com/Enigma644/MindMonitorPython) (file-export) | ppg-raw, accelerometer, gyroscope, eeg<br>ppg-raw, accelerometer, gyroscope, eeg<br>ppg-raw, accelerometer, eeg<br>ppg-raw, accelerometer, eeg | yes<br>yes<br>yes<br>yes | Computer or phone with Bluetooth LE; no account<br>Computer or phone with Bluetooth LE; no account<br>Developer registration; licence limits commercial use<br>Paid Mind Monitor phone app |
| Muse 2 / Muse S | headband | [muse-lsl](https://github.com/alexandrebarachant/muse-lsl) (bluetooth)<br>[OpenMuse](https://github.com/DominiqueMakowski/OpenMuse) (bluetooth) | ppg-raw, accelerometer, eeg<br>ppg-raw, accelerometer, eeg | yes<br>yes | nothing<br>nothing |
| Muse 2016 | headband | [BrainFlow](https://github.com/brainflow-dev/brainflow) (bluetooth)<br>[muse-js](https://github.com/urish/muse-js) (bluetooth) | accelerometer, eeg<br>accelerometer, eeg | yes<br>yes | Computer or phone with Bluetooth LE; no account<br>Browser with Web Bluetooth |
| Muse S | headband | [BlueMuse](https://github.com/kowalej/BlueMuse) (bluetooth)<br>[BrainFlow](https://github.com/brainflow-dev/brainflow) (bluetooth)<br>[Muse SDK](https://choosemuse.com/pages/developers) (vendor-sdk) | ppg-raw, accelerometer, gyroscope, eeg<br>ppg-raw, accelerometer, gyroscope, eeg<br>eeg | yes<br>yes<br>yes | Windows; Bluetooth LE<br>Computer or phone with Bluetooth LE; no account<br>Developer registration |
| Muse S Athena | headband | [amused-py](https://github.com/Amused-EEG/amused-py) (bluetooth)<br>[BrainFlow](https://github.com/brainflow-dev/brainflow) (bluetooth)<br>[OpenMuse](https://github.com/DominiqueMakowski/OpenMuse) (bluetooth) | heart-rate, ppg-raw, eeg<br>accelerometer, gyroscope, eeg<br>ppg-raw, accelerometer, eeg | yes<br>yes<br>yes | Computer or phone with Bluetooth LE; no account<br>Computer or phone with Bluetooth LE; no account<br>Computer or phone with Bluetooth LE; no account |

## ResMed

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| AirCurve 10 and 11 | other | [OSCAR](https://gitlab.com/CrimsonNape/OSCAR-SQL) (file-export)<br>[SomnoTrace](https://github.com/ilyakruchinin/SomnoTrace) (bluetooth) | respiration, sleep<br>respiration, sleep | yes<br>no | SD card and a card reader; OSCAR on a computer<br>ESP32 board at the bedside |
| AirMini | other | [AirMiniKit](https://github.com/psychoticbeef/AirMiniKit) (bluetooth)<br>[libairmini](https://github.com/psychoticbeef/libairmini) (bluetooth) | respiration, sleep<br>respiration, sleep | no<br>no | iPhone app built with the Swift package<br>Pairing with the reverse-engineered protocol |
| AirSense 10 | other | [AirBridge](https://github.com/m-kozlowski/airbridge) (open-firmware)<br>[ESP32 CPAP Data Uploader](https://github.com/amanuense/CPAP_data_uploader) (file-export)<br>[ezshare_cpap](https://github.com/iitggithub/ezshare_cpap) (file-export)<br>[OSCAR](https://gitlab.com/CrimsonNape/OSCAR-SQL) (file-export)<br>[resmed_myair_sensors](https://github.com/prestomation/resmed_myair_sensors) (cloud-api) | spo2, respiration, sleep<br>respiration, sleep<br>respiration, sleep<br>respiration, sleep<br>sleep | yes<br>yes<br>yes<br>yes<br>no | ESP32 board wired inside the machine<br>ESP32 Wi-Fi SD card flashed with the firmware<br>ez Share Wi-Fi SD card in the machine; Linux or macOS<br>SD card and a card reader; OSCAR on a computer<br>myAir account; unofficial API |
| AirSense 11 | other | [AirCANnect](https://github.com/m-kozlowski/aircannect) (open-firmware)<br>[OSCAR](https://gitlab.com/CrimsonNape/OSCAR-SQL) (file-export)<br>[hass-resmed-airsense](https://github.com/maroliar/hass-resmed-airsense) (bluetooth)<br>[SomnoTrace](https://github.com/ilyakruchinin/SomnoTrace) (bluetooth)<br>[resmed_myair_sensors](https://github.com/prestomation/resmed_myair_sensors) (cloud-api) | spo2, respiration, sleep<br>respiration, sleep<br>respiration, sleep<br>respiration, sleep<br>sleep | yes<br>yes<br>no<br>no<br>no | ESP32 bridge connected to the machine<br>SD card and a card reader; OSCAR on a computer<br>Home Assistant with Bluetooth near the machine<br>About US$20 ESP32 board at the bedside<br>myAir account; unofficial API |
| S9 series | other | [CPAP-AutoSync](https://github.com/ilyakruchinin/CPAP-AutoSync) (file-export)<br>[OSCAR](https://gitlab.com/CrimsonNape/OSCAR-SQL) (file-export) | respiration, sleep<br>respiration, sleep | yes<br>yes | ESP32 Wi-Fi SD card flashed with the firmware<br>SD card and a card reader; OSCAR on a computer |

## Unbranded

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| BFH-16 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/other#device__other_bfh-16) (bluetooth) | heart-rate | no | no vendor app or account |
| H59 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/other#device__other_h59) (bluetooth) | heart-rate, hrv, spo2, sleep, steps, activity, stress | no | no vendor app or account |
| ID115 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/other#device__other_id115) (bluetooth) | sleep, steps, activity | no | no vendor app or account |
| ID115 Plus | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/other#device__other_id115_plus) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| TLW64 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/other#device__other_tlw64) (bluetooth) | sleep, steps, activity | no | no vendor app or account |

## Emotiv

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| EPOC and EPOC+ (older) | headband | [CyKit](https://github.com/CymatiCorp/CyKit-Python-3.3) (usb)<br>[emokit](https://github.com/openyou/emokit) (usb) | eeg<br>eeg | yes<br>yes | Emotiv USB receiver<br>Emotiv USB receiver |
| EPOC X | headband | [emotiv-lsl](https://github.com/vtr0n/emotiv-lsl) (usb)<br>[Emotiv Cortex API](https://emotiv.gitbook.io/cortex-api) (vendor-sdk) | eeg<br>accelerometer, eeg | yes<br>yes | Emotiv USB dongle; motion data off in the Emotiv app<br>EmotivID, registered Cortex app, paid licence for raw EEG |
| Insight | headband | [Emotiv Cortex API](https://emotiv.gitbook.io/cortex-api) (vendor-sdk) | accelerometer, eeg | yes | EmotivID, registered Cortex app; raw EEG on a paid licence |
| MN8 | earable | [Emotiv Cortex API](https://emotiv.gitbook.io/cortex-api) (vendor-sdk) | eeg | yes | EmotivID, registered Cortex app; raw EEG on a paid licence |

## Yawell

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| AI Health WatchPad | patch | [Gadgetbridge](https://gadgetbridge.org/gadgets/rings/yawell#device__yawell_ai_health_watchpad) (bluetooth) | heart-rate, hrv, spo2, sleep, steps, activity, stress | no | no vendor app or account |
| R05 | ring | [Gadgetbridge](https://gadgetbridge.org/gadgets/rings/yawell#device__yawell_r05) (bluetooth) | heart-rate, hrv, spo2, skin-temperature, sleep, steps, activity, stress | no | no vendor app or account |
| R10 | ring | [Gadgetbridge](https://gadgetbridge.org/gadgets/rings/yawell#device__yawell_r10) (bluetooth) | heart-rate, hrv, spo2, skin-temperature, sleep, steps, activity, stress | no | no vendor app or account |
| R11 | ring | [Gadgetbridge](https://gadgetbridge.org/gadgets/rings/yawell#device__yawell_r11) (bluetooth) | heart-rate, hrv, spo2, sleep, steps, activity, stress | no | no vendor app or account |

## Zeblaze

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Beyond 3 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/zeblaze#device__zeblaze_beyond_3_pro) (bluetooth) | &nbsp; | no | no vendor app or account |
| Stratos 4 Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/zeblaze#device__zeblaze_stratos_4_pro) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | no vendor app or account |
| Zeband | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/hplus#device__hplus_zeblaze_zeband) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Zeband Plus | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/hplus#device__hplus_zeblaze_zeband_plus) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |

## EarFun

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Air Pro 4 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/earfun#device__earfun_air_pro_4) (bluetooth) | &nbsp; | no | no vendor app or account |
| Air S | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/earfun#device__earfun_air_s) (bluetooth) | &nbsp; | no | no vendor app or account |
| Free Pro 3 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/earfun#device__earfun_free_pro_3) (bluetooth) | &nbsp; | no | no vendor app or account |

## Fire-Boltt

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| 069 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_fireboltt_069) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| Ninja Phantom | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_fireboltt_ninja_phantom) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| Talk | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_fireboltt_talk) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |

## FitCloud (white-label)

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| AK102 (brandless) | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fitcloud#device__fitpro_ak102) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| AK75 PRO (brandless) | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fitcloud#device__fitpro_ak75_pro) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| AK86 (brandless) | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fitcloud#device__fitpro_ak86) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |

## Fossil

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Gen 6 Hybrid | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fossil#device__fossil_gen_6_hybrid) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | auth key from the Fossil/Skagen/Citizen app account, extracted after vendor pairing |
| Hybrid HR | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fossil#device__fossil_hybrid_hr) (bluetooth) | heart-rate, sleep, steps, activity | no | auth key from the Fossil/Skagen/Citizen app account, extracted after vendor pairing |
| Q Hybrid | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fossil#device__fossil_q_hybrid) (bluetooth) | sleep, steps, activity | no | no vendor app or account |

## Jabra

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Evolve 65 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/jabra#device__jabra_evolve_65) (bluetooth) | &nbsp; | no | no vendor app or account |
| Evolve2 55 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/jabra#device__jabra_evolve2_55) (bluetooth) | &nbsp; | no | no vendor app or account |
| Evolve2 65 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/jabra#device__jabra_evolve2_65) (bluetooth) | &nbsp; | no | no vendor app or account |

## Lenovo

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Watch 9 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/lenovo#device__lenovo_watch_9) (bluetooth) | &nbsp; | no | no vendor app or account |
| Watch X | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/lenovo#device__lenovo_watch_x) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| Watch X Plus | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/lenovo#device__lenovo_watch_x_plus) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |

## Medtronic

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Guardian 4 (MiniMed 780G) | cgm | [iPump-mini](https://github.com/sgitaize/iPump-mini) (bluetooth)<br>[carelink-bridge](https://github.com/domien-f/carelink-bridge) (cloud-api)<br>[xDrip+ CareLink follower](https://github.com/benceszasz/xDripCareLinkFollower) (cloud-api) | glucose<br>glucose<br>glucose | no<br>no<br>no | Read-only link to the 780G pump, which relays sensor values<br>CareLink account; MiniMed app uploading<br>CareLink account |
| Guardian Sensor 3 (MiniMed 600-series) | cgm | [600SeriesAndroidUploader](https://github.com/pazaan/600SeriesAndroidUploader) (usb)<br>[minimed-connect-to-nightscout](https://github.com/nightscout/minimed-connect-to-nightscout) (cloud-api) | glucose<br>glucose | no<br>no | Contour Next Link 2.4 meter on the phone's USB port<br>CareLink account with data uploading |
| Instinct (made by Abbott) | cgm | [carelink-cumulus-bridge](https://github.com/CarlosJPV/carelink-cumulus-bridge) (cloud-api) | glucose | no | CareLink account; MiniMed Go app uploading |

## Moondrop

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Space Travel | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/moondrop#device__moondrop_space_travel) (bluetooth) | &nbsp; | no | no vendor app or account |
| Space Travel 2 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/moondrop#device__moondrop_space_travel_2) (bluetooth) | &nbsp; | no | no vendor app or account |
| Space Travel 2 Ultra | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/moondrop#device__moondrop_space_travel_2_ultra) (bluetooth) | &nbsp; | no | no vendor app or account |

## Oppo

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Enco Air | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/oppo#device__oppo_enco_air) (bluetooth) | &nbsp; | no | no vendor app or account |
| Enco Air2 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/oppo#device__oppo_enco_air2) (bluetooth) | &nbsp; | no | one first connection with the vendor app |
| Enco Buds2 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/oppo#device__oppo_enco_buds2) (bluetooth) | &nbsp; | no | one first connection with the vendor app |

## Philips Respironics

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| DreamStation | other | [OSCAR](https://gitlab.com/CrimsonNape/OSCAR-SQL) (file-export)<br>[dreamstation](https://github.com/mattjoyce/dreamstation) (file-export) | respiration, sleep<br>respiration, sleep | yes<br>no | SD card and a card reader; OSCAR on a computer<br>SD card copy |
| DreamStation 2 | other | [OSCAR](https://gitlab.com/CrimsonNape/OSCAR-SQL) (file-export)<br>[cpapdash-ds2-ble](https://github.com/hms-homelab/cpapdash-ds2-ble) (bluetooth) | respiration, sleep<br>respiration, sleep | yes<br>no | SD card and a card reader; OSCAR on a computer<br>Your own Bluetooth code; library holds only the protocol |
| System One (50 and 60 Series) | other | [OSCAR](https://gitlab.com/CrimsonNape/OSCAR-SQL) (file-export) | respiration, sleep | yes | SD card and a card reader; OSCAR on a computer |

## Shokz

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| OpenFit Pro | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/shokz#device__shokz_openfit_pro) (bluetooth) | &nbsp; | no | no vendor app or account |
| OpenRun Pro 2 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/shokz#device__shokz_openrun_pro_2) (bluetooth) | &nbsp; | no | no vendor app or account |
| OpenSwim Pro | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/shokz#device__shokz_openswim_pro) (bluetooth) | &nbsp; | no | no vendor app or account |

## WHOOP

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| WHOOP 4.0 | strap | [edge](https://github.com/OpenStrap/edge) (bluetooth)<br>[noop](https://github.com/muftiarfan/noop) (bluetooth)<br>[openwhoop](https://github.com/scandolo/openwhoop) (bluetooth)<br>[WHOOP Developer Platform API](https://developer.whoop.com/api) (cloud-api) | heart-rate, hrv, accelerometer<br>heart-rate, hrv, accelerometer, skin-temperature, respiration<br>heart-rate, hrv, ppg-raw, accelerometer<br>heart-rate, hrv, spo2, skin-temperature, sleep, activity | yes<br>yes<br>yes<br>no | no WHOOP account<br>no WHOOP account; pairing with the strap<br>no WHOOP account<br>WHOOP membership and a registered developer app (OAuth) |
| WHOOP 5.0 | strap | [edge](https://github.com/OpenStrap/edge) (bluetooth)<br>[noop](https://github.com/muftiarfan/noop) (bluetooth)<br>[whoop-mg-client](https://github.com/ribhupanwar/whoop-mg-client) (bluetooth)<br>[WHOOP Developer Platform API](https://developer.whoop.com/api) (cloud-api) | heart-rate, hrv, accelerometer<br>heart-rate, hrv, accelerometer<br>heart-rate, hrv<br>heart-rate, hrv, sleep, activity | yes<br>yes<br>no<br>no | no WHOOP account on firmware before 50.43; later firmware withholds data until given a WHOOP-signed token<br>no WHOOP account on firmware before 50.43; later firmware withholds data until given a WHOOP-signed token<br>no WHOOP account on firmware before 50.43; later firmware withholds data until given a WHOOP-signed token<br>WHOOP membership and a developer app |
| WHOOP MG | strap | [edge](https://github.com/OpenStrap/edge) (bluetooth)<br>[whoop-mg-client](https://github.com/ribhupanwar/whoop-mg-client) (bluetooth)<br>[WHOOP Developer Platform API](https://developer.whoop.com/api) (cloud-api) | heart-rate, hrv, accelerometer<br>heart-rate, hrv, ecg<br>heart-rate, hrv, sleep, activity | yes<br>no<br>no | no WHOOP account on firmware before 50.43; later firmware withholds data until given a WHOOP-signed token<br>no WHOOP account on firmware before 50.43; later firmware withholds data until given a WHOOP-signed token<br>WHOOP membership and a developer app |

## 1MORE

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| SonoFlow | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/1more#device__1more_sonoflow) (bluetooth) | &nbsp; | no | no vendor app or account |
| SonoFlow SE | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/1more#device__1more_sonoflow_se) (bluetooth) | &nbsp; | no | no vendor app or account |

## AliveCor

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| KardiaMobile (1-lead) | other | [kardiadecode](https://github.com/joshuamcateer/kardiadecode) (file-export)<br>[kardiamobile-1l-ecg-convert-pdf-to-edf-python](https://github.com/joelparkerhenderson/kardiamobile-1l-ecg-convert-pdf-to-edf-python) (file-export) | ecg<br>ecg | yes<br>yes | a microphone recording of the device's ultrasonic signal<br>Kardia app PDF export |
| KardiaMobile 6L | other | [kardia-rs](https://github.com/ShaneBreazeale/kardia-rs) (bluetooth) | ecg | no | nothing confirmed |

## Anko

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| GPS Smart Watch (K: 43725717 \| T: 72495698) | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_anko_43725717) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | no vendor app or account |
| Smartband LED Watch (K: 43721177 \| T: 72466568) | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/keephealth#device__keephealth_anko_43721177) (bluetooth) | heart-rate, spo2, skin-temperature, sleep, steps, activity | no | no vendor app or account |

## Beurer

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| BM59 | cuff | [Gadgetbridge](https://gadgetbridge.org/gadgets/blood-monitors/beurer#device__beurer_bm59) (bluetooth) | blood-pressure | no | no vendor app or account |
| BM69 | cuff | [Gadgetbridge](https://gadgetbridge.org/gadgets/blood-monitors/beurer#device__beurer_bm69) (bluetooth) | blood-pressure | no | no vendor app or account |

## Blackview

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| R3Max | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/gloryfit#device__blackview_r3max) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |
| R60 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_blackview_r60) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | no vendor app or account |

## BMC

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| E5 and E6 | other | [bmc-e6-ha](https://github.com/HerbertGao/bmc-e6-ha) (bluetooth) | respiration, sleep | no | Home Assistant with Bluetooth near the machine |
| G3 (Luna G3) | other | [BmcCpapData](https://github.com/riaancillie/BmcCpapData) (file-export)<br>[OSCAR](https://gitlab.com/CrimsonNape/OSCAR-SQL) (file-export) | respiration, sleep<br>respiration, sleep | no<br>no | SD card copy<br>SD card and a card reader; OSCAR on a computer |

## Bose

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| NC 700 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/bose#device__bose_nc700) (bluetooth) | &nbsp; | no | no vendor app or account |
| QC35 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/bose#device__bose_qc35) (bluetooth) | &nbsp; | no | no vendor app or account |

## ColaCao

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| 2021 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fitpro#device__colacao_2021) (bluetooth) | sleep, steps, activity | no | no vendor app or account |
| 2023 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fitpro#device__colacao_2023) (bluetooth) | sleep, steps, activity | no | no vendor app or account |

## COROS

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Pace / Apex / Vertix (watches) | watch | [crs-partner-ble-sdk](https://central.sonatype.com/artifact/com.coros.partner/crs-partner-ble-sdk) (vendor-sdk)<br>[COROS MCP](https://github.com/coroslab/coros-mcp) (cloud-api)<br>[coros-api](https://github.com/xballoy/coros-api) (cloud-api) | heart-rate<br>&nbsp;<br>heart-rate, activity, gps | no<br>no<br>no | COROS partner agreement; docs not public<br>a COROS account<br>COROS Training Hub account; non-public API |
| Pace 3 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/coros#device__coros_pace_3) (bluetooth) | &nbsp; | no | auth key extracted from the vendor app after pairing there |

## Empatica

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| E4 | band | [e4-python-server](https://github.com/ismaelwarnants/e4-python-server) (bluetooth)<br>[Empatica-E4-LSL](https://github.com/HectorCarral/Empatica-E4-LSL) (bluetooth) | ppg-raw, accelerometer, skin-temperature, eda<br>ppg-raw, accelerometer, eda | yes<br>yes | nothing; bypasses Empatica's server<br>Empatica streaming server (retired) |
| EmbracePlus | band | [LOTUS](https://github.com/jack-fogarty/LOTUS) (file-export)<br>[empatica.github.io](https://github.com/empatica/empatica.github.io) (cloud-api) | ppg-raw, accelerometer, skin-temperature, eda<br>ppg-raw, accelerometer, skin-temperature, eda | yes<br>yes | raw data files from Empatica<br>an Empatica research contract |

## Espruino

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Bangle.js 1 | watch | [Espruino firmware](https://www.espruino.com/Bangle.js) (open-firmware)<br>[Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/banglejs#device__bangle_js_1) (bluetooth) | heart-rate, accelerometer, steps, gps<br>heart-rate, hrv, sleep, steps, activity | yes<br>no | none; JavaScript apps run on the watch<br>no vendor app or account |
| Bangle.js 2 | watch | [Espruino firmware](https://www.espruino.com/Bangle.js2) (open-firmware)<br>[HRM Accelerometer event recorder](https://github.com/espruino/BangleApps/tree/master/apps/hrmaccevents) (open-firmware)<br>[Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/banglejs#device__bangle_js_2) (bluetooth) | heart-rate, accelerometer, steps, gps<br>heart-rate, ppg-raw, accelerometer<br>heart-rate, hrv, sleep, steps, activity | yes<br>yes<br>no | none; JavaScript apps run on the watch<br>nothing; a Bangle.js app<br>no vendor app or account |

## Fisher & Paykel

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Icon | other | [OSCAR](https://gitlab.com/CrimsonNape/OSCAR-SQL) (file-export) | respiration, sleep | yes | SD card and a card reader; OSCAR on a computer |
| SleepStyle | other | [OSCAR](https://gitlab.com/CrimsonNape/OSCAR-SQL) (file-export)<br>[SleepStyle SleepHQ uploader](https://github.com/Jessili8/SleepHQ_AutoUploader_ForSleepStyle) (file-export) | respiration, sleep<br>respiration, sleep | yes<br>no | SD card and a card reader; OSCAR on a computer<br>Windows; SleepHQ account |

## Generic

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Common Bluetooth body-composition scales (Renpho, Eufy, Etekcity, Beurer, Medisana) | scale | [ble-scale-sync](https://github.com/KristianP26/ble-scale-sync) (bluetooth)<br>[Bluetooth Weight Scale Service 1.0](https://www.bluetooth.com/specifications/specs/weight-scale-service-1-0) (bluetooth)<br>[Home Assistant EufyLife](https://www.home-assistant.io/integrations/eufylife_ble) (bluetooth)<br>[openScale](https://github.com/oliexdev/openScale) (bluetooth) | weight<br>weight<br>weight<br>weight | no<br>no<br>no<br>no | nothing<br>nothing; only scales that implement the standard service<br>nothing<br>nothing |
| Standard Bluetooth heart-rate straps | strap | [BLEHeartRateLogger](https://github.com/fg1/BLEHeartRateLogger) (bluetooth)<br>[Bluetooth Heart Rate Service 1.0](https://www.bluetooth.com/specifications/specs/heart-rate-service-1-0) (bluetooth)<br>[demos](https://github.com/WebBluetoothCG/demos) (bluetooth) | heart-rate, hrv<br>heart-rate, hrv<br>heart-rate | no<br>no<br>no | nothing<br>nothing<br>a Web Bluetooth browser |

## Haylou

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| S35 ANC | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/haylou#device__haylou_s35_anc) (bluetooth) | &nbsp; | no | no vendor app or account |
| Watch 2 Pro (LS02 Pro) | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/haylou#device__haylou_watch_2_pro) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |

## Makibes

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| F68 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/hplus#device__hplus_makibes_f68) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| HR3 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/other#device__makibes_hr3) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |

## MicroTech Medical

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| AiDEX X | cgm | [aidex-x-linx-ble-reader](https://github.com/Arrow36/aidex-x-linx-ble-reader) (bluetooth)<br>[Juggluco](https://www.juggluco.nl/Juggluco/sensors) (bluetooth)<br>[aidex-x-cgm](https://github.com/brkss/aidex-x-cgm) (cloud-api) | glucose<br>glucose<br>glucose | no<br>no<br>no | Windows PC with Bluetooth<br>Juggluco 10.7.0 or later; scan the data matrix; unpair from other phones<br>Vendor app account |
| LinX | cgm | [Juggluco](https://www.juggluco.nl/Juggluco/sensors) (bluetooth)<br>[LinxCGMKit for Trio](https://github.com/Hristos0527/LinxCGMKit-Trio) (bluetooth)<br>[aidex-x-cgm](https://github.com/brkss/aidex-x-cgm) (cloud-api) | glucose<br>glucose<br>glucose | no<br>no<br>no | Juggluco 10.7.2 or later; scan the data matrix<br>Trio build with the plugin<br>Vendor app account |

## OpenBCI

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Cyton | other | [BrainFlow](https://github.com/brainflow-dev/brainflow) (usb)<br>[OpenBCI GUI](https://github.com/OpenBCI/OpenBCI_GUI) (usb) | ecg, accelerometer, eeg, emg<br>ecg, accelerometer, eeg, emg | yes<br>yes | OpenBCI USB dongle<br>OpenBCI USB dongle |
| Ganglion | other | [BrainFlow](https://github.com/brainflow-dev/brainflow) (bluetooth)<br>[OpenBCI GUI](https://github.com/OpenBCI/OpenBCI_GUI) (bluetooth) | ecg, eeg, emg<br>ecg, eeg, emg | yes<br>yes | Native Bluetooth or the OpenBCI dongle<br>Bluetooth or dongle |

## Oura

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Oura Ring 4 | ring | [open_oura](https://github.com/Th0rgal/open_oura) (bluetooth)<br>[mellow](https://github.com/ManiForoughi2/mellow) (bluetooth)<br>[Oura API v2](https://cloud.ouraring.com/v2/docs) (cloud-api) | heart-rate, hrv, ppg-raw, accelerometer, spo2, skin-temperature<br>heart-rate, hrv, sleep<br>heart-rate, hrv, spo2, skin-temperature, sleep, activity, stress | yes<br>no<br>no | ring auth key from a paired Oura app install<br>ring auth key<br>active Oura Membership and an OAuth app |
| Oura Ring Gen 3 | ring | [open_oura](https://github.com/Th0rgal/open_oura) (bluetooth)<br>[Cracked-Oura](https://github.com/EIrno/Cracked-Oura) (bluetooth)<br>[Oura API v2](https://cloud.ouraring.com/v2/docs) (cloud-api) | heart-rate, hrv, ppg-raw, accelerometer, spo2, skin-temperature<br>heart-rate, hrv, skin-temperature, sleep<br>heart-rate, hrv, spo2, skin-temperature, sleep, activity, stress | yes<br>no<br>no | the ring's auth key, taken from a paired Oura app install<br>ring auth key<br>active Oura Membership and an OAuth app; personal tokens retired Dec 2025 |

## Senseonics

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Eversense 365 | cgm | [EversenseKit (Loop)](https://github.com/bastiaanv/EversenseKit) (bluetooth) | glucose | no | Eversense account |
| Eversense E3 | cgm | [ESEL](https://github.com/BernhardRo/Esel) (bluetooth)<br>[EversenseKit (Loop)](https://github.com/bastiaanv/EversenseKit) (bluetooth) | glucose<br>glucose | no<br>no | Eversense app: stock (reads its notifications) or patched (offline, with backfill)<br>Smart transmitter paired to Loop |

## Sibionics

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| GS1 | cgm | [Juggluco](https://www.juggluco.nl/Juggluco/sensors) (bluetooth)<br>[sibionics_cgm_ha (Home Assistant)](https://github.com/chalimov/sibionics_cgm_ha) (bluetooth)<br>[nightscout-sisensingcgm-uploader](https://github.com/ImLovinIt/nightscout-sisensingcgm-uploader) (cloud-api) | glucose<br>glucose<br>glucose | yes<br>yes<br>no | Sensor connected through Juggluco<br>Home Assistant with Bluetooth; no app or cloud<br>Sibionics app account uploading |
| GS3 | cgm | [Juggluco](https://www.juggluco.nl/Juggluco/sensors) (bluetooth)<br>[SibionicsKit (Trio/Loop)](https://github.com/ETolboom/SibionicsKit) (bluetooth)<br>[sisensing-nightscout-uploader](https://github.com/Lewis5920/sisensing-nightscout-uploader) (cloud-api) | glucose<br>glucose<br>glucose | no<br>no<br>no | The sensor's Sibionics account ID, which needs the Sibionics login<br>Trio or Loop build with the plugin<br>Sibionics family-share follower account |

## Suunto

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Ambit / Traverse / Kailash | watch | [openambit](https://github.com/openambitproject/openambit) (usb)<br>[sommet](https://github.com/skinnie/sommet) (usb) | heart-rate, activity, gps<br>heart-rate, activity, gps | no<br>no | USB cable<br>USB or Bluetooth; no account |
| Race / Vertical / 9 (current watches) | watch | [Bluetooth Heart Rate Service 1.0](https://www.bluetooth.com/specifications/specs/heart-rate-service-1-0) (bluetooth)<br>[Suunto API Zone](https://apizone.suunto.com) (cloud-api)<br>[suunto-api-wrapper](https://github.com/Marius-Ar/suunto-api-wrapper) (cloud-api) | heart-rate<br>heart-rate, sleep, activity, gps<br>heart-rate, sleep, activity | no<br>no<br>no | HR broadcast mode on the watch<br>Suunto partner approval<br>Suunto app account; unofficial backend |

## Teclast

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| H10 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/other#device__other_teclast_h10) (bluetooth) | heart-rate | no | no vendor app or account |
| H30 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/other#device__other_teclast_h30) (bluetooth) | heart-rate | no | no vendor app or account |

## Wearfit (white-label)

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Hk8 Ultra | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/wearfit#device__wearfit_hk8_ultra) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |
| X9 Ultra | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/wearfit#device__wearfit_x9_ultra) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |

## Yuwell

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Anytime CT5 | cgm | [hacs-yuwell-sensor (Home Assistant)](https://github.com/ytwytw/hacs-yuwell-sensor) (bluetooth) | glucose | no | Home Assistant with a Bluetooth adapter or proxy |
| YH-580 and DJMed models | other | [djmed](https://github.com/Centurix/djmed) (file-export)<br>[OSCAR](https://gitlab.com/CrimsonNape/OSCAR-SQL) (file-export) | respiration, sleep<br>respiration, sleep | no<br>no | SD card copy<br>SD card and a card reader; OSCAR on a computer |

## Advan

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Watch SE1 AI | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_advan_watch_se1_ai) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | no vendor app or account |

## Aeonmed

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| AS100 | other | [SleepLens](https://github.com/goodtreefaith/sleeplens) (file-export) | respiration, sleep | no | macOS; SD card copy |

## Alt

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Vibe | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_alt_vibe) (bluetooth) | heart-rate, spo2, sleep, steps, activity, blood-pressure | no | no vendor app or account |

## Apex Medical

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| XT Auto | other | [OSCAR](https://gitlab.com/CrimsonNape/OSCAR-SQL) (file-export) | respiration, sleep | no | SD card and a card reader; OSCAR on a computer |

## Apple

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Apple Watch | watch | [Apple SensorKit](https://developer.apple.com/documentation/sensorkit) (vendor-sdk)<br>[Core Motion CMSensorRecorder](https://developer.apple.com/documentation/coremotion/cmsensorrecorder) (vendor-sdk)<br>[Apple HealthKit](https://developer.apple.com/documentation/healthkit/hkelectrocardiogram) (phone-health-store)<br>[healthkit-to-sqlite](https://github.com/dogsheep/healthkit-to-sqlite) (file-export)<br>[Apple HealthKit](https://developer.apple.com/documentation/healthkit) (phone-health-store) | ppg-raw, ecg, accelerometer, skin-temperature<br>accelerometer<br>ecg<br>heart-rate, hrv, sleep, steps, activity, gps<br>heart-rate, hrv, sleep, steps | yes<br>yes<br>yes<br>no<br>no | an Apple-approved research study<br>a watchOS app<br>an iPhone app with HealthKit permission<br>Health app export zip<br>an iPhone app with HealthKit permission; the vendor app must write to Apple Health |

## AsteroidOS

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| AsteroidOS watches (various former Wear OS models) | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/asteroid-os#device__asteroid_os) (bluetooth)<br>[AsteroidOS](https://github.com/AsteroidOS/asteroid) (open-firmware) | &nbsp;<br>&nbsp; | no<br>no | no vendor app or account<br>flash AsteroidOS onto a supported former Wear OS watch |

## Baseus

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Bowie MC1 | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/baseus#device__baseus_bowie_mc1) (bluetooth) | &nbsp; | no | no vendor app or account |

## Bettdow

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| FB051 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_bettdow_fb051) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |

## Bohemic

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Smart Bracelet | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/other#device__other_bohemic_smart_bracelet) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |

## Bowers & Wilkins

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| P Series | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/bowers_wilkins#device__bowers_wilkins_p_series) (bluetooth) | &nbsp; | no | no vendor app or account |

## BrainAccess

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| HALO and MINI | headband | [BA_EEG_Driver](https://github.com/jansaklak/BA_EEG_Driver) (bluetooth) | eeg | yes | macOS |

## BrainBit

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| BrainBit and BrainBit Black | headband | [BrainFlow](https://github.com/brainflow-dev/brainflow) (bluetooth)<br>[BrainBit neurosdk2](https://github.com/BrainbitLLC/neurosdk2-cpp) (vendor-sdk) | eeg<br>eeg | yes<br>yes | Computer or phone with Bluetooth LE; no account<br>Vendor SDK libraries |

## Braun

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| iCheck 7 BPW4500 | cuff | [Gadgetbridge](https://gadgetbridge.org/gadgets/blood-monitors/braun#device__braun_bpw4500) (bluetooth) | blood-pressure | no | no vendor app or account |

## Cardo

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| LS2-4X | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/cardo#device__cardo_ls2_4x) (bluetooth) | &nbsp; | no | no vendor app or account |

## Citizen

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| CZ Gen2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fossil#device__citizen_cz_gen2) (bluetooth) | heart-rate, sleep, steps, activity | no | auth key from the Fossil/Skagen/Citizen app account, extracted after vendor pairing |

## Concept2

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| PM5 monitor | other | [ErgometerJS](https://github.com/tijmenvangulik/ErgometerJS) (bluetooth)<br>[Concept2 Logbook API](https://log.concept2.com/developers/documentation) (cloud-api) | heart-rate, activity<br>heart-rate, activity | no<br>no | nothing<br>Concept2 Logbook account and API key |

## Contec

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| CMS50D+ / CMS50E / CMS50FW | clip | [cms50ew](https://github.com/tobac/cms50ew) (usb)<br>[CMS50Dplus](https://github.com/atbrask/CMS50Dplus) (usb) | heart-rate, ppg-raw, spo2<br>heart-rate, spo2 | yes<br>no | USB/serial cable or Bluetooth model<br>USB cable |

## DeVilbiss

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| IntelliPAP | other | [OSCAR](https://gitlab.com/CrimsonNape/OSCAR-SQL) (file-export) | respiration, sleep | no | SD card and a card reader; OSCAR on a computer |

## Dotn

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| P66D | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/gloryfit#device__dotn_p66d) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |

## Dreem

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Dreem 2 | headband | [DreemEEG](https://github.com/jabituyaben/DreemEEG) (bluetooth)<br>[OSCAR](https://gitlab.com/CrimsonNape/OSCAR-SQL) (file-export) | eeg<br>sleep | no<br>no | Computer or phone with Bluetooth LE; no account<br>Dreem export files |

## Earable

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| FRENZ Brainband | headband | [openfrenz](https://github.com/ljchang/openfrenz) (bluetooth)<br>[frenztoolkit](https://pypi.org/project/frenztoolkit) (vendor-sdk) | eeg<br>sleep, eeg | yes<br>yes | Computer or phone with Bluetooth LE; no account<br>Python toolkit from PyPI; licence not stated |

## Eight Sleep

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Pod 3 / 4 / 5 | other | [opensleep](https://github.com/LiamSnow/opensleep) (open-firmware)<br>[free-sleep](https://github.com/throwaway31265/free-sleep) (open-firmware)<br>[eight_sleep](https://github.com/lukas-clarke/eight_sleep) (cloud-api) | heart-rate, respiration<br>heart-rate, hrv, respiration, sleep<br>heart-rate, hrv, respiration, sleep | yes<br>no<br>no | hardware jailbreak; Pod 3<br>hardware jailbreak of the pod<br>Eight Sleep account; unofficial API |

## Emfit

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| QS | other | [ha-emfitqs](https://github.com/jxlarrea/ha-emfitqs) (cloud-api) | heart-rate, hrv, respiration, sleep | no | device on the local network |

## Even Realities

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| G1 Smart Glasses | glasses | [Gadgetbridge](https://gadgetbridge.org/gadgets/glasses/even-realities#device__even_realities_g1) (bluetooth) | &nbsp; | no | no vendor app or account |

## Femometer

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Vinca 2 | thermometer | [Gadgetbridge](https://gadgetbridge.org/gadgets/thermometers/femometer#device__femometer_vinca_2) (bluetooth) | skin-temperature | no | no vendor app or account |

## g.tec

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Unicorn Hybrid Black | headband | [BrainFlow](https://github.com/brainflow-dev/brainflow) (bluetooth)<br>[Unicorn Suite](https://github.com/gtec-neurotechnology/unicorn-suite-hybrid-black) (vendor-sdk) | accelerometer, gyroscope, eeg<br>eeg | yes<br>yes | g.tec dongle and the Unicorn library<br>g.tec software |

## Garett

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Eva | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_garett_eva) (bluetooth) | heart-rate, spo2, sleep, steps, activity, blood-pressure | no | no vendor app or account |

## GE

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Fit Plus | scale | [Gadgetbridge](https://gadgetbridge.org/gadgets/scales/chipsea#device__ge_fit_plus) (bluetooth) | weight | no | no vendor app or account |

## GloryFitPro (white-label)

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| DM58 (brandless) | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/gloryfitpro#device__gloryfitpro_dm58) (bluetooth) | sleep, steps, activity | no | no vendor app or account |

## GRV

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| FC1 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/gloryfit#device__grv_fc1) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |

## Hama

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Fit6900 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/hama#device__hama_fit6900) (bluetooth) | &nbsp; | no | no vendor app or account |

## HiFuture

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Zone 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/gloryfit#device__hifuture_zone_2) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |

## Hypnodyne

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| ZMax | headband | [Dreamento](https://github.com/dreamento/dreamento) (vendor-sdk) | eeg | yes | Hypnodyne HDRecorder/HDServer software |

## i-SENS

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| CareSens Air | cgm | [CareSensKit (Loop, work in progress)](https://github.com/bastiaanv/CareSensKit) (bluetooth)<br>[Juggluco](https://www.juggluco.nl/Juggluco/sensors) (bluetooth) | glucose<br>glucose | no<br>no | Loop build with the plugin<br>Juggluco build with i-SENS's calibration library; the sensor can switch device only once |

## IDUN

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Guardian | earable | [idun-rs](https://github.com/eugenehp/idun-rs) (bluetooth)<br>[IDUN Guardian client examples](https://github.com/iduntech/idun-guardian-client-examples) (vendor-sdk) | eeg<br>eeg | yes<br>yes | Computer or phone with Bluetooth LE; no account<br>IDUN Python SDK (proprietary); recordings download from IDUN |

## IMIKI

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Frame 2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/gloryfit#device__imiki_frame_2) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |

## Innovo

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| iP900BP-B | clip | [Gadgetbridge](https://gadgetbridge.org/gadgets/pulse-oximeters/innovo#device__innovo_ip900bp_b) (bluetooth) | heart-rate, spo2, respiration | no | no vendor app or account |

## iTECH

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Active 3 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_itech_active_3) (bluetooth) | heart-rate, sleep, steps, activity, stress | no | no vendor app or account |

## JYou

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Y5 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/other#device__jyou_y5) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |

## Keep Health (white-label)

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| LIGE (C60) | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/keephealth#device__keephealth_c60) (bluetooth) | heart-rate, spo2, skin-temperature, sleep, steps, activity | no | no vendor app or account |

## Kieslect

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Calling Smartwatch Kr Pro | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/gloryfit#device__kieslect_calling_smartwatch_kr_pro) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |

## Ksix

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Venture | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_ksix_venture) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |

## Laxasfit (white-label)

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Q11 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/laxasfit#device__laxasfit_q11) (bluetooth) | heart-rate, spo2, sleep, steps, activity, blood-pressure | no | pairing requirements not documented |

## LeFu

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Health Scale | scale | [Gadgetbridge](https://gadgetbridge.org/gadgets/scales/lefu#device__lefu_health_scale) (bluetooth) | weight | no | no vendor app or account |

## LifeScan

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| OneTouch Select Plus Flex | other | [Gadgetbridge](https://gadgetbridge.org/gadgets/blood-monitors/lifescan#device__lifescan_onetouch) (bluetooth) | glucose | no | no vendor app or account |

## Liu Jo

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Energy | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_liu_jo_energy) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | no vendor app or account |

## Löwenstein

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Prisma Smart and Soft | other | [OSCAR](https://gitlab.com/CrimsonNape/OSCAR-SQL) (file-export)<br>[oscar-js](https://github.com/ZacSadan/oscar-js) (file-export) | respiration, sleep<br>respiration, sleep | yes<br>yes | SD card and a card reader; OSCAR on a computer<br>SD card and a browser |

## Medtrum

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| TouchCare Nano CGM | cgm | [medtrum-easyview (Home Assistant)](https://github.com/sapk/medtrum-easyview) (cloud-api)<br>[nightscout-easyview](https://github.com/nl-ruud/nightscout-easyview) (cloud-api) | glucose<br>glucose | no<br>no | Medtrum EasyView account<br>Medtrum EasyView account |

## Menarini

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| GlucoMen Day CGM | cgm | [gmns-bridge](https://github.com/yaronkhazai/gmns-bridge) (cloud-api) | glucose | no | GlucoLog Web account |

## Mendi

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Mendi headband | headband | [mendi-ble-python](https://github.com/BioMycoBit/mendi-ble-python) (bluetooth) | &nbsp; | yes | Computer or phone with Bluetooth LE; no account |

## Mentalab

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Explore | other | [explorepy](https://github.com/Mentalab-hub/explorepy) (bluetooth) | ecg, accelerometer, eeg, emg | yes | Bluetooth; Python |

## Misirun

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| C17 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_misirun_c17) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |

## Movesense

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Movesense MD / Flash | patch | [movesense-mobile-lib](https://bitbucket.org/movesense/movesense-mobile-lib) (bluetooth)<br>[movesense-device-lib](https://bitbucket.org/movesense/movesense-device-lib) (open-firmware) | heart-rate, hrv, ecg, accelerometer, gyroscope<br>ecg, accelerometer, gyroscope | yes<br>yes | nothing; open SDK<br>Movesense build toolchain |

## MyKronoz

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| ZeTime | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/mykronoz#device__mykronoz_zetime) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |

## Neurosity

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Crown | headband | [BrainFlow](https://github.com/brainflow-dev/brainflow) (vendor-sdk)<br>[Neurosity JavaScript SDK](https://github.com/neurosity/neurosity-sdk-js) (vendor-sdk)<br>[Neurosity pylsl starter](https://github.com/neurosity/neurosity-pylsl-starter) (vendor-sdk) | eeg<br>eeg<br>eeg | yes<br>yes<br>yes | Crown on the same network with streaming enabled<br>Neurosity account sign-in<br>Crown LSL output enabled |

## NeuroSky

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| MindWave Mobile | headband | [neurosky-android-sdk](https://github.com/pwittchen/neurosky-android-sdk) (bluetooth)<br>[python-mindwave-mobile](https://github.com/robintibor/python-mindwave-mobile) (bluetooth) | eeg<br>eeg | yes<br>yes | Android phone<br>Bluetooth serial pairing |

## NO.1

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| F1 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/other#device__other_no_f1) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |

## NX Wear

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| B8 | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/nxwear#device__nxwear_b8) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | no vendor app or account |

## Ollee

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Watch One | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/ollee#device__ollee_watch_one) (bluetooth) | steps, activity | no | no vendor app or account |

## Omron

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Bluetooth upper-arm and wrist cuffs | cuff | [hass-omron](https://github.com/eigger/hass-omron) (bluetooth)<br>[omblepy](https://github.com/userx14/omblepy) (bluetooth)<br>[omramin](https://github.com/bugficks/omramin) (cloud-api) | heart-rate, blood-pressure<br>heart-rate, blood-pressure<br>blood-pressure, weight | no<br>no<br>no | pairing<br>pairing; per-model support list<br>OMRON connect account |

## OpenSmartRing

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| OpenSmartRing | ring | none known | | | |

## Ottai

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Ottai CGM | cgm | [ottai-nightscout-uploader](https://github.com/pmakhotkin/ottai-nightscout-uploader) (cloud-api) | glucose | no | Ottai follower account |

## Oukitel

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| BT103 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/gloryfit#device__oukitel_bt103) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |

## Penn State

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| OmniRing | ring | [OmniRing](https://github.com/hzhou3/omniring) (open-firmware) | ppg-raw, accelerometer, gyroscope | yes | building the ring from the published design |

## Pine64

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| PineTime | watch | [InfiniTime](https://github.com/InfiniTimeOrg/InfiniTime) (open-firmware)<br>[Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/pine64#device__pine64_pinetime) (bluetooth)<br>[wasp-os](https://github.com/wasp-os/wasp-os) (open-firmware) | heart-rate, accelerometer, steps<br>heart-rate, sleep, steps, activity<br>heart-rate, steps | yes<br>no<br>no | none; ships with InfiniTime<br>no vendor app or account<br>flash the MicroPython firmware |

## Qecnato

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| S10 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/gloryfit#device__qecnato_s10) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |

## QN-Scale (Chipsea)

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| QN-Scale | scale | [Gadgetbridge](https://gadgetbridge.org/gadgets/scales/chipsea#device__chipsea_qn_scale) (bluetooth) | weight | no | no vendor app or account |

## Rainbuvvy

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| T97 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_rainbuvvy_t97) (bluetooth) | heart-rate, spo2, sleep, steps, activity, stress | no | no vendor app or account |

## React Health

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| CPAP and BiPAP (cloud-connected) | other | [React Health for Home Assistant](https://github.com/gigabytegrove/react-health-ha) (cloud-api) | sleep | no | React Health cloud account |

## Resvent

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| iBreeze | other | [OSCAR](https://gitlab.com/CrimsonNape/OSCAR-SQL) (file-export)<br>[Resvent iBreeze Data Puller](https://github.com/Ryush806/Resvent_iBreeze_Data_Puller) (file-export) | respiration, sleep<br>respiration, sleep | yes<br>no | SD card and a card reader; OSCAR on a computer<br>SD card copy |

## RingConn

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Gen 2 / Gen 3 / Air | ring | [OpenCircuit](https://github.com/perezjuanj/OpenCircuit) (bluetooth)<br>[RingConn-Gen-2-Android](https://github.com/Arkabas/RingConn-Gen-2-Android) (bluetooth)<br>[ringlink](https://github.com/zazaulola/ringlink) (bluetooth) | heart-rate, hrv, spo2, skin-temperature, sleep, steps<br>heart-rate, spo2, sleep<br>heart-rate, hrv, spo2, sleep, steps | no<br>no<br>no | nothing from RingConn; the ring's SM3 authentication is reimplemented<br>Gen 2 only<br>Gen 3 only |

## Roche

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Accu-Chek SmartGuide | cgm | [AccuChekKit (Loop)](https://github.com/bastiaanv/AccuChekKit) (bluetooth)<br>[Juggluco](https://www.juggluco.nl/Juggluco/sensors) (bluetooth) | glucose<br>glucose | no<br>no | Loop build with the plugin<br>PIN printed on the cap |

## Sanitas

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| SBM67 | cuff | [Gadgetbridge](https://gadgetbridge.org/gadgets/blood-monitors/sanitas#device__sanitas_sbm67) (bluetooth) | blood-pressure | no | no vendor app or account |

## Sefam

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| S.Box and Nea | other | [OSCAR](https://gitlab.com/CrimsonNape/OSCAR-SQL) (file-export) | respiration, sleep | yes | SD card and a card reader; OSCAR on a computer |

## Sennheiser

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Momentum In-Ear Wireless (M2 IEBT) | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/sennheiser#device__sennheiser_momentum_in_ear_wireless) (bluetooth) | &nbsp; | no | no vendor app or account |

## Sensera Technologies

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| SensWear | band | [SensWear Python SDK](https://github.com/Sens-Wear/python-sdk) (bluetooth)<br>[SensWear firmware](https://github.com/Sens-Wear/firmware) (open-firmware) | ppg-raw, accelerometer, gyroscope, skin-temperature<br>ppg-raw, accelerometer, gyroscope, skin-temperature | yes<br>yes | nothing; PPG and temperature need add-on boards<br>the board's build toolchain |

## Sinocare

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| iCan i3 | cgm | [ican-to-apple-health (iOS Shortcut)](https://github.com/Nice0w0/ican-to-apple-health) (file-export) | glucose | no | The iCan app's spreadsheet export |

## Skagen

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Jorn Gen 6 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/fossil#device__skagen_jorn_gen_6) (bluetooth) | heart-rate, sleep, steps, activity | no | auth key from the Fossil/Skagen/Citizen app account, extracted after vendor pairing |

## Sleep Number

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| SleepIQ beds | other | [Home Assistant SleepIQ](https://www.home-assistant.io/integrations/sleepiq) (cloud-api) | sleep | no | SleepIQ account |

## SMA

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Q2 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/sma#device__sma_q2) (bluetooth)<br>[SMA-Q2-OSS](https://github.com/Emeryth/sma-q2-oss) (open-firmware) | &nbsp;<br>heart-rate | no<br>no | no vendor app or account<br>flash the open firmware |

## Soundbrenner

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Core | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/soundbrenner#device__soundbrenner_core) (bluetooth) | &nbsp; | no | no vendor app or account |

## Soundpeats

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Q3 Pro | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/soundpeats#device__soundpeats_q3_pro) (bluetooth) | &nbsp; | no | no vendor app or account |

## Syai

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Ultra X1 | cgm | [SyaiKit (Trio/Loop)](https://github.com/ETolboom/SyaiKit) (bluetooth)<br>[ottai-nightscout-uploader](https://github.com/pmakhotkin/ottai-nightscout-uploader) (cloud-api) | glucose<br>glucose | no<br>no | Syai account login; official app disconnected<br>Syai follower account |

## Tsinghua University

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| τ-Ring | ring | [OpenRing](https://github.com/thuhci/OpenRing) (bluetooth) | ppg-raw, accelerometer, gyroscope, skin-temperature | yes | the ring, which is not sold |

## UGREEN

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| HiTune Max 5c | earable | [Gadgetbridge](https://gadgetbridge.org/gadgets/headphones/ugreen#device__ugreen_hitune_max_5c) (bluetooth) | &nbsp; | no | no vendor app or account |

## Ultrahuman

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Ring Air | ring | [UltraSignal developer kit](https://www.ultrahuman.com/ultrasignal) (vendor-sdk)<br>[Gadgetbridge](https://gadgetbridge.org/gadgets/rings/ultrahuman#device__ultrahuman_ring_air) (bluetooth)<br>[Ultrahuman](https://github.com/anant-j/Ultrahuman) (cloud-api)<br>[Ultrahuman Partner API docs](https://vision.ultrahuman.com/developer-docs) (cloud-api) | ppg-raw, accelerometer, skin-temperature<br>heart-rate, hrv, spo2, skin-temperature, steps, activity, stress<br>heart-rate, hrv, skin-temperature, sleep<br>heart-rate, hrv, spo2, skin-temperature, sleep, steps | yes<br>no<br>no<br>no | acceptance to UltraSignal; Ultrahuman loans a developer kit<br>no vendor app or account<br>an Ultrahuman API token<br>Ultrahuman partner approval (not self-serve) and the user's OAuth consent |

## UNA

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Watch | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/una#device__una_watch) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |

## VeryFit (white-label)

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| ID208 Plus | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/veryfit#device__veryfit_id208_plus) (bluetooth) | heart-rate, hrv, sleep, steps, activity, stress | no | no vendor app or account |

## Viatom

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| F8 | scale | [Gadgetbridge](https://gadgetbridge.org/gadgets/scales/viatom#device__viatom_f8) (bluetooth) | weight | no | no vendor app or account |

## Viran

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| C29 | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/moyoung#device__moyoung_viran_c29) (bluetooth) | heart-rate, spo2, sleep, steps, activity | no | no vendor app or account |

## Vivitar

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| HR & BP Monitor Activity Tracker | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/other#device__other_vivitar_hr_bp_monitor_activity_tracker) (bluetooth) | heart-rate, sleep, steps, activity | no | no vendor app or account |

## Wahoo

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| TICKR / TICKR X | strap | [Bluetooth Heart Rate Service 1.0](https://www.bluetooth.com/specifications/specs/heart-rate-service-1-0) (bluetooth)<br>[openant](https://github.com/Tigge/openant) (bluetooth) | heart-rate, hrv<br>heart-rate | no<br>no | nothing; standard HR service<br>an ANT USB stick (ANT+ HR profile) |

## wasp-os

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| wasp-os watches (PineTime, Colmi P8 and similar) | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/wasp-os#device__wasp_os) (bluetooth)<br>[wasp-os](https://github.com/wasp-os/wasp-os) (open-firmware) | &nbsp;<br>heart-rate, steps | no<br>no | no vendor app or account<br>flash the MicroPython firmware |

## Wellue

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| O2Ring / O2Ring-S | ring | [viatom-ble](https://github.com/ecostech/viatom-ble) (bluetooth)<br>[wellue-o2ring-protocol](https://github.com/farolone/wellue-o2ring-protocol) (bluetooth)<br>[LepuDemo](https://github.com/viatom-develop/LepuDemo) (vendor-sdk) | heart-rate, spo2<br>heart-rate, spo2<br>heart-rate, ppg-raw, spo2 | no<br>no<br>no | nothing<br>nothing<br>vendor SDK |

## Xplora

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| XMOVE | band | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/other#device__other_xplora_xmove) (bluetooth) | &nbsp; | no | no vendor app or account |

## XWatch

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| XWatch | watch | [Gadgetbridge](https://gadgetbridge.org/gadgets/wearables/other#device__other_xwatch) (bluetooth) | sleep, steps, activity | no | no vendor app or account |

## Zeo

| Model | Class | Open route | Signals | Raw signal | What it needs |
| --- | --- | --- | --- | --- | --- |
| Zeo Personal Sleep Manager | headband | [zeoLibrary](https://github.com/evsc/zeoLibrary) (usb)<br>[OSCAR](https://gitlab.com/CrimsonNape/OSCAR-SQL) (file-export) | sleep, eeg<br>sleep | yes<br>no | Bedside display serial port with the raw-data setup<br>Zeo export files |

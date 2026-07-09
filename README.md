# Edge IoT Anomaly Pipeline

This repository contains a small end-to-end edge anomaly detection pipeline built around an ESP32 + HC-SR04 ultrasonic sensor. The project collects distance measurements, logs them to CSV, and demonstrates several anomaly detection techniques on the generated data.

## Project Overview

The workflow is:

1. An ESP32 device reads distance values from an HC-SR04 sensor.
2. The firmware publishes the measured distance over serial.
3. A Python logger reads the serial stream and stores samples in a CSV file.
4. The saved data is used with several anomaly detection methods for analysis.

## Repository Structure

- `esp_firmware/` – PlatformIO project for the ESP32 firmware.
- `data_logger/` – Python script to collect serial data and save it as CSV.
- `anomaly_detection_methods/` – Example implementations of anomaly detection techniques.
- `dataset/` – Raw and processed datasets used for experimentation.

## Hardware Setup

- ESP32 development board
- HC-SR04 ultrasonic sensor
- Wiring:
  - TRIG -> GPIO 5
  - ECHO -> GPIO 18

## Firmware

The firmware is located in `esp_firmware/src/main.cpp` and is configured for PlatformIO.

### Run the firmware

```bash
cd esp_firmware
pio run -t upload
```

## Data Logger

The logger script is in `data_logger/logger.py`.

### Run the logger

```bash
python data_logger/logger.py
```

Make sure the ESP32 is connected to the correct COM port. The default script uses `COM3`.

## Anomaly Detection Methods

The repository includes several simple Python implementations:

- `anomaly_detection_methods/z_score.py`
- `anomaly_detection_methods/median_iqr.py`
- `anomaly_detection_methods/robust_z_score.py`
- `anomaly_detection_methods/isolation_forest/01_basic_isolation_forest/03_isolation_forest.ipynb`

You can run the Python scripts directly with:

```bash
python anomaly_detection_methods/z_score.py
```

## Dataset

The sample dataset is stored in `dataset/raw/distance_data.csv`.

## Notes

This project is intended as a lightweight demonstration of an edge IoT anomaly detection pipeline and can be extended with MQTT, cloud storage, or more advanced models.

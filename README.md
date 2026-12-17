# ORBIT — Space Station Environmental Monitoring

A Python-based educational spacecraft environmental monitoring simulator with anomaly detection, basic sensor fault isolation, timestamped telemetry logging and an interactive mission control dashboard.

## Overview

ORBIT connects systems engineering, embedded electronics concepts and software engineering in a simulated space station cabin monitoring system. It is a self-directed learning project, not flight-qualified hardware or an operational life-support system.

## Architecture

```mermaid
flowchart LR
    A[Simulated sensors] --> B[Python monitoring backend]
    B --> C[Independent validity and anomaly checks]
    C --> D[CSV telemetry]
    D --> E[Streamlit mission control]
```

## Features

- Simulated CO₂ concentration, temperature, humidity and cabin pressure.
- New readings approximately every two seconds.
- Random injection of abnormal environmental readings.
- Independent sensor validity and environmental threshold checks.
- Simultaneous reporting of faults and environmental alerts.
- Timestamped CSV telemetry and interactive historical graphs.

## Run locally

Install Python, clone this repository, and open a terminal in the project directory.

```bash
python -m pip install -r requirements.txt
python space_station_monitor.py
```

Leave the backend running. In a second terminal:

```bash
python -m streamlit run dashboard.py
```

Open http://localhost:8501. On Windows, use `py` instead of `python` if needed. Stop either process with Ctrl+C. The generated telemetry CSV is excluded from version control.

## Example controlled integration test

For input CO₂ = -500 ppm, temperature = 38 °C, humidity = 45%, pressure = 1013 hPa, the expected results are:

- Sensor fault: INVALID CO2 READING
- Environmental warning: ABNORMAL TEMPERATURE

This scenario passed during the local learning exercise, demonstrating that an invalid reading does not suppress checks of other readings.

## Preliminary hardware concept

| Candidate | Role | Data interface |
|---|---|---|
| Sensirion SCD41 | CO₂ sensing | I²C |
| Bosch BME280 | Temperature, humidity, pressure | I²C |
| ESP32 | Data acquisition and processing | I²C / SPI |
| W5500 | Wired Ethernet | SPI |

The hardware is conceptual only; no physical integration or spaceflight qualification has been performed.

## Limitations and next steps

- Readings and anomaly thresholds are illustrative, not actual spacecraft safety limits.
- The simulation is random rather than a validated cabin physics model.
- Sensor validation does not yet cover missing data, stale readings or all device-specific faults.
- Communication is represented by a local file, not implemented spacecraft Ethernet telemetry.
- The dashboard requires a running local backend; stale telemetry detection and automated verification are future work.
- No real telemetry or personal data is included.


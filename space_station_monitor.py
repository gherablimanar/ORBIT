"""ORBIT: simulated cabin environmental telemetry (educational prototype)."""
import csv
import random
import time
from datetime import datetime
from pathlib import Path

DATA_FILE = Path(__file__).parent / "telemetry.csv"


def read_sensors():
    """Generate simulated readings and occasionally inject anomalies."""
    co2 = random.uniform(600, 900)
    temperature = random.uniform(21, 24)
    humidity = random.uniform(40, 55)
    pressure = random.uniform(1000, 1020)

    if random.random() < 0.1:
        co2 = random.uniform(1100, 2000)
    if random.random() < 0.1:
        temperature = random.uniform(28, 40)
    if random.random() < 0.1:
        humidity = random.uniform(75, 90)
    if random.random() < 0.1:
        pressure = random.uniform(900, 950)

    return {
        "co2": round(co2, 2),
        "temperature": round(temperature, 2),
        "humidity": round(humidity, 2),
        "pressure": round(pressure, 2),
    }


def analyze_readings(readings):
    """Independently check physical validity and environmental thresholds."""
    faults = []
    alerts = []

    if readings["co2"] < 0:
        faults.append("INVALID CO2 READING")
    elif readings["co2"] > 1000:
        alerts.append("HIGH CO2")

    if readings["temperature"] < -273.15:
        faults.append("INVALID TEMPERATURE READING")
    elif not 18 <= readings["temperature"] <= 27:
        alerts.append("ABNORMAL TEMPERATURE")

    if not 0 <= readings["humidity"] <= 100:
        faults.append("INVALID HUMIDITY READING")
    elif not 30 <= readings["humidity"] <= 70:
        alerts.append("ABNORMAL HUMIDITY")

    if readings["pressure"] < 0:
        faults.append("INVALID PRESSURE READING")
    elif not 980 <= readings["pressure"] <= 1040:
        alerts.append("ABNORMAL PRESSURE")

    return faults, alerts


def log_data(readings, faults, alerts):
    """Append the current sample and status to a local CSV."""
    with DATA_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if file.tell() == 0:
            writer.writerow([
                "timestamp", "co2", "temperature", "humidity",
                "pressure", "faults", "alerts"
            ])
        writer.writerow([
            datetime.now().isoformat(),
            readings["co2"],
            readings["temperature"],
            readings["humidity"],
            readings["pressure"],
            "; ".join(faults),
            "; ".join(alerts),
        ])


def main():
    try:
        while True:
            readings = read_sensors()
            faults, alerts = analyze_readings(readings)
            print(readings)
            if faults:
                print("SENSOR FAULT:", faults)
            if alerts:
                print("WARNING:", alerts)
            if not faults and not alerts:
                print("STATUS: NORMAL")
            log_data(readings, faults, alerts)
            time.sleep(2)
    except KeyboardInterrupt:
        print("\nMonitoring stopped.")


if __name__ == "__main__":
    main()

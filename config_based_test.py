
import json
import csv
from datetime import datetime

# Read configuration file
with open("data/test_config.json", "r") as config_file:
    config = json.load(config_file)

# Get settings from JSON
total_systems = config["total_systems"]
minimum_read_speed = config["minimum_read_speed"]
expected_firmware = config["expected_firmware"]
failure_system = config["simulate_failure_system"]

# Generate system names
ssd_systems = []

for number in range(1, total_systems + 1):
    ssd_systems.append(f"SSD_{number:03d}")

results = []

print("========== CONFIG-BASED SSD TESTING ==========")

for system in ssd_systems:

    test_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        # Simulated test measurements
        ssd_detected = True
        read_speed = 3500
        firmware_version = "2.5.1"

        # Simulate a system failure
        if system == failure_system:
            ssd_detected = False

        if not ssd_detected:
            raise RuntimeError("SSD not detected")

        if read_speed < minimum_read_speed:
            raise ValueError("Read speed below minimum")

        if firmware_version != expected_firmware:
            raise ValueError("Firmware version mismatch")

        status = "PASS"
        error_message = ""

    except (RuntimeError, ValueError) as error:
        status = "FAIL"
        error_message = str(error)

    results.append({
        "System": system,
        "Test_Time": test_time,
        "Read_Speed": read_speed,
        "Firmware": firmware_version,
        "Status": status,
        "Error": error_message
    })

# Save CSV report
with open("reports/config_test_report.csv", "w", newline="") as report_file:

    columns = [
        "System",
        "Test_Time",
        "Read_Speed",
        "Firmware",
        "Status",
        "Error"
    ]

    writer = csv.DictWriter(report_file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(results)

# Calculate results
passed = sum(1 for item in results if item["Status"] == "PASS")
failed = sum(1 for item in results if item["Status"] == "FAIL")

print("\nTotal Systems:", total_systems)
print("Passed:", passed)
print("Failed:", failed)
print("Report: reports/config_test_report.csv")

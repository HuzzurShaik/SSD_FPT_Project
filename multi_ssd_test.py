
import csv
from datetime import datetime

# Generate 150 simulated SSD systems
ssd_systems = []

for number in range(1, 151):
    system_name = f"SSD_{number:03d}"
    ssd_systems.append(system_name)

# Store results
results = []

print("========== SSD LAB TESTING ==========")

for system in ssd_systems:

    # Capture test start time
    test_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        ssd_detected = True

        # Simulate one failure
        if system == "SSD_010":
            ssd_detected = False

        if not ssd_detected:
            raise RuntimeError("SSD not detected")

        status = "PASS"
        error_message = ""

    except RuntimeError as error:
        status = "FAIL"
        error_message = str(error)

    # Store individual system result
    results.append({
        "System": system,
        "Test_Time": test_time,
        "Status": status,
        "Error": error_message
    })

    print(system, status, test_time)

# Generate CSV report
with open("reports/ssd_test_report.csv", "w", newline="") as file:

    fieldnames = ["System", "Test_Time", "Status", "Error"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(results)

# Calculate summary
passed = sum(1 for item in results if item["Status"] == "PASS")
failed = sum(1 for item in results if item["Status"] == "FAIL")

print("\n========== FINAL SUMMARY ==========")
print("Total Systems:", len(results))
print("Passed:", passed)
print("Failed:", failed)
print("CSV report generated successfully!")

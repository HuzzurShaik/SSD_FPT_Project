
# SSD FPT AUTOMATION RUNNER

def power_on_test():

    print("Checking SSD detection...")

    ssd_detected = False

    if not ssd_detected:
        raise RuntimeError("SSD not detected")

    return True


def read_test():

    print("Checking SSD read speed...")

    read_speed = 3500
    minimum_speed = 3000

    if read_speed < minimum_speed:
        raise ValueError("Read speed below minimum")

    return True


def firmware_test():

    print("Checking firmware version...")

    firmware_version = "2.5.1"

    if not firmware_version:
        raise ValueError("Firmware version missing")

    return True


# Store test results
results = {}

# List of tests
tests = [
    ("Power On Test", power_on_test),
    ("Read Test", read_test),
    ("Firmware Test", firmware_test)
]


print("\n========== SSD FPT AUTOMATION ==========")

# Execute every test
for test_name, test_function in tests:

    print("\nRunning:", test_name)

    try:
        test_function()
        results[test_name] = "PASS"

    except Exception as error:
        results[test_name] = "FAIL"
        print("Error Details:", error)


# Calculate statistics
total = len(results)
passed = list(results.values()).count("PASS")
failed = list(results.values()).count("FAIL")

# Display final report
print("\n========== FINAL TEST REPORT ==========")

for name, status in results.items():
    print(name, ":", status)

print("---------------------------------------")
print("Total Tests:", total)
print("Passed:", passed)
print("Failed:", failed)

if total > 0:
    print("Pass Percentage:", round((passed / total) * 100, 1), "%")

print("=======================================")


# Define error classification rules

device_errors = [
    "DEVICE_NOT_FOUND",
    "FIRMWARE_VALIDATION_FAILED"
]

system_errors = [
    "TIMEOUT",
    "SYSTEM_NOT_RESPONDING"
]

script_errors = [
    "SCRIPT_ERROR",
    "PYTHON_EXCEPTION"
]


# Read SSD log file
with open("logs/ssd_test.log", "r") as log_file:
    log_lines = log_file.readlines()


print("========== SSD ERROR CLASSIFIER ==========")

for line in log_lines:

    if "ERROR" in line:

        if any(error in line for error in device_errors):
            print("DEVICE ISSUE:", line.strip())

        elif any(error in line for error in system_errors):
            print("SYSTEM ISSUE:", line.strip())

        elif any(error in line for error in script_errors):
            print("SCRIPT ISSUE:", line.strip())

        else:
            print("UNKNOWN ERROR:", line.strip())


print("==========================================")

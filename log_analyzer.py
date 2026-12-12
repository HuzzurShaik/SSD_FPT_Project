
# Open the SSD log file
with open("logs/ssd_test.log", "r") as log_file:

    log_lines = log_file.readlines()

# Count different types of messages
error_count = 0
pass_count = 0
info_count = 0

print("========== SSD LOG ANALYZER ==========")

for line in log_lines:

    if "ERROR" in line:
        error_count += 1
        print("ERROR FOUND:", line.strip())

    elif "PASS" in line:
        pass_count += 1

    elif "INFO" in line:
        info_count += 1

print("--------------------------------------")
print("Total Log Lines:", len(log_lines))
print("Errors:", error_count)
print("Passed Messages:", pass_count)
print("Information Messages:", info_count)
print("======================================")

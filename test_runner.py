
from test_scripts.power_on_test import power_on_test
from test_scripts.read_test import read_test

# Run SSD tests
results = {}

results["Power On Test"] = power_on_test()
results["Read Test"] = read_test()

# Calculate results
total_tests = len(results)
passed = 0
failed = 0

for status in results.values():
    if status:
        passed += 1
    else:
        failed += 1

pass_percentage = (passed / total_tests) * 100

# Build the report
report = []

report.append("========== SSD TEST REPORT ==========")

for test_name, status in results.items():
    if status:
        report.append(f"{test_name}: PASS")
    else:
        report.append(f"{test_name}: FAIL")

report.append("------------------------------------")
report.append(f"Total Tests: {total_tests}")
report.append(f"Passed: {passed}")
report.append(f"Failed: {failed}")
report.append(f"Pass Percentage: {pass_percentage:.1f}%")
report.append("====================================")

# Convert report lines into one text string
report_text = "\n".join(report)

# Display report in Terminal
print(report_text)

# Save report inside logs folder
with open("logs/test_results.log", "w") as log_file:
    log_file.write(report_text)

print("\nReport saved successfully!")

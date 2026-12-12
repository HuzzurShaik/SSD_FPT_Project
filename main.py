
from test_scripts.power_on_test import power_on_test
from test_scripts.read_test import read_test

print("================================")
print("       SSD FPT TEST RUNNER")
print("================================")

power_result = power_on_test()

print("--------------------------------")

read_result = read_test()

print("--------------------------------")

print("FINAL TEST SUMMARY")

print("Power On Test:", power_result)
print("Read Test:", read_result)

print("================================")

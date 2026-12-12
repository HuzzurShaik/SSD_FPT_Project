
def power_on_test():

    print("\nStarting Power On Test")

    try:
        ssd_detected = True

        if not ssd_detected:
            raise RuntimeError("SSD not detected")

        print("PASS: SSD detected")

    except RuntimeError as error:
        print("FAIL:", error)

    print("Power On Test Finished")


def read_test():

    print("\nStarting Read Test")

    try:
        read_speed = 3500
        minimum_speed = 3000

        if read_speed < minimum_speed:
            raise ValueError("Read speed below minimum")

        print("PASS: Read speed acceptable")

    except ValueError as error:
        print("FAIL:", error)

    print("Read Test Finished")


power_on_test()
read_test()

print("\nAll tests have finished.")

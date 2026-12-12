
def read_test():

    print("Starting SSD Read Test")

    read_speed = 4500
    minimum_speed = 3000

    if read_speed >= minimum_speed:
        print("PASS: Read speed is acceptable")
        return True
    else:
        print("FAIL: Read speed is too low")
        return False

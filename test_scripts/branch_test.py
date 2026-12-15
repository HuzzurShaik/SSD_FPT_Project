print("SSD FPT Branch Testing")

ssd_id = "SSD_001"
read_speed = 3500

print("SSD ID:", ssd_id)
print("Read Speed:", read_speed, "MB/s")

if read_speed >= 3000:
    print("Test Status: PASS")
else:
    print("Test Status: FAIL")
    
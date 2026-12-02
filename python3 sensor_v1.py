import time

import board

import adafruit_vl53l1x

i2c = board.I2C() 

vl53 = adafruit_vl53l1x.VL53L1X(i2c)

vl53.distance_mode = 1
vl53.timing_budget = 100

print("VL53L1X Simple Test.")
print("--------------------_")
model_id, module_type, mask_rev = vl53.model_info
print(f"Model ID: 0x{model_id:0X}")
print(f"Module Type: 0x{module_type:0X}")
print(f"Mask Revision : 0x{mask_rev:0X}")
print("Distance Mode: ",  end="")
if vl53.distance == 1:
    print ("SHORT)
elif vl53.distance_mode == 2:
    print("LONG")
else:
    print("LONG")
else:
    print("UNKNOWN")
print(f"Timing Budget: {vl53.timing_budget}")
print ("--------------------")

vl53.start_ranging()

while True:
    if vl53.data_ready:
        print(f"Distance: {vl53.distance} cm")
        vl53.clear_interrupt()
        time.sleep (1.0)


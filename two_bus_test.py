import time
import board 
from adafruit_extended_bus import ExtendedI2C
import adafruit_vl53l1x

i2c_a = board.I2C()
i2c_b = ExtendedI2C(3)

sensor_a = adafruit_vl53l1x.VL53L1X(i2c_a)
sensor_b = adafruit_vl53l1x.VL53L1X(i2c_b)
sensor_a.start_ranging()
sensor_b.start_ranging()

while True:
    a = None
    b = None
    if sensor_a.data_ready:
        a = sensor_a.distance
        sensor_a.clear_interrupt()
    if sensor_b.data_ready:
        b = sensor_b.distance
        sensor_b.clear_interrupt()
    print ("A:", a, "cm  B:", b, "cm")
    time.sleep(0.1)

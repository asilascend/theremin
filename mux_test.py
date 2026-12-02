import time 
import board 
import adafruit_tca9548a
import adafruit_vl53l1x

i2c = board.I2C()
mux = adafruit_tca9548a.TCA9548A(i2c)

sensor_a = adafruit_vl53l1x.VL53L1X(mux[1])

sensor_a.start_ranging()

while True: 
    if sensor_a.start_ranging:
        print("A:", sensor_a.distance, "cm")
        sensor_a.clear_interrupt()
    time.sleep(0.1)

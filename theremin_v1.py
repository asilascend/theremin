import time
import board
import adafruit_vl53l1x

i2c = board.I2C()
sensor = adafruit_vl53l1x.VL53L1X(i2c)
sensor.start_ranging()

NEAR = 5
FAR = 40
LOW = 200
HIGH = 800

while True:
    if sensor.data_ready:
       d = sensor.distance	
       sensor.clear_interrupt()
       if d is not None:
           d = max(NEAR, min(FAR, d))
           freq =HIGH - (d -NEAR) / (FAR - NEAR) * (HIGH -LOW)
           print(round(d), "cm ->",
round(freq), "Hz")
    time.sleep(0.05)

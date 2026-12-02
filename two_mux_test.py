import time
import board
import adafruit_tca9548a
import adafruit_vl53l1x

i2c = board.I2C()
mux = adafruit_tca9548a.TCA9548A(i2c)

sensor_a = adafruit_vl53l1x.VL53L1X(mux[2])
sensor_b = adafruit_vl53l1x.Vl53L1X(mux[1])
sensor_a.start_ranging()
sensor_b.start_ranging()

while True:
    a = b = None
    if sensor_a.data_ready:
        a = sensor_a.distance
        sensor_a.clear_interrupt()
    if sensor_b.data_ready:
        b = sensor_b.distance
        sensor_b.clear_interrupt()
    print("A:", a, "cm  B:", b, "cm")
    time.sleep(0.1)

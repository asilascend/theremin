import time 
import atexit
import fluidsynth
import board
import adafruit_extended_bus
import adafruit_vl53l1x

i2c_a = board.I2C()
i2c_b = adafruit_extended_bus.ExtendedI2C(3)
sensor_a = adafruit_vl53l1x.VL53L1X(i2c_a)
sensor_b = adafruit_vl53l1x.VL53L1X(i2c_b)
sensor_a.start_ranging()
sensor_b.start_ranging()
atexit.register(sensor_a.stop_ranging)
atexit.register(sensor_b.stop_ranging)

NEAR = 5
FAR = 40 
CUTOFF = 50
PROGRAM = 19
SCALE = [60, 62, 64, 67, 69, 72, 74, 76, 79, 81]

fs = fluidsynth.Synth()
fs.start(driver="alsa", device="plughw:Headphones")
sfid = fs.sfload("/usr/share/sounds/sf2/FluidR3_GM.sf2")
fs.program_select(0, sfid, 0, PROGRAM)
fs.cc(0, 11, 100)
atexit.register(fs.delete)

current = None

while True:
    if sensor_a.data_ready:
        a = sensor_a.distance
        print("A:", a)
        sensor_a.clear_interrupt()
        if a is not None and a < CUTOFF:
            a = max(NEAR, min(FAR, a))
            pos = (FAR - a) / (FAR - NEAR)
            note = SCALE[int(pos * (len(SCALE) - 1) + 0.5)]
            if note != current:
                if current is not None:
                    fs.noteoff(0, current)
                fs.noteon(0, note, 100)
                current = note
        else:
            if current is not None:
                fs.noteoff(0, current)
                current = None
    if sensor_b.data_ready:
        b = sensor_b.distance
        print("B:", b)
        sensor_b.clear_interrupt()
        if b is not None:
            b = max(NEAR, min(FAR, b))
            level = int((b - NEAR) / (FAR -NEAR) * 127)
            fs.cc(0, 11, level)
    time.sleep(0.05)

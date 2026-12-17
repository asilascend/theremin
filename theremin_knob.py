import time
import atexit
import fluidsynth
import board
import adafruit_extended_bus
import adafruit_vl53l1x
import knob_input

i2c_a = board.I2C()
i2c_b = adafruit_extended_bus.ExtendedI2C(3)
sensor_a = adafruit_vl53l1x.VL53L1X(i2c_a)
sensor_b = adafruit_vl53l1x.VL53L1X(i2c_b)
sensor_a.distance_mode = 1
sensor_b.distance_mode = 1
sensor_a.timing_budget = 15
sensor_b.timing_budget = 15
sensor_a.start_ranging()
sensor_b.start_ranging()
atexit.register(sensor_a.stop_ranging)
atexit.register(sensor_b.stop_ranging)

NEAR = 5
FAR = 40
CUTOFF = 50
PROGRAM =40 
BASE = 67
RANGE = 12

fs = fluidsynth.Synth()
fs.start(driver="alsa", device="plughw:BossDAC")
sfid =fs.sfload("/usr/share/sounds/sf2/FluidR3_GM.sf2")
fs.program_select(0, sfid, 0, PROGRAM)
fs.cc(0, 101, 0)
fs.cc(0, 100, 0)
fs.cc(0, 6, RANGE)
fs.cc(0, 38, 0)
fs.cc(0, 101, 127)
fs.cc(0, 100, 127)
fs.cc(0, 11, 100)
atexit.register(fs.delete)

playing = False
bend =0.0

while True:
    knob_input.update(fs, sfid)
    if sensor_a.data_ready:
        a = sensor_a.distance
        sensor_a.clear_interrupt()
        if a is not None and a < CUTOFF:
            a = max(NEAR, min(FAR, a))
            pos = (FAR - a) /(FAR - NEAR)
            target = (pos * 2-1) * RANGE
            if not playing:
                bend = target
                fs.pitch_bend(0, int(bend / RANGE *  8191))
                fs.noteon(0, BASE, 100)
                playing = True
            else:
                bend = bend + (target -bend) * 0.8
                fs.pitch_bend(0, int(bend / RANGE * 8191))
        else:
            if playing:
                fs.noteoff(0, BASE)
                playing = False
    if sensor_b.data_ready:
        b = sensor_b.distance
        sensor_b.clear_interrupt()
        if b is not None:
            b = max(NEAR, min(FAR, b))
            level = int((b - NEAR) / (FAR -NEAR) *127)
            fs.cc(0, 11, level)
    time.sleep(0.005)

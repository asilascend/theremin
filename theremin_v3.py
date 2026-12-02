import time
import atexit
import numpy as np
import sounddevice as sd
import board
from adafruit_extended_bus import ExtendedI2C
import adafruit_vl53l1x

i2c_a = board.I2C()
i2c_b = ExtendedI2C(3)
sensor_a = adafruit_vl53l1x.VL53L1X(i2c_a)
sensor_b = adafruit_vl53l1x.VL53L1X(i2c_b)
sensor_a.start_ranging()
sensor_b.start_ranging()
atexit.register(sensor_a.stop_ranging)
atexit.register(sensor_b.stop_ranging)

NEAR = 5
FAR = 40
LOW = 200
HIGH = 800
CUTOFF = 50
MAX_VOLUME = 0.4

SAMPLE_RATE =44100
freq = LOW
phase = 0.0
volume = 0.0
vol_level = 0.2
pitch_on = False

def callback(outdata, frames, time_info, status):
    global phase
    step = 2 * np.pi * freq / SAMPLE_RATE
    phases = phase + step * np.arange(frames)
    wave = volume * np.sin(phases)
    outdata[:, 0] = wave
    outdata[:, 1] = wave
    phase = (phase + step * frames) % (2 * np.pi)

stream = sd.OutputStream(samplerate=SAMPLE_RATE, channels=2, device="Headphones", callback=callback)
stream.start()

while True:
    if sensor_a.data_ready:
        a = sensor_a.distance
        sensor_a.clear_interrupt()
        if a is not None and a <CUTOFF:
            a = max(NEAR, min(FAR, a))
            freq = HIGH - (a -NEAR) / (FAR - NEAR) * (HIGH - LOW)
            pitch_on = True
        else:
            pitch_on = False
    if sensor_b .data_ready:
        b = sensor_b.distance
        sensor_b.clear_interrupt()
        if b is not None:
            b = max(NEAR, min(FAR, b))
            vol_level = (b - NEAR) / (FAR - NEAR) * MAX_VOLUME
    if pitch_on:
        volume = vol_level
    else:
        volume = 0
    time.sleep(0.05)

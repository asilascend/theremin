import time
import numpy as np
import sounddevice as sd
import board
import adafruit_vl53l1x

i2c = board.I2C()
sensor = adafruit_vl53l1x.VL53L1X(i2c)
sensor.start_ranging()

NEAR = 5
FAR = 40
LOW = 200
HIGH = 800

CUTOFF = 50

SAMPLE_RATE = 44100
freq = LOW
phase = 0.0

volume = 0.3

def callback(outdata, frames, time_info, status):
    global phase
    step = 2 * np.pi * freq / SAMPLE_RATE
    phases = phase + step * np.arange(frames)
    wave = volume * np.sin(phases)
    outdata[:, 0] = wave
    outdata[:, 1] = wave
    phase = (phase + step * frames) % (2 * np.pi)

stream= sd.OutputStream(samplerate=SAMPLE_RATE, channels=2, device="Headphones", callback=callback)
stream.start()
while True: 
    if sensor.data_ready:
       d = sensor.distance	
       sensor.clear_interrupt()
       if d is not None and d < CUTOFF:
           d = max(NEAR, min(FAR, d))
           freq =HIGH - (d -NEAR) / (FAR - NEAR) * (HIGH -LOW)
           volume = 0.3
           print(round(d), "cm ->",
round(freq), "Hz")
       else:
           volume = 0
           time.sleep(0.05)

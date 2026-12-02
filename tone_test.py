import numpy as np 
import sounddevice as sd

SAMPLE_RATE = 44100
FREQ = 440 
DURATION = 2

t = np.arange(int(SAMPLE_RATE * DURATION)) / SAMPLE_RATE
wave = 0.3 * np.sin(2 * np.pi * FREQ * t)

stereo = np.column_stack((wave, wave))

sd.play(stereo, SAMPLE_RATE, device= "Headphones")
sd.wait()

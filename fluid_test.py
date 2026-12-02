import time
import fluidsynth

fs = fluidsynth.Synth()
fs.start(driver="alsa", device="plughw:Headphones")
sfid = fs.sfload("/usr/share/sounds/sf2/FluidR3_GM.sf2")
fs.program_select(0, sfid, 0 ,0)
fs.noteon(0, 60, 100)
time.sleep(2)
fs.noteoff(0, 60)
time.sleep(0.5)
fs.delete()

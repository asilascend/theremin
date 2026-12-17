import time
import board
import busio
import digitalio
import adafruit_mcp3xxx.mcp3008 as MCP
from adafruit_mcp3xxx.analog_in import AnalogIn

FAVORITES = [75, 73, 79, 40, 82, 54]
MARGIN = 25

spi = busio.SPI(board.SCK, board.MOSI, board.MISO)
cs = digitalio.DigitalInOut(board.D25)
mcp = MCP.MCP3008(spi, cs)
knob = AnalogIn(mcp, MCP.P0)

slot = None
last_check = 0.0

def update(fs, sfid):
    global slot, last_check
    now = time.time()
    if now -last_check < 0.1:
        return
    last_check = now
    raw = knob.value // 64
    width = 1024 / len(FAVORITES) 
    new = min(int(raw / width), len(FAVORITES) - 1)
    if slot is not None:
        low = slot * width - MARGIN
        high = (slot + 1) * width + MARGIN
        if low <= raw <= high:
            return
    slot = new
    fs.program_select(0, sfid, 0, FAVORITES[slot])
    print("instrument", FAVORITES[slot])

import time
import board
import busio
import digitalio
import adafruit_mcp3xxx.mcp3008 as MCP 
from adafruit_mcp3xxx.analog_in import AnalogIn

spi = busio.SPI(board.SCK, board.MOSI, board.MISO)
cs = digitalio.DigitalInOut(board.D25)
mcp = MCP.MCP3008(spi, cs)
knob = AnalogIn(mcp, MCP.P0)

while True:
    raw = knob.value // 64
    print(raw, raw // 64)
    time.sleep(0.2)


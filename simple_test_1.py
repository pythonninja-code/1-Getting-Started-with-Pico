#Makes the onboard green LED light up for 2 seconds#
from machine import Pin
import time
led = Pin(25, Pin.OUT)

led.value(1)
time.sleep(2)
led.value(0)


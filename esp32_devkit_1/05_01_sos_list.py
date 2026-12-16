from machine import Pin, Signal
from time import sleep

led = Signal(2, Pin.OUT)
delays_list = [0.2, 0.2, 0.2, 0.6, 0.6, 0.6]

while True:
    for delay in delays_list:
        led.on()
        sleep(delay)
        led.off()
        sleep(delay)
        
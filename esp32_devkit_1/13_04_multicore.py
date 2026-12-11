from machine import Pin
from time import sleep
import _thread

switch = Pin(12, Pin.IN, Pin.PULL_UP)

# Both threads run on the same core, taking turns
def counter_thread():
    x = 0
    while True:
        x += 1
        print(x)
        sleep(1)
        
def button_thread():
    while True:
        if switch.value() == 0:
            print("button pressed")
        sleep(0.1)

_thread.start_new_thread(button_thread, ( ))
counter_thread()


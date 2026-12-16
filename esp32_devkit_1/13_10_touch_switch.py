from machine import TouchPad, Pin, Signal

touch_pad = TouchPad(Pin(32))
led = Signal(2, Pin.OUT)

touch_thresold = 100

while True:
    if touch_pad.read() < touch_thresold:
        led.on()
    else:
        led.off()
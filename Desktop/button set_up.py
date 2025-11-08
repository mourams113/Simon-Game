from machine import Pin
import time

button1 = Pin(17, Pin.IN, Pin.PULL_UP)
button2 = Pin(16, Pin.IN, Pin.PULL_UP)
button3 = Pin(14, Pin.IN, Pin.PULL_UP)
button4 = Pin(15, Pin.IN, Pin.PULL_UP)
blue = Pin(22, Pin.OUT)
red = Pin(21, Pin.OUT)
green = Pin(10, Pin.OUT)
yellow = Pin(6, Pin.OUT)

while True:
    if button1.value() == 0:
        blue.value(1)
    elif button2.value() == 0:
        red.value(1)
    elif button3.value() == 0:
        yellow.value(1)
    elif button4.value() == 0:
        green.value(1)
    else:
        blue.value(0)
        red.value(0)
        green.value(0)
        yellow.value(0)
    time.sleep(0.2)
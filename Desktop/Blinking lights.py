from machine import Pin
import time

blue = Pin(22, Pin.OUT)
red = Pin(21, Pin.OUT)
green = Pin(10, Pin.OUT)
yellow = Pin(6, Pin.OUT)

while True:
    blue.value(0)
    red.value(0)
    green.value(0)
    yellow.value(0)
    time.sleep(1)
    blue.value(1)
    red.value(1)
    green.value(1)
    yellow.value(1)
    time.sleep(1)
from machine import Pin
import time
import random

button1 = Pin(17, Pin.IN, Pin.PULL_UP)
button2 = Pin(16, Pin.IN, Pin.PULL_UP)
button3 = Pin(14, Pin.IN, Pin.PULL_UP)
button4 = Pin(15, Pin.IN, Pin.PULL_UP)
buttons = [button1, button2, button3, button4]

blue = Pin(22, Pin.OUT)
red = Pin(21, Pin.OUT)
green = Pin(10, Pin.OUT)
yellow = Pin(6, Pin.OUT)
leds = [blue, red, yellow, green]

def pattern(pattern):
    time.sleep(0.8)
    for i in pattern:
        for led in leds:
            led.value(0)
        leds[i].value(1)
        time.sleep(0.6)
        leds[i].value(0)
        time.sleep(0.3)
    for led in leds:
        led.value(0)
    time.sleep(0.5)
    
def user_response(length):
    lst = []
    while len(lst) < length:
        if button1.value() == 0:
            blue.value(1)
            lst.append(0)
            while button1.value() == 0:
                time.sleep(0.05)
        elif button2.value() == 0:
            red.value(1)
            lst.append(1)
            while button2.value() == 0:
                time.sleep(0.05)
        elif button3.value() == 0:
            yellow.value(1)
            lst.append(2)
            while button3.value() == 0:
                time.sleep(0.05)
        elif button4.value() == 0:
            green.value(1)
            lst.append(3)
            while button4.value() == 0:
                time.sleep(0.05)
        else:
            blue.value(0)
            red.value(0)
            green.value(0)
            yellow.value(0)
        time.sleep(0.2)
    for led in leds:
        led.value(0)
    return lst

def incorrect():
        red.value(0)
        time.sleep(0.2)
        red.value(1)
        time.sleep(0.2)
        red.value(0)
        time.sleep(0.2)
        red.value(1)
        time.sleep(0.2)
        red.value(0)
    
def correct():
        green.value(0)
        time.sleep(0.2)
        green.value(1)
        time.sleep(0.2)
        green.value(0)
        time.sleep(0.2)
        green.value(1)
        time.sleep(0.2)
        green.value(0)

pattern1 = []
while True:
    pattern1.append(random.randint(0,3))
    
    pattern(pattern1)
    
    user_input = user_response(len(pattern1))
    
    if user_input == pattern1:
        correct()
        time.sleep(0.5)
    else:
        incorrect()
        pattern1 = []
        time.sleep(1.5)
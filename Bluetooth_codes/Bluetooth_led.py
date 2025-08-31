from gpiozero import LED
from bluedot import BlueDot

led = LED(23)
bluetooth = BlueDot()

try:
    while True:
        bluetooth.when_pressed=led.on
        bluetooth.when_released=led.off

except:
    led.close()
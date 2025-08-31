from gpiozero import PWMLED

led = PWMLED(24)

try:
    while True:
        a = float(input("enter a value for the brightness of Led from 0-1: "))
        led.value = a

except KeyboardInterrupt:
    led.close()
    
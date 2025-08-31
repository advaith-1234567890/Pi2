from gpiozero import PWMLED, Button
from time import sleep

led = PWMLED(24)
button = Button (23)

a = 0

try:
    while True:
#         while button.value == 1:
#             if a == 0:
#                 b = 0
#             elif a == 100:
#                 b = 1
#             if b == 0:
#                 a += 5
#             elif b == 1:
#                 a -= 5
#             led.value = a/100
#             print (led.value)
#             sleep (0.05)
        while button.value == 1:
            a = round(a,2)
            print(a)
            led.value = a
            if a < 0.01:
                b = 0
                a = 0
            elif a > 0.99:
                b = 1
                a = 1
            if b == 0:
                a += 0.05
            elif b == 1:
                a -= 0.05
            sleep (0.05)
        
        else:
            led.value = 0

except KeyboardInterrupt:
    led.close()
    

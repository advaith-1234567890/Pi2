from gpiozero import LEDCharDisplay
from time import sleep

LED = LEDCharDisplay(14,15,18,23,24,25,8)
         
try:
    while True:
        for i in "0123456789QWERTYUIOPASDFGHJKLZXCVBNM":
            try:
                LED.value = str(i)
                sleep(0.5)
            except:
                print(f"nsupported charter:{i}")
                sleep(0.5)

except:
    LED.close()                                                                             
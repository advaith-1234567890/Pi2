from gpiozero import Button,LED
from random import uniform
from time import sleep

b2 = Button(24)
b1 = Button(23)
led = LED(14)
a = 1

try:
    while True:
        delay = uniform(6,10)
        if b1.is_pressed :
                print("player1 loses for cheating")
                break
                a = 0
        elif b2.is_pressed :
                print("player2 loses for cheating")
                break
                a = 0
        sleep(delay)
        if a == 1 :
            led.on()
            while True:
                if b1.is_pressed :
                    print("player1 wins")
                    break
                elif b2.is_pressed :
                    print("player2 wins")
                    break
        led.off()
        a = 1
        
except KeyboardInterrupt:
    led.close()
    b1.close()
    b2.close()
    



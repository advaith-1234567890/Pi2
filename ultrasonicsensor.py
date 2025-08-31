from gpiozero import DistanceSensor
from time import sleep

sensor = DistanceSensor(24,23)
         
try:
    while True:
        print (round(sensor.distance * 100,2))
        sleep(0.5)

except:
    sensor.close()
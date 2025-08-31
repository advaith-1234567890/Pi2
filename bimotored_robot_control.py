from gpiozero import Motor , Robot
from time import sleep

robot = Robot(Motor(23,24),Motor(6,5))

try:
    while True:
        robot.forward()
        sleep(3)
        robot.stop()
        sleep(1)
        robot.backward()
        sleep(3)
        robot.stop()
        sleep(1)
        robot.left()
        sleep(3)
        robot.stop()
        sleep(1)
        robot.right()
        sleep(3)
        robot.stop()
        sleep(1)
        
except KeyboardInterrupt :
    robot.close()
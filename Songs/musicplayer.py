from gpiozero import Button
import pygame.mixer
from pygame.mixer import Sound
from time import sleep

pygame.mixer.init()

b2 = Button(24)
b1 = Button(23)
song = Sound("soft-background-music-368633.mp3")

try:
    while True:
        b1.when_pressed = song.play
        b2.when_pressed = song.stop
        
except KeyboardInterrupt:
    b1.close()
    b2.close()
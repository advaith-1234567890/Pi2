from gpiozero import Button
from picamera2 import Picamera2, Preview
from signal import pause

button = Button(23)

picam2 = Picamera2()
picam2.start_preview(Preview.QTGL)
picam2.start()

count = 0

def capture():
    global count
    picam2.capture_file(f"image_{count}.jpg")
    count+=1

try:
    button.when_pressed = capture
    
    pause()
    
except:
    button.close()
    picam2.stop_preview()
    picam2.stop()
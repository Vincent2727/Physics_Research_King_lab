from gpiozero import OutputDevice
from time import sleep
from picamera2 import Picamera2

# Define the BCM gpio pins
DIR_PIN = 20
STEP_PIN = 21

MS1 = OutputDevice(14)
MS2 = OutputDevice(15)
MS3 = OutputDevice(18)

dir_pin = OutputDevice(DIR_PIN)
step_pin = OutputDevice(STEP_PIN)

# Set microstepping to 1/16
# MS1.on()
# MS2.on()
# MS3.on()

def rotate_steps(steps, clockwise=True, delay=0.002):
    # Set the direction 
    dir_pin.value = clockwise

    for _ in range(steps):
        step_pin.on()
        sleep(delay)
        step_pin.off()
        sleep(delay)


# Define the camera
picam2 = Picamera2()
config = picam2.create_still_configuration()
picam2.configure(config)
picam2.start()
sleep(2) # Let the camera autofcous

try:
    print("rotating 1 full revolution clockwise")
    rotate_steps(steps=200, clockwise=True)
    sleep(1)
    # Take a picture
    picam2.capture_file("photo.jpg")
    print("rotating 1 full revolution counter-clockwise")
    rotate_steps(steps=200, clockwise=False)
    sleep(1)

    print("success!")

finally:
    dir_pin.close()
    step_pin.close()
    picam2.stop()
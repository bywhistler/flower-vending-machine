import RPi.GPIO as GPIO
import time
from config import RELAY_PINS, LOCK_OPEN_TIME

GPIO.setmode(GPIO.BCM)

for pin in RELAY_PINS.values():
    GPIO.setup(pin, GPIO.OUT)
    GPIO.output(pin, GPIO.HIGH)

def open_locker(box_id):
    pin = RELAY_PINS[box_id]
    GPIO.output(pin, GPIO.LOW)
    time.sleep(LOCK_OPEN_TIME)
    GPIO.output(pin, GPIO.HIGH)

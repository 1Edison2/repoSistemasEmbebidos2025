import RPi.GPIO as GPIO
import time

PIN_LED = 19

GPIO.setmode(GPIO.BCM)
GPIO.setup(PIN_LED, GPIO.OUT)

led = GPIO.PWM(PIN_LED, 100)
led.start(100)

while True:
	for i in  range(0, 100, 10):
		led.ChangeDutyCycle(i)
		time.sleep(0.1)

	time.sleep(1)

	for i in range(100, 0, -10):
		led.ChangeDutyCycle(i)
		time.sleep(0.1)

	time.sleep(1)

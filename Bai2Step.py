import RPi.GPIO as GPIO
import time

IN1, IN2, IN3, IN4 = 18, 23, 24, 25
PINS = [IN1, IN2, IN3, IN4]
STEPS_PER_REVOLUTION = 512

STEP_SEQUENCE = [
    [1,0,0,0], [1,1,0,0], [0,1,0,0], [0,1,1,0],
    [0,0,1,0], [0,0,1,1], [0,0,0,1], [1,0,0,1],
]

def setup():
    GPIO.setmode(GPIO.BCM)
    for pin in PINS:
        GPIO.setup(pin, GPIO.OUT)
        GPIO.output(pin, False)

def step_motor(steps, delay=0.001, direction=1):
    sequence = STEP_SEQUENCE if direction == 1 else list(reversed(STEP_SEQUENCE))
    for _ in range(steps):
        for step in sequence:
            for pin, val in zip(PINS, step):
                GPIO.output(pin, val)
            time.sleep(delay)

def rotate_degrees(degrees, delay=0.001):
    direction = 1 if degrees >= 0 else -1
    steps = int(abs(degrees) / 360 * STEPS_PER_REVOLUTION)
    print(f"Dang quay {degrees} do -> {steps} buoc ({'CW' if direction == 1 else 'CCW'})...")
    step_motor(steps, delay, direction)

def main():
    setup()
    try:
        while True:
            user_input = input("Nhap goc quay (-360 den 360), hoac q de thoat: ")
            if user_input.lower() == 'q':
                break
            degrees = float(user_input)
            if -360 <= degrees <= 360:
                rotate_degrees(degrees)
                print("Hoan thanh.")
            else:
                print("Loi: Vui long nhap trong khoang -360 den 360!")
    except KeyboardInterrupt:
        pass
    finally:
        GPIO.cleanup()

main()
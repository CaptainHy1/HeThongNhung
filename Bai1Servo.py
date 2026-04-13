import pigpio
import time

SERVO_PIN = 18

pi = pigpio.pi()

def set_angle(angle):
    pulse = 500 + (angle / 180.0) * 2000
    pi.set_servo_pulsewidth(SERVO_PIN, pulse)
    time.sleep(0.5)

def move_and_return(angle):
    set_angle(angle)
    time.sleep(0.5)
    set_angle(0)

try:
    while True:
        user_input = input("nhap goc 0-180 hoac q de thoat: ")
        if user_input.lower() == 'q':
            break
        angle = float(user_input)
        if 0 <= angle <= 180:
            move_and_return(angle)
except KeyboardInterrupt:
    pass
finally:
    pi.set_servo_pulsewidth(SERVO_PIN, 0)
    pi.stop()
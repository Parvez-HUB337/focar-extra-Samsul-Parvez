from machine import Pin, PWM
import time

led = Pin("LED", Pin.OUT)

left_pwm = PWM(Pin(2))
right_pwm = PWM(Pin(3))
left_dir1 = Pin(4, Pin.OUT)
left_dir2 = Pin(5, Pin.OUT)
right_dir1 = Pin(6, Pin.OUT)
right_dir2 = Pin(7, Pin.OUT)

left_pwm.freq(1000)
right_pwm.freq(1000)

def set_speed(duty=40000):
    left_pwm.duty_u16(duty)
    right_pwm.duty_u16(duty)

def move_forward(duration, speed=40000):
    set_speed(speed)
    left_dir1.value(1); left_dir2.value(0)
    right_dir1.value(1); right_dir2.value(0)
    time.sleep(duration)
    stop()

def turn_right(duration=0.45, speed=35000):
    set_speed(speed)
    left_dir1.value(1); left_dir2.value(0)
    right_dir1.value(0); right_dir2.value(1)
    time.sleep(duration)
    stop()

def stop():
    left_pwm.duty_u16(0)
    right_pwm.duty_u16(0)
    left_dir1.value(0); left_dir2.value(0)
    right_dir1.value(0); right_dir2.value(0)

def blink_led(times=3, delay=0.25):
    for _ in range(times):
        led.value(1)
        time.sleep(delay)
        led.value(0)
        time.sleep(delay)
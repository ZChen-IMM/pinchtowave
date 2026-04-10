import time
import board
import pwmio
import digitalio
from adafruit_circuitplayground import cp
from adafruit_motor import servo


#button

button = digitalio.DigitalInOut(board.A3)
button.direction = digitalio.Direction.INPUT
button.pull = digitalio.Pull.UP
#button.value is False when pinched (circuit closed)


#servo

pwm_left = pwmio.PWMOut(board.A1, duty_cycle=0, frequency=50)
pwm_right = pwmio.PWMOut(board.A2, duty_cycle=0, frequency=50)

servo_left = servo.Servo(pwm_left)
servo_right = servo.Servo(pwm_right)

#angles

REST_ANGLE_LEFT = 0
REST_ANGLE_RIGHT = 180   
WAVE_ANGLE_LEFT = 90
WAVE_ANGLE_RIGHT = 90

servo_left.angle = REST_ANGLE_LEFT
servo_right.angle = REST_ANGLE_RIGHT


COOLDOWN = 3.0   


#state

last_trigger_time = 0
was_pinched = False


def wave():
    print("Moved")
    cp.pixels.fill((80, 0, 0))

    #both hands move
    servo_left.angle = WAVE_ANGLE_LEFT
    servo_right.angle = WAVE_ANGLE_RIGHT
    time.sleep(1.5)

    #returns
    servo_left.angle = REST_ANGLE_LEFT
    servo_right.angle = REST_ANGLE_RIGHT
    time.sleep(0.5)

    #idle
    pwm_left.duty_cycle = 0
    pwm_right.duty_cycle = 0

    cp.pixels.fill((0, 0, 0))


cp.pixels.fill((0, 0, 80))   #blue = booting
time.sleep(0.3)
cp.pixels.fill((0, 80, 0))   #green = ready
time.sleep(0.3)
cp.pixels.fill((0, 0, 0))
print("Ready")


#main loop

while True:
    now = time.monotonic()
    pinched = not button.value    #false when open, true when pinched

    #detect pinch
    if pinched and not was_pinched:
        if now - last_trigger_time > COOLDOWN:
            last_trigger_time = now
            wave()

    was_pinched = pinched
    time.sleep(0.02)

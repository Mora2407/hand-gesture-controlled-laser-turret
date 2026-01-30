from lib.joystick import Joystick
from lib.mpu6050 import Accelerometer
from lib.servo import Servo
import time

SERVO_X = Servo(15, 180, 90)
SERVO_Y = Servo(14, 120, 0)
JOYSTICK = Joystick(26, 27)
ACCELEROMETER = Accelerometer(16, 17)

while True:
    """JOYSTICK.update()
    X = JOYSTICK.x
    Y = JOYSTICK.y

    TENGAH = 32767.5

    SERVO_X.write(SERVO_X.position - ((X - 32767.5) / 20000))
    SERVO_Y.write(SERVO_Y.position - ((Y - 32767.5) / 25000))"""
    
    ACCELEROMETER.update()

    SERVO_X.write(ACCELEROMETER.sudut_yaw)
    SERVO_Y.write(ACCELEROMETER.sudut_pitch)
    time.sleep(0.01)
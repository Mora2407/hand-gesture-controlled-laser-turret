from machine import Pin, PWM

class Servo:
    def __init__(self, pin_signal, MAX, def_pos):
        self.pin_signal = PWM(Pin(pin_signal))
        self.pin_signal.freq(50)
        self.MAX = MAX
        self.position = def_pos
        self.write(self.position)

    def write(self, position):
        self.position = max(0, min(position, self.MAX))
        duty = int((self.position / 180) * (8192 - 1638) + 1638)
        self.pin_signal.duty_u16(duty)
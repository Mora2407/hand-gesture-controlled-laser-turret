from machine import Pin, ADC

class Joystick:
    def __init__(self, pin_x, pin_y):
        self.pin_x = ADC(Pin(pin_x))
        self.pin_y = ADC(Pin(pin_y))
        self.update()

    def interpolasi(self, pos):
        if pos >= 30000 and pos <= 33500:
            return 32767.5
        result = ((pos - 500) * (65535)) / (65535 - 500)
        return max(0, min(result, 65535))

    def update(self):
        self.x = self.interpolasi(self.pin_x.read_u16())
        self.y = self.interpolasi(self.pin_y.read_u16())
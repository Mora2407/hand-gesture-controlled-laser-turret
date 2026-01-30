from machine import I2C, Pin
import time
import math

class Accelerometer:
    def __init__(self, pin_sda, pin_scl):
        self.i2c = I2C(0, sda=Pin(pin_sda), scl=Pin(pin_scl), freq=400000)
        self.i2c.writeto_mem(0x68, 0x6B, b'\x00')
        self.gyro_z_offset = 0
        self.sudut_yaw = 90.0
        self.last_time = time.ticks_ms()
        self.sudut_pitch = 1

        self.kalibrasi()
        time.sleep(1)

    def baca_raw(self, alamat):
        data = self.i2c.readfrom_mem(0x68, alamat, 2)
        nilai = (data[0] << 8) | data[1]
        return nilai - 65536 if nilai > 32767 else nilai
    
    def kalibrasi(self):
        print("Kalibrasi")
        for i in range(200):
            self.gyro_z_offset += self.baca_raw(0x47)
            time.sleep(0.01)
        self.gyro_z_offset /= 200
        print("Selesai")

    def update(self):
        current_time = time.ticks_ms()
        dt = (time.ticks_diff(current_time, self.last_time)) / 1000.0
        self.last_time = current_time

        acc_x = self.baca_raw(0x3B)
        acc_z = self.baca_raw(0x3F)
        gz = self.baca_raw(0x47)

        pitch_rad = math.atan2(acc_x, acc_z)
        self.sudut_pitch = math.degrees(pitch_rad)
        self.sudut_pitch = max(0, min(90, self.sudut_pitch))

        kecepatan_putar = (gz - self.gyro_z_offset * 1.5) / 131.0
        
        if abs(kecepatan_putar) > 0.5:
            self.sudut_yaw += kecepatan_putar * dt

        self.sudut_yaw = max(0, min(180, self.sudut_yaw))
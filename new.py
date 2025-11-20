import time
from adafruit_pca9685 import PCA9685
import board
import busio

i2c = busio.I2C(board.SCL, board.SDA)
pca = PCA9685(i2c)
pca.frequency = 50

def pulse_to_duty(pulse_us):
    duty_cycle = int((pulse_us / 20000.0) * 0xFFFF)
    return duty_cycle

print("Scanning all 16 channels for ESC reaction (beep/twitch).")

for ch in range(16):
    try:
        print(f"Testing channel {ch}")
        pca.channels[ch].duty_cycle = pulse_to_duty(1500)
        time.sleep(0.5)
        pca.channels[ch].duty_cycle = pulse_to_duty(1700)
        time.sleep(0.5)
        pca.channels[ch].duty_cycle = 0
        time.sleep(0.3)

    except Exception as e:
        print(f"Error on channel {ch}: {e}")

print("Scan finished.")

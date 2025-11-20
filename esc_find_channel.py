# esc_find_channel.py
import time
import busio
import board
from adafruit_pca9685 import PCA9685

def pulse_to_duty(pulse_us, freq=50):
    period_us = 1_000_000 / freq
    return int((pulse_us / period_us) * 65535)

i2c = busio.I2C(board.SCL, board.SDA)
addr = 0x41  # second PCA9685 chip

print("Opening PCA9685 at 0x41 …")
pca = PCA9685(i2c, address=addr)
pca.frequency = 50

print("\nTesting ALL 16 channels (0–15).")
print("Watch your ESC or motor. It will twitch/beep on the correct channel.\n")

for ch in range(16):
    print(f"Testing channel {ch} …")
    pca.channels[ch].duty_cycle = pulse_to_duty(1500)
    time.sleep(1.0)
    pca.channels[ch].duty_cycle = pulse_to_duty(1800)
    time.sleep(1.0)
    pca.channels[ch].duty_cycle = 0
    time.sleep(0.3)

print("Done.")

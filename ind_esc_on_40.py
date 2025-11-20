# find_esc_on_40.py
import time
import busio
import board
from adafruit_pca9685 import PCA9685

def pulse_to_duty(pulse_us, freq=50):
    period_us = 1_000_000 / freq
    return int((pulse_us / period_us) * 65535)

i2c = busio.I2C(board.SCL, board.SDA)
addr = 0x40  # steering PCA9685

pca = PCA9685(i2c, address=addr)
pca.frequency = 50

print("\nSearching 0x40 channels (0–15) for ESC…")
print("Your steering is on channel 0, so ignore that.\n")

for ch in range(16):
    print(f"Testing channel {ch} …")
    try:
        pca.channels[ch].duty_cycle = pulse_to_duty(1500)
        time.sleep(1)
        pca.channels[ch].duty_cycle = pulse_to_duty(1800)
        time.sleep(1)
        pca.channels[ch].duty_cycle = 0
        time.sleep(0.3)
    except Exception as e:
        print("Error on ch", ch, e)

print("Done.")


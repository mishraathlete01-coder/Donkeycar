# esc_test.py
import time
import busio
import board
from adafruit_pca9685 import PCA9685

# Helper: convert pulse_us (1000..2000) to 16-bit duty (0..65535) for frequency 50Hz.
def pulse_to_duty(pulse_us, freq=50):
    period_us = 1_000_000 / freq  # 20000 us for 50Hz
    duty = int((pulse_us / period_us) * 65535)
    return max(0, min(65535, duty))

addresses = [0x40, 0x41]  # try both PCA9685 chips
channel = 0  # your ESC is on channel 0
freq = 50

i2c = busio.I2C(board.SCL, board.SDA)

for addr in addresses:
    print("\n--- Testing address 0x{:02x} ---".format(addr))
    try:
        pca = PCA9685(i2c, address=addr)
        pca.frequency = freq
    except Exception as e:
        print("Couldn't open PCA9685 at 0x{:02x}: {}".format(addr, e))
        continue

    try:
        print("Sending neutral (1500us) for 3s")
        pca.channels[channel].duty_cycle = pulse_to_duty(1500, freq)
        time.sleep(3)

        print("Sweep: 1200 -> 1800 in steps (slow, 3s total). Watch motor.")
        for pu in range(1200, 1801, 100):
            print(" -> {}us".format(pu))
            pca.channels[channel].duty_cycle = pulse_to_duty(pu, freq)
            time.sleep(0.4)

        print("Back to neutral for 2s")
        pca.channels[channel].duty_cycle = pulse_to_duty(1500, freq)
        time.sleep(2)

        print("Stopping output (0).")
        pca.channels[channel].duty_cycle = 0
        pca.deinit()
        print("Done testing 0x{:02x}.".format(addr))
    except KeyboardInterrupt:
        pca.channels[channel].duty_cycle = 0
        pca.deinit()
        raise
    except Exception as e:
        print("Error during test on 0x{:02x}: {}".format(addr, e))
        try:
            pca.deinit()
        except:
            pass

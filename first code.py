import random
import time

delays = [1, 3, 5]

c=random.choice(delays)

print("Connecting to server...")

time.sleep(c)

print(f"Connected after {c} seconds!")
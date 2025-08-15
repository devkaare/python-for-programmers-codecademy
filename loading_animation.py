import sys
import time

base_text = "Loading..."

print(base_text, end="")
sys.stdout.flush()

while True:
    for frame in "|/-\\":
        print("\r" + base_text + " " + frame, end="")

        time.sleep(0.5)

# print()


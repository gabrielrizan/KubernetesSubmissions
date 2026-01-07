import time
import random
import string
import datetime

chars = string.ascii_letters + string.digits
random_string = ''.join(random.choice(chars) for _ in range(10))

print(f"Application started. ID: {random_string}")

while True:
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{current_time}] Output: {random_string}", flush=True)
    time.sleep(5)
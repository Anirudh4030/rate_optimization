import time
import requests
from rate_limiting import LIMIT

request_times = []

MAX_REQUESTS = 10
WINDOW = 60  

delay = WINDOW / MAX_REQUESTS  

for i in range(MAX_REQUESTS):
    print("Request sent")
    time.sleep(delay)
print("All requests sent within rate limit.")
def is_allowed():
    current_time = time.time()
    while request_times and current_time - request_times[0] > WINDOW:
        request_times.pop(0)
    if len(request_times) < LIMIT:
        request_times.append(current_time)
        return True
    else:
        return False
for i in range(5):
    if is_allowed():
        print("Request allowed")
    else:
        print("Rate limit exceeded")
    time.sleep(2)
import requests
import random
import time

URL = "http://127.0.0.1:5000/data"

while True:
    data = {
        "temperature": round(random.uniform(20, 30), 2),
        "humidity": round(random.uniform(40, 70), 2)
    }

    requests.post(URL, json=data)
    print("Sent:", data)
    time.sleep(5)


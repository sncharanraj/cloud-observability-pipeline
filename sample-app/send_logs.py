import time
import requests
import random

API_URL = "http://localhost:8000/logs"

services = ["auth-service", "payment-service", "upload-service"]
levels = ["INFO", "WARN", "ERROR", "DEBUG"]
messages = [
    "User logged in",
    "Payment processed",
    "File uploaded",
    "Invalid token",
    "Database timeout",
    "Cache miss",
    "Retrying request"
]

while True:
    log = {
        "service": random.choice(services),
        "level": random.choice(levels),
        "message": random.choice(messages)
    }

    try:
        res = requests.post(API_URL, json=log)
        print("Sent log:", log, "Status:", res.status_code)
    except Exception as e:
        print("Failed to send log:", e)

    time.sleep(3)


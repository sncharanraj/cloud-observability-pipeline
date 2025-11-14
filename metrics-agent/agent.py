import psutil
import time
import requests
import socket

API_URL = "http://localhost:8000/metrics"

while True:
    # Basic system metrics
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent
    net = psutil.net_io_counters()

    payload = {
        "hostname": socket.gethostname(),
        "cpu": cpu,
        "memory": memory,
        "disk": disk,
        "network_in": net.bytes_recv,
        "network_out": net.bytes_sent
    }

    try:
        res = requests.post(API_URL, json=payload, timeout=3)
        print("Sent metrics:", payload, "Status:", res.status_code)
    except Exception as e:
        print("Failed to send metrics:", e)

    time.sleep(5) 

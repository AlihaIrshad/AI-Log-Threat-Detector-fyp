import pandas as pd
import random
from datetime import datetime, timedelta

log_data = []
start_time = datetime.now()

ips = ["192.168.1.50", "10.0.0.12", "172.16.254.1", "198.51.100.42", "203.0.113.5"]
methods = ["GET", "POST"]

for i in range(100):
    timestamp = start_time + timedelta(seconds=i * random.randint(1, 30))
    ip = random.choice(ips)
    method = random.choice(methods)
    
    # Simulate brute-force pattern for specific IP
    if ip == "198.51.100.42" and random.random() > 0.3:
        status_code = 401
        failed_attempts = random.randint(5, 15)
    else:
        status_code = random.choice([200, 200, 404])
        failed_attempts = random.choice([0, 1, 0, 2])

    log_data.append([timestamp, ip, method, status_code, failed_attempts])

df = pd.DataFrame(log_data, columns=["Timestamp", "IP_Address", "Method", "Status_Code", "Failed_Attempts"])
df.to_csv("server_logs.csv", index=False)
print("Generated server_logs.csv successfully.")

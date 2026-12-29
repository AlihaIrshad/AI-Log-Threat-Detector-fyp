import pandas as pd
import random
from datetime import datetime, timedelta

# 1. Khali list banana data store karne ke liye
log_data = []
start_time = datetime.now()

# 2. Kuch fake IP addresses aur Request types define karna
ips = ["192.168.1.50", "10.0.0.12", "172.16.254.1", "198.51.100.42", "203.0.113.5"]
methods = ["GET", "POST"]

print("Generating cybersecurity logs...")

# 3. 100 fake server logs banana loop ke zariye
for i in range(100):
    timestamp = start_time + timedelta(seconds=i * random.randint(1, 30))
    ip = random.choice(ips)
    method = random.choice(methods)
    
    # Normal behavior vs Suspicious behavior (Brute Force Attack)
    if ip == "198.51.100.42" and random.random() > 0.3:
        status_code = 401  # Unauthorized access code
        failed_attempts = random.randint(5, 15)  # Boht zyada failed login attempts
    else:
        status_code = random.choice([200, 200, 200, 404]) # Zyada tar normal codes
        failed_attempts = random.choice([0, 0, 0, 1]) # Kam failed attempts

    # Data ko list mein add karna
    log_data.append([timestamp, ip, method, status_code, failed_attempts])

# 4. Data ko Excel/CSV file mein save karna
df = pd.DataFrame(log_data, columns=["Timestamp", "IP_Address", "Method", "Status_Code", "Failed_Attempts"])
df.to_csv("server_logs.csv", index=False)

print("Success! 'server_logs.csv' file ban gayi hai.")
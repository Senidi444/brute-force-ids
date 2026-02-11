import time
import random

log_file="login.log"
normal_ips=["192.168.1.10", "192.168.1.20", ]
malicious_ip ="10.0.0.50"

with open (log_file,"a") as file:   
    for i in range(30):
        if random.random() < 0.7:
            ip = malicious_ip
        else:
            ip = random.choice(normal_ips)
        
        status = "FAILED"
        log_entry = f"{ip} - Login {status}\n"
        file.write(log_entry)
        time.sleep(1)

print("Attack simulation complete")
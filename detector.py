from collections import defaultdict

log_file = "login.log"
threshold = 5
failed_attempts = defaultdict(int)

#reading log file ad count failed attempts for each IP
with open(log_file,"r") as file:
    for line in file:
        if "FAILED" in line:
            ip = line.split(" - ")[0]
            failed_attempts[ip] +=1

print("SUSPICIOUS IPS DETECTED: ")

#open alerts file and store suspicious IPs
with open ("alerts.log", "w",) as alert_file:
            for ip, count in failed_attempts.items():
                if count >= threshold:

                    #assigning severity levels
                    if count >= 15:
                        severity = "HIGH"
                    elif count >= 10:
                        severity = "MEDIUM"
                    else:
                        severity = "LOW"
   
                    output = f"{ip} -> {count} failed attempts | severity: {severity}"

                    print(output)
                    alert_file.write(output + "\n")

print ("\nDetecction complete. Alerts saved to alerts.log\n")
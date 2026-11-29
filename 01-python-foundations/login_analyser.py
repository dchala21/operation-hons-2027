logs = [
    {"ip": "192.168.1.10", "status": "success"},
    {"ip": "192.168.1.20", "status": "failed"},
    {"ip": "192.168.1.20", "status": "failed"},
    {"ip": "192.168.1.30", "status": "success"},
    {"ip": "192.168.1.20", "status": "failed"},
    {"ip": "192.168.1.40", "status": "failed"},
    {"ip": "192.168.1.40", "status": "success"}
]

total_attempts = len(logs)
failure_rate = 0.0
threshold = 3

def calculate_failure_rate(failed, total):
   return (failed / total) * 100 if total > 0 else 0.0

def count_attempts(logs):
    successful_attempts = 0
    failed_attempts = 0

    for log in logs:
        if log["status"] == "failed":
            failed_attempts += 1
        elif log["status"] == "success":
            successful_attempts += 1

    return successful_attempts, failed_attempts

def count_failed_ips(logs):
    failed_ips = {}
    for log in logs:
        if log["status"] == "failed":
            if log["ip"] in failed_ips:
                failed_ips[log["ip"]] += 1
            else:
                failed_ips[log["ip"]] = 1

    return failed_ips

def detect_suspicious_ips(failed_ips, threshold=3):
    suspicious_ips=[]
    for ip, attempts in failed_ips.items():
        if attempts >=threshold:
            suspicious_ips.append(ip)

    return suspicious_ips

successful_attempts, failed_attempts = count_attempts(logs)
failure_rate = calculate_failure_rate(failed_attempts, total_attempts)
failed_ips = count_failed_ips(logs)
suspicious_ips = detect_suspicious_ips(failed_ips, threshold)

print(f"Total login attempts: {total_attempts}")
print(f"Successful login attempts: {successful_attempts}")
print(f"Failed login attempts: {failed_attempts}")
print(f"Failure rate: {failure_rate:.2f}%")
print(f"Failed IP addresses: {failed_ips}")
print("\nSecurity alerts:")

for ip in suspicious_ips:
    print(f"[ALERT] Suspicious IP: {ip} has {failed_ips[ip]} failed attempts")



filename = "04-security-log-analysis/auth.log"

# logs = []

# with open(filename, "r") as file:
#     for line in file:
#         parts = line.split()
#         log = {
#             "date" : parts[0],
#             "time" : parts[1],
#             "ip" : parts[2],
#             "status" : parts[3]
#         }
#         logs.append(log)
#         # print(log)

# print(len(logs))
# print(logs[0])
# print(logs[len(logs)-1])


def parse_logs(filename):
    logs = []
    valid_statuses = ["FAILED" , "SUCCESS"]

    with open(filename, "r") as file:
        for line in file:
            parts = line.split()

            if len(parts) != 4:
                print("[WARNING] Invalid log entry")
                continue

            if parts[-1] not in valid_statuses:
                print("[WARNING] Invalid login status")
                continue
            
            log = {
                "date" : parts[0],
                "time" : parts[1],
                "ip" : parts[2],
                "status" : parts[3]
            }
            logs.append(log)

    return logs

def count_attempts(logs):
    successful = 0
    failed = 0

    for log in logs:
        if log["status"] == "SUCCESS":
            successful += 1
        elif log["status"] == "FAILED":
            failed += 1

    return (successful , failed)

def calculate_failure_rate(failed, total):
    if total == 0:
        return 0
    else:
        failure_rate = (failed/total) * 100

    return failure_rate

def count_failed_ips(logs):
    failed_ips = {}

    for log in logs:
        if log["status"] == "FAILED":
            ip = log["ip"]
            failed_ips[ip] = failed_ips.get(ip, 0) + 1

    return failed_ips

def detect_suspicious_ips(failed_ips, threshold=3):
    suspicious_ips = []

    for ip, attempts in failed_ips.items():
        if attempts >= threshold:
            suspicious_ips.append(ip)

    return suspicious_ips

def generate_report(logs):
    successful_attempts,failed_attempts =count_attempts(logs)
    total_attempts = successful_attempts + failed_attempts

    failed_ip_attempts = count_failed_ips(logs)
    sus_attempts = detect_suspicious_ips(failed_ip_attempts)

    print("========== SECURITY REPORT ==========")
    print(f"Total valid attempts : {total_attempts}")
    print(f"Successful attempts : {successful_attempts}")
    print(f"Failed attempts : {failed_attempts}")
    print(f"Failure rate : {calculate_failure_rate(failed_attempts, total_attempts):.2f}")

    print(f"Suspicious IP addresses: {len(sus_attempts)}")

    for sus_attempt in sus_attempts:       
        print(f"[ALERT] {sus_attempt}- {failed_ip_attempts[sus_attempt]}")
    print("=====================================")

logs = parse_logs(filename)

generate_report(logs)
# successful_attempts,failed_attempts =count_attempts(logs)

# failed_ip_attempts = count_failed_ips(logs)

# sus_attempts = detect_suspicious_ips(failed_ip_attempts)

# print("Total valid attempts: " , successful_attempts + failed_attempts)
# print("Successful attempts: " , successful_attempts )
# print("Failed attempts: " , failed_attempts)
# print("Failure rate: " , calculate_failure_rate(failed_attempts, failed_attempts + successful_attempts))
# print(failed_ip_attempts)
# print(sus_attempts)


# print(calculate_failure_rate(0, 0))
# print(detect_suspicious_ips(failed_ip_attempts, 2))
# print(detect_suspicious_ips(failed_ip_attempts, 5))
# print(count_attempts([]))
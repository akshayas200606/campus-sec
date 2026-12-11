import re

fails = {}                      # source IP -> failed logins
for line in open("auth_sample.log"):
    m = re.search(r"(\d\d:\d\d:\d\d).*(Failed|Accepted) password for (\S+) from (\S+)", line)
    if not m:
        continue
    time, result, user, ip = m.groups()
    if result == "Failed":
        fails[ip] = fails.get(ip, 0) + 1
    elif fails.get(ip, 0) >= 5:
        print(f"ALERT {time}: {ip} logged in as {user} after {fails[ip]} failures")

for ip, n in fails.items():
    print(f"{ip}: {n} failed logins")

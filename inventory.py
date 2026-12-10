import json
import csv
import sys

def load_servers():
    try:
        with open("servers.json") as f:
            servers = json.load(f)
        return servers
    except FileNotFoundError:
        print("Error: servers.json not found.")
        sys.exit(1)


#TASK 1 AND 2
def count_status(servers):
    server_running = 0
    server_stopped = 0

    for server in servers:
        if server['status'] == 'running':
            server_running = server_running + 1
        else:
            server_stopped = server_stopped + 1

    print(f"Servers: {len(servers)}")
    print(f"Running: {server_running}")
    print(f"Stopped: {server_stopped}")


#TASK 3
def find_missing_owner(servers):
    missing_owner = []

    for server in servers:
        if 'owner' not in server['tags']:
            missing_owner.append(server['name'])

    print("Missing owner tag:", ", ".join(missing_owner))


#TASK 4
def find_high_cpu(servers):
    high_cpu = []
    high_cpu_servers = []

    for server in servers:
        if server['cpu'] >= 80:
            high_cpu.append(server['name'])
            high_cpu_servers.append(server)

    print("High CPU (80%+):", ", ".join(high_cpu))
    return high_cpu_servers


#TASK 5
def save_report(high_cpu_servers):
    with open("report.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "env", "status", "cpu"])
        for server in high_cpu_servers:
            writer.writerow([server['name'], server['env'], server['status'], server['cpu']])

    print("Report saved to report.csv")


servers = load_servers()
count_status(servers)
find_missing_owner(servers)
high_cpu_servers = find_high_cpu(servers)
save_report(high_cpu_servers)
import json

def load_servers():
    try:
        with open("servers.json") as f:
            servers = json.load(f)
        return servers
    except FileNotFoundError:
        print("error, json not found")
        return []


servers = load_servers()

#TASK 1 AND 2
print(f'Servers',len(servers))

server_running = 0
server_stopped = 0

for server in servers:
    if server['status'] == 'running':
        server_running = server_running + 1
    else:
        server_stopped = server_stopped + 1

print(f"Running: {server_running}")
print(f"Stopped: {server_stopped}")

#TASK 3
for server in servers:
    if 'owner' not in server['tags']:
        print(f'Missing owner tag:',server['name'])
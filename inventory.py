import json

try:
    with open("servers.json") as f:
        servers = json.load(f)
        print(servers)
except FileNotFoundError:
    print("error, json not found")



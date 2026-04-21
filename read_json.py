import json

with open("config.json", "r") as f:
    data = json.load(f)

print("Server:", data["server"])
print("IP:", data["ip"])
print("Port:", data["port"])

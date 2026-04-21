import yaml
from collections import defaultdict

# Load YAML
with open("servers.yaml") as f:
    data = yaml.safe_load(f)

servers = data["servers"]

# Group by role
groups = defaultdict(list)

for server in servers:
    groups[server["role"]].append(server)

# Generate nginx upstream config
output = ""

for role, servers in groups.items():
    output += f"upstream {role}_backend {{\n"

    for s in servers:
        output += f"    server {s['ip']}:80;  # {s['name']}\n"

    output += "}\n\n"

# Save file
with open("upstream.conf", "w") as f:
    f.write(output)

print("nginx upstream.conf generated!")

# reload nginx
import subprocess

subprocess.run(["nginx", "-s", "reload"])

print("nginx reloaded!")

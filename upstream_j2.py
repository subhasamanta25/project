import yaml
from collections import defaultdict
from jinja2 import Template

with open("servers.yaml") as f:
    data = yaml.safe_load(f)

groups = defaultdict(list)

for s in data["servers"]:
    groups[s["role"]].append(s)

template = Template(open("upstream.j2").read())

output = template.render(groups=groups)

with open("upstream.conf", "w") as f:
    f.write(output)

print("Generated with Jinja2!")

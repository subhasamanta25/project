from jinja2 import Template

template = open("nginx.conf.j2").read()

t = Template(template)

output = t.render(port=80, server_name="example.com", backend="127.0.0.1:5000")

with open("nginx.conf", "w") as f:
    f.write(output)

print("nginx.conf created!")

# reload nginx
import subprocess

subprocess.run(["nginx", "-s", "reload"])

print("nginx reloaded!")

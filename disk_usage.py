import subprocess

result = subprocess.run(["df", "-h"], capture_output=True, text=True)

lines = result.stdout.splitlines()

for line in lines[1:]:
    parts = line.split()
    if len(parts) >= 6:
        filesystem = parts[0]
        size = parts[1]
        used = parts[2]
        available = parts[3]
        mount = parts[5]

        print(
            f"{filesystem} | Size: {size} | Used: {used} | Available: {available} | Mounted on: {mount}"
        )

import os
import json
from pathlib import Path

TARGET = Path("/var")
OUTPUT = "var_disk_report.json"


def get_folder_size(folder):
    total = 0

    for root, dirs, files in os.walk(folder, followlinks=False):
        for file in files:
            full_path = os.path.join(root, file)

            try:
                if not os.path.islink(full_path):
                    total += os.path.getsize(full_path)
            except (PermissionError, FileNotFoundError, OSError):
                pass

    return total


report = []

for item in TARGET.iterdir():
    try:
        if item.is_dir() and not item.is_symlink():
            size = get_folder_size(item)

            report.append(
                {"folder": str(item), "size_mb": round(size / (1024 * 1024), 2)}
            )
    except Exception:
        pass


# sort largest first
report = sorted(report, key=lambda x: x["size_mb"], reverse=True)

# save JSON
with open(OUTPUT, "w") as f:
    json.dump(report, f, indent=4)

print(f"Report saved to {OUTPUT}")

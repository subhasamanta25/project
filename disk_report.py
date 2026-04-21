import os
import json


def get_folder_sizes(path):
    result = {}

    for root, dirs, files in os.walk(path):
        total_size = 0
        for f in files:
            fp = os.path.join(root, f)
            if os.path.exists(fp):
                total_size += os.path.getsize(fp)
        result[root] = total_size

    return dict(sorted(result.items(), key=lambda x: x[1], reverse=True))


def save_report(data, output="report.json"):
    with open(output, "w") as f:
        json.dump(data, f, indent=4)

import os

folder = "/var/log"  # change path if needed

for file in os.listdir(folder):
    full_path = os.path.join(folder, file)

    if os.path.isfile(full_path) and file.endswith(".log"):
        size = os.path.getsize(full_path)
        print(f"{file} -> {size / 1024:.2f} KB")

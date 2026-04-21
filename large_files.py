import os

folder = "/home/subha"
limit = 100 * 1024 * 1024  # 100 MB

for root, dirs, files in os.walk(folder, followlinks=False):
    for file in files:
        full_path = os.path.join(root, file)

        try:
            # skip symlink files
            if os.path.islink(full_path):
                continue

            size = os.path.getsize(full_path)

            if size > limit:
                print(f"{full_path} -> {size / (1024*1024):.2f} MB")

        except (PermissionError, OSError):
            pass

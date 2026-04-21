import os
import json
import tempfile
from unittest.mock import patch
import psutil

from disk_report import get_folder_sizes, save_report


def test_empty_directory():
    with tempfile.TemporaryDirectory() as tmpdir:
        result = get_folder_sizes(tmpdir)
        assert result[tmpdir] == 0


def test_file_creation():
    with tempfile.TemporaryDirectory() as tmpdir:
        file_path = os.path.join(tmpdir, "file.txt")
        with open(file_path, "w") as f:
            f.write("hello")

        result = get_folder_sizes(tmpdir)
        assert result[tmpdir] > 0


def test_multiple_files():
    with tempfile.TemporaryDirectory() as tmpdir:
        for i in range(3):
            with open(os.path.join(tmpdir, f"f{i}.txt"), "w") as f:
                f.write("data")

        result = get_folder_sizes(tmpdir)
        assert result[tmpdir] > 0


def test_save_report():
    data = {"a": 100}
    save_report(data, "test.json")

    with open("test.json") as f:
        loaded = json.load(f)

    assert loaded == data
    os.remove("test.json")


# ✅ STEP 2: MOCK psutil
@patch("psutil.disk_usage")
def test_psutil_mock(mock_disk):
    mock_disk.return_value.total = 1000
    mock_disk.return_value.used = 400
    mock_disk.return_value.free = 600

    usage = psutil.disk_usage("/")

    assert usage.used == 400

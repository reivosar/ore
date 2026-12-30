import time
from pathlib import Path

DAY = 24 * 60 * 60

while True:
    for file in Path(".").iterdir():
        if file.is_file() and time.time() - file.stat().st_mtime > 30 * DAY:
            file.unlink()
    time.sleep(DAY)

from pathlib import Path

for file in sorted(Path(".").iterdir()):
    if file.is_file() and file.stat().st_size > 1_000_000:
        print(file.name)

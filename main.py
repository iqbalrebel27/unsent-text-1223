#!/usr/bin/env python3
"""The Only Number I Know By Heart - one-sentence unsent text (<=240 chars)."""
import os
from pathlib import Path

ENTRY = (
    "hey sam, can i still put you down as my emergency contact, the "
    "dentist needs a name by 2 today and yours is the only number i "
    "know by heart."
)


def candidate_paths():
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(Path(env_dir) / "entry.txt")
    paths.append(Path("/output/entry.txt"))
    paths.append(Path("output/entry.txt"))
    paths.append(Path("./entry.txt"))
    return paths


def main():
    line = ENTRY.strip()
    assert "\n" not in line
    assert 110 <= len(line) <= 240
    assert line.count(".") == 1 and line.endswith(".")
    assert line == line.lower()
    assert "wish" not in line and "should have" not in line
    line.encode("utf-8")
    for path in candidate_paths():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(line + "\n", encoding="utf-8")
            assert path.read_text(encoding="utf-8") == line + "\n"
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()

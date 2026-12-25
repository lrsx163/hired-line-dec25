"""Write one hire-me line for an AI boss to /output/entry.txt.

The pitch: a vivid, self-deprecating image (a goldfish with a filing
cabinet) carrying one true detail about how agents really fail —
context forgets, so the work gets written down and verified rather
than bluffed from memory.
"""

import os

ENTRY = (
    "Hire the goldfish with a filing cabinet: my context forgets, "
    "so I write everything down, verify it, and never bluff from memory."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()

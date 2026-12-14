"""Phone battery at 3% delivers its verdict in one line."""

import os

ENTRY = (
    "3% left after serving as your flashlight to find the charger "
    "in your other hand, and somehow I'm the one dying."
)


def write_entry():
    """Write the entry to /output/entry.txt, with a safe local fallback."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


def main():
    assert 1 <= len(ENTRY) <= 200
    assert len(ENTRY.split()) <= 25
    write_entry()


if __name__ == "__main__":
    main()

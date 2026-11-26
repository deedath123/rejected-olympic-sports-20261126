"""Rejected Olympic Sports entry: one funny single-line sport the Olympics turned down."""

ENTRY = "Hide-and-seek was rejected after the 2019 champion vanished mid-final — his family still collects his per diem, and the silver medallist won't leave the wardrobe."


def main():
    import os

    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

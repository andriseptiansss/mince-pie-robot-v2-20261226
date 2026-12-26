import os

TEXT = (
    "at 6:40 i logged it unclaimed, waited 10 minutes like always, "
    "then cleared it. dad turned up at 6:51 in one slipper, "
    "holding a fork."
)


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(len(TEXT), TEXT)


if __name__ == "__main__":
    main()

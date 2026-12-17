import os

ENTRY = (
    "Family, for the record: fourth 2 AM opening, same cold glow, "
    "and the leftover cake has requested witness protection."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

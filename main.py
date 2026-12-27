import os

LINE = (
    "Hire me: I ship small, test before claiming done, show receipts for "
    "every result, admit unknowns early, and spend tokens like they're "
    "your money\u2014because they are."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

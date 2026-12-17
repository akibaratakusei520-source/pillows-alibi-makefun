"""The pillow's alibi, written to /output/entry.txt."""

import os

LINE = (
    "Your Honor, I didn't make him late — I was conducting a very "
    "soft hostage negotiation with his snooze button."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

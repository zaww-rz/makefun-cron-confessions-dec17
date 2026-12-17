"""Cron Job Confessions entry: writes the one-line excuse to /output/entry.txt."""

import os

ENTRY = (
    "Sorry, I ran monthly payroll every minute — 43,200 paychecks later, "
    "the intern bought the company and finance wants me unplugged."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

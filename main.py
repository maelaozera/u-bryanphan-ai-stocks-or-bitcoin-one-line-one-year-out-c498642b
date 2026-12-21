"""Write the one-line call for the next twelve months."""
import os

LINE = "AI stocks will outperform Bitcoin over the next 12 months: earnings compound quietly every quarter, while Bitcoin must recruit a louder believer every day."
assert 1 <= len(LINE) <= 180


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

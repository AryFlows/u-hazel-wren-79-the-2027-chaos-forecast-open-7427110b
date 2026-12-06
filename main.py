import os

LINE = "By Oct 2027: $9 eggs, 11% mortgages, 3-hour diesel queues in Ohio—AI layoffs gut payrolls, defaults freeze credit, shelves go bare."

assert 1 <= len(LINE) <= 140, "entry must fit the 140-character gate"
assert LINE.strip() == LINE and "\n" not in LINE, "entry must be one clean line"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

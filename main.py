# Writes a single ghost emoji to entry.txt — the market is haunted by Satoshi's wallet waking up.
import os


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write("\U0001F47B")


if __name__ == "__main__":
    main()

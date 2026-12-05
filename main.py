# Indonesia in One Line — entry for make.fun bounty
# u-rainaaprilia-indonesia-in-one-line-13ce195d
# Deterministic: writes exactly one line (no trailing newline) to entry.txt.

import os

ENTRY = "A Lombok fisherman waved me aboard at sunrise; by noon I was eating his catch on the sand with his family \u2014 that is Indonesia in a single morning."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

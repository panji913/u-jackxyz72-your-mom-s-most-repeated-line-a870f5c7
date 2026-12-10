#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — one line, the sentence mom repeats
ten thousand times, word for word the way she says it at the dinner table."""

import os

LINE = "Put that phone down and eat — the rice is getting cold, and I didn't stand over a hot stove all afternoon for you to stare at a screen!"

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()

"""Late Again: The One-Line Excuse-Off — make.fun entry (v2).
"""

import os

LINE = (
    "Sorry I'm late — I arrived early and sat outside rehearsing "
    "this excuse until it became true."
)


def check(line: str) -> str:
    assert 1 <= len(line) <= 140, f"line is {len(line)} characters"
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(check(LINE))


if __name__ == "__main__":
    main()

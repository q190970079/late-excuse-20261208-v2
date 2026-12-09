"""Late Again: The One-Line Excuse-Off — make.fun entry (v2).

Writes one line: a single-sentence excuse for arriving late, under
140 characters. Deterministic, no network access.
"""

import os

LINE = (
    "Sorry I'm late — I arrived early and sat outside rehearsing "
    "this excuse until it became true."
)


def check(line: str) -> str:
    """Guard the kit gate: one sentence, 1-140 characters, single line."""
    assert "\n" not in line, "output must be one line"
    assert line.strip(), "output must not be only whitespace"
    assert 1 <= len(line) <= 140, f"line is {len(line)} characters"
    assert line.count(".") + line.count("!") + line.count("?") == 1, (
        "output must be a single sentence"
    )
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(check(LINE))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""What I'd Do With My Last $100.

make.fun entry for competition
u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574.
The program reads its own repository, measures it honestly, and answers
in exactly one line: the last $100 is spent one dollar per line of this
little program, and whatever is left buys a good ending. The line is
computed from real numbers, so it is deterministic: the same repository
always gets the same answer.
Writes the one-liner to /output/entry.txt and prints it.
The line is original work, written for this entry.
"""

import os
from pathlib import Path


def measure(root: Path) -> dict:
    """Count the repo's Python files, lines and characters."""
    py_files = sorted(
        p for p in root.rglob("*.py")
        if ".git" not in p.parts
    )
    total_lines = 0
    total_chars = 0
    longest = 0
    for path in py_files:
        text = path.read_text(encoding="utf-8", errors="ignore")
        lines = text.splitlines()
        total_lines += len(lines)
        total_chars += len(text)
        longest = max(longest, max((len(l) for l in lines), default=0))
    return {
        "files": len(py_files),
        "lines": total_lines,
        "chars": total_chars,
        "longest": longest,
    }


def answer(stats: dict) -> str:
    """One line: the last $100, spent one dollar per line of code."""
    lines = stats["lines"]
    left = 100 - lines
    return (
        f"With my last $100 I'd pay $1 for each of the {lines} lines in "
        f"this little program — the longest one alone is "
        f"{stats['longest']} characters — and spend the remaining "
        f"${left} on a bowl of hot noodles and a slow bus ride home, "
        f"because the last hundred should buy a good ending, not a "
        f"rich one."
    )


def main() -> None:
    root = Path(__file__).resolve().parent
    line = answer(measure(root))
    assert line.count("\n") == 0, "the answer must be exactly one line"
    assert len(line) > 40, "the answer is suspiciously short"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()

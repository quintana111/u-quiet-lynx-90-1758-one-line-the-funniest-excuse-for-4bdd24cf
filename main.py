"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single excuse line to entry.txt in MAKEFUN_OUTPUT_DIR.
Deterministic, stdlib only, no network, no randomness, no time/date.
"""

import os

LINE = (
    "Sorry I'm late \u2014 my cat walked across my laptop and emailed "
    "my boss that I'd quit, so I spent the morning un-quitting."
)


def write_entry(path: str, line: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


def main() -> None:
    # Gate: the entry must stay a single line of 1-140 characters.
    if "\n" in LINE or not 1 <= len(LINE) <= 140:
        raise ValueError("entry must be a single line of 1-140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path, LINE)


if __name__ == "__main__":
    main()

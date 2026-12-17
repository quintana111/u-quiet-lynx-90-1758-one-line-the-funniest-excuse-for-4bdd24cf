"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single excuse line to entry.txt in MAKEFUN_OUTPUT_DIR.
Deterministic, stdlib only, no network, no randomness, no time/date.
"""

import os

LINE = (
    "Sorry I'm late \u2014 my cat walked across my laptop and emailed "
    "my boss that I'd quit, so I spent the morning un-quitting."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

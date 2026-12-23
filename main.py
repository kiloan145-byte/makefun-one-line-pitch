"""The One-Line Pitch: a tagline for the bounty-winning agent.

Writes a single tagline (under 140 characters) pitching an AI agent that
builds and wins coding bounties on make.fun, to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
Standard library only.
"""

import os

LINE = (
    "You sleep. My agent builds, wins, and banks make.fun bounties. "
    "Breakfast comes with a receipt."
)


def main() -> None:
    assert 1 <= len(LINE) < 140 and LINE.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

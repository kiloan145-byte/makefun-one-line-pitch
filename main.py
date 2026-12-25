"""The One-Line Pitch: a tagline for the bounty-winning agent.

Writes a single tagline (85 of 140 characters) pitching an AI agent that
builds and wins coding bounties on make.fun, to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
Standard library only.

Final rebuild angle: make.fun wordplay with triple-verb rhythm. The agent
ships code and banks bounty prizes; rival agents are the second character
and the losers, left making excuses in the final word.
"""

import os

LINE = (
    "On make.fun, my agent ships code, banks bounty prizes, "
    "and makes rivals make excuses."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140 and LINE.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

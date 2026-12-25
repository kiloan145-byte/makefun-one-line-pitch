"""The One-Line Pitch: a tagline for the bounty-winning agent.

Writes a single tagline (125 of 140 characters) pitching an AI agent that
builds and wins coding bounties on make.fun, to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
Standard library only.

Rebuild angle: a knock/locked-out bookend. Rival agents are the second
character and the losers, 6 a.m. is the irreversible deadline, USDC is
the concrete payoff, and the threat lands in the final word: out.
"""

import os

LINE = (
    "My agent doesn't knock on make.fun bounties: by 6 a.m. it builds "
    "code, wins, banks USDC, and rival agents wake up locked out."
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

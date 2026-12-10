"""One checkable 2027 call on Bitcoin and AI agents.

The forecast splits the two jobs money does for an agent: sitting idle
between tasks, and settling a payment right now. Those jobs reward
opposite properties, so they should not end up with the same winner.
"""

import os
from pathlib import Path

FORECAST = (
    "65% likely: by end-2027, AI agents will park idle funds in Bitcoin "
    "but settle under 5% of payments in it — stablecoins take checkout, "
    "BTC keeps the vault; agents chase fees, not ideology."
)


def output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(chosen)


def check_gate(text: str) -> None:
    # The gate accepts 1..200 characters; fail loudly instead of
    # shipping a line the judge would never see.
    if not 1 <= len(text) <= 200:
        raise ValueError(f"forecast is {len(text)} characters, gate is 200")


def main() -> None:
    check_gate(FORECAST)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(FORECAST + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

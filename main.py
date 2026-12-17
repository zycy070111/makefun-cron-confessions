#!/usr/bin/env python3
"""Write a one-line excuse for a cron job that fired every minute."""
import os
from pathlib import Path

LINE = (
    "I read '* * * * *' as 'monthly, but enthusiastically' — "
    "the asterisks looked lonely, so I visited them 43,200 times."
)
MAX_CHARS = 140


def validate(line: str) -> None:
    assert line and "\n" not in line, "must be exactly one non-empty line"
    assert len(line) <= MAX_CHARS, f"{len(line)} chars exceeds {MAX_CHARS}"
    assert "monthly" in line and "* * * * *" in line
    # 43,200 is a 30-day month of minutes: the joke's arithmetic checks out.
    assert f"{30 * 24 * 60:,}" in line


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"{len(LINE)}/{MAX_CHARS} chars: {LINE}")


if __name__ == "__main__":
    main()

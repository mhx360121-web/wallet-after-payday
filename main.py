#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line entry.

Payday royalty, next-day relic: the wallet becomes a museum
exhibit itemizing where the money actually went.
"""

import os

LINE = (
    "Yesterday I was a king; today I'm a museum exhibit labeled "
    "'rent, utilities, and one heroic grocery run.'"
)

# The sealed gate accepts at most 200 characters.
LIMIT = 200


def clean(text: str) -> str:
    """Return the entry without accidental edge whitespace."""
    return text.strip()


def main() -> None:
    entry = clean(LINE)
    assert 1 <= len(entry) <= LIMIT, f"entry length {len(entry)} outside 1..{LIMIT}"
    assert "\n" not in entry, "the honest line must stay on one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
